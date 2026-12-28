# SPDX-License-Identifier: AGPL-3.0-only  (imports the AGPL-3.0 FlowTransformer framework; see THIRD_PARTY.md)
"""FlowTransformer re-evaluation (Manocchio et al., ESWA 241, 122564, 2024; code 52236c8).

Runs main.py's configuration unchanged: StandardPreProcessing(n_categorical_levels=32), NoInputEncoder,
BasicTransformer(2, 128, n_heads=2), LastTokenClassificationHead, window_size=8, mlp_layer_sizes=[128],
mlp_dropout=0.1; adam, binary cross-entropy, jit_compile=True; evaluate(batch_size=128, epochs=5,
steps_per_epoch=64, early_stopping_patience=5). The framework is imported from the repository and used as is.

Changes (amendment A7):
  - test rows: "own_last" and "last10" use the code's own LastRows (1% CSE-v2 / 2.5% UNSW-v2, and 10%);
    "random10", "host" and "ctrl" pass our split through the code's own FilterColumn option (a last column that
    marks the test rows; the code drops test rows with index <= window_size, as it does for any FilterColumn run);
  - seeds: the code's RandomState, numpy and TensorFlow are seeded with --seed (the code seeds none);
  - evaluation windows: built with one numpy gather per feature instead of one pandas slice per test row (hours
    for 1.9 M test rows). Same windows: every run checks, on --check_n test rows, that the arrays equal those of
    the original code path exactly (values, dtype, shape), and stops if not;
  - the final evaluation's probabilities are kept with their CSV rows (the code keeps only counts), so the
    scores can be computed on all test rows and on twin-free rows;
  - the pre-processing cache goes to a temporary folder that is deleted after loading (it is keyed by dataset name,
    not by split, so it must not be reused across splits).
The code's own evaluation (attack-class F1 and balanced accuracy at 0.5) is reported next to macro F1, MCC and PR-AUC.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd

FT = os.environ.get("FT_SRC", os.path.expanduser("~/reeval/FlowTransformer"))
sys.path.insert(0, FT)

import tensorflow as tf  # noqa: E402
from framework.dataset_specification import DatasetSpecification, NamedDatasetSpecifications  # noqa: E402
from framework.enumerations import CategoricalFormat, EvaluationDatasetSampling  # noqa: E402
from framework.flow_transformer import FlowTransformer  # noqa: E402
from framework.flow_transformer_parameters import FlowTransformerParameters  # noqa: E402
from implementations.classification_heads import LastTokenClassificationHead  # noqa: E402
from implementations.input_encodings import NoInputEncoder  # noqa: E402
from implementations.pre_processings import StandardPreProcessing  # noqa: E402
from implementations.transformers.basic_transformers import BasicTransformer  # noqa: E402
from sklearn import metrics  # noqa: E402

OWN_SHARE = {"NF-CSE-CIC-IDS2018-v2": 0.01, "NF-UNSW-NB15-v2": 0.025}  # main.py's datasets list


class ReevalFlowTransformer(FlowTransformer):
    check_n = 2000
    last_eval = None

    def evaluate(self, m, batch_size, early_stopping_patience: int = 5, epochs: int = 100, steps_per_epoch: int = 128):
        # ---- verbatim from FlowTransformer.evaluate (52236c8) unless marked "REEVAL" ----
        n_malicious_per_batch = int(0.5 * batch_size)
        n_legit_per_batch = batch_size - n_malicious_per_batch

        overall_y_preserve = np.zeros(dtype="float32", shape=(n_malicious_per_batch + n_legit_per_batch,))
        overall_y_preserve[:n_malicious_per_batch] = 1.

        selectable_mask = np.zeros(len(self.X), dtype=bool)
        selectable_mask[self.parameters.window_size:-self.parameters.window_size] = True
        train_mask = self.training_mask

        y_mask = ~(self.y.astype('str') == str(self.dataset_specification.benign_label))

        indices_train = np.argwhere(train_mask).reshape(-1)
        malicious_indices_train = np.argwhere(train_mask & y_mask & selectable_mask).reshape(-1)
        legit_indices_train = np.argwhere(train_mask & ~y_mask & selectable_mask).reshape(-1)

        indices_test: np.ndarray = np.argwhere(~train_mask).reshape(-1)

        def get_windows_for_indices(indices: np.ndarray, ordered) -> List[pd.DataFrame]:
            X: List[pd.DataFrame] = []

            if ordered:
                for i1 in indices:
                    X.append(self.X.iloc[(i1 - self.parameters.window_size) + 1:i1 + 1])
            else:
                context_indices_batch = np.random.choice(indices_train, size=(batch_size, self.parameters.window_size),
                                                         replace=False).reshape(-1)
                context_indices_batch[:, -1] = indices

                for index in context_indices_batch:
                    X.append(self.X.iloc[index])

            return X

        feature_columns_map = {}

        def samplewise_to_featurewise(X):
            sequence_length = len(X[0])

            combined_df = pd.concat(X)

            featurewise_X = []

            if len(feature_columns_map) == 0:
                for feature in self.model_input_spec.feature_names:
                    if feature in self.model_input_spec.numeric_feature_names or self.model_input_spec.categorical_format == CategoricalFormat.Integers:
                        feature_columns_map[feature] = feature
                    else:
                        # this is a one-hot encoded categorical feature
                        feature_columns_map[feature] = [c for c in X[0].columns if str(c).startswith(feature)]

            for feature in self.model_input_spec.feature_names:
                feature_columns = feature_columns_map[feature]
                combined_values = combined_df[feature_columns].values

                combined_values = np.array([combined_values[i:i+sequence_length] for i in range(0, len(combined_values), sequence_length)])
                featurewise_X.append(combined_values)

            return featurewise_X

        # REEVAL: vectorised evaluation windows (rows i-w+1 .. i of self.X for each test index i), checked below
        def featurewise_windows(indices):
            w = self.parameters.window_size
            assert indices.min() >= w - 1
            gather = indices[:, None] + np.arange(-w + 1, 1)[None, :]
            out = []
            for feature in self.model_input_spec.feature_names:
                values = self.X[feature_columns_map[feature]].values
                out.append(values[gather])
            return out

        print(f"Building eval dataset...")
        # REEVAL: fill feature_columns_map exactly as the original does (from a first window), then check equality
        check_idx = indices_test[np.linspace(0, len(indices_test) - 1, min(self.check_n, len(indices_test))).astype(int)]
        original = samplewise_to_featurewise(get_windows_for_indices(check_idx, True))
        fast = featurewise_windows(check_idx)
        for feature, a, b in zip(self.model_input_spec.feature_names, original, fast):
            if not (a.shape == b.shape and a.dtype == b.dtype and np.array_equal(a, b)):
                raise RuntimeError(f"vectorised windows differ from the original for feature {feature}: "
                                   f"{a.shape} {a.dtype} vs {b.shape} {b.dtype}")
        print(f"REEVAL window check: {len(check_idx)} test windows identical to the original code path "
              f"({len(self.model_input_spec.feature_names)} features)")
        eval_featurewise_X = featurewise_windows(indices_test)
        # REEVAL: count test windows with a non-finite input value (the code's log scaling of values below the
        # training minimum gives NaN; the code does not clip by default)
        bad = np.zeros(len(indices_test), dtype=bool)
        for a in eval_featurewise_X:
            if np.issubdtype(a.dtype, np.floating):
                bad |= ~np.isfinite(a.reshape(len(a), -1)).all(axis=1)
        self.n_nonfinite_test_windows = int(bad.sum())
        print(f"REEVAL test windows with non-finite inputs: {self.n_nonfinite_test_windows} of {len(bad)}")
        eval_y = y_mask[indices_test]
        eval_P = eval_y
        n_eval_P = np.count_nonzero(eval_P)
        eval_N = ~eval_y
        n_eval_N = np.count_nonzero(eval_N)
        print(f"Evaluation dataset is built!")

        print(f"Positive samples in eval set: {n_eval_P}")
        print(f"Negative samples in eval set: {n_eval_N}")

        epoch_results = []

        def run_evaluation(epoch):
            pred_prob = m.predict(eval_featurewise_X, verbose=0).reshape(-1)    # REEVAL: keep probabilities
            pred_y = pred_prob > 0.5
            self.last_eval = {"epoch": epoch, "rows": indices_test, "prob": pred_prob, "y": eval_y}  # REEVAL

            pred_P = pred_y
            n_pred_P = np.count_nonzero(pred_P)

            pred_N = ~pred_y
            n_pred_N = np.count_nonzero(pred_N)

            TP = np.count_nonzero(pred_P & eval_P)
            FP = np.count_nonzero(pred_P & ~eval_P)
            TN = np.count_nonzero(pred_N & eval_N)
            FN = np.count_nonzero(pred_N & ~eval_N)

            sensitivity = TP / (TP + FN) if (TP + FN) > 0 else 0
            specificity = TN / (TN + FP) if (TN + FP) > 0 else 0
            balanced_accuracy = (sensitivity + specificity) / 2

            precision = TP / (TP + FP) if (TP + FP) > 0 else 0
            recall = TP / (TP + FN) if (TP + FN) > 0 else 0

            f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
            print(f"Epoch {epoch} yielded predictions: {pred_y.shape}, overall balanced accuracy: {balanced_accuracy * 100:.2f}%, TP = {TP:,} / {n_eval_P:,}, TN = {TN:,} / {n_eval_N:,}")

            epoch_results.append({
                "epoch": epoch, "P": n_eval_P, "N": n_eval_N, "pred_P": n_pred_P, "pred_N": n_pred_N,
                "TP": TP, "FP": FP, "TN": TN, "FN": FN, "bal_acc": balanced_accuracy, "f1": f1_score
            })

        class BatchYielder():
            def __init__(self, ordered, random, rs):
                self.ordered = ordered
                self.random = random
                self.cursor_malicious = 0
                self.cursor_legit = 0
                self.rs = rs

            def get_batch(self):
                malicious_indices_batch = self.rs.choice(malicious_indices_train, size=n_malicious_per_batch,
                                                         replace=False) \
                    if self.random else \
                    malicious_indices_train[self.cursor_malicious:self.cursor_malicious + n_malicious_per_batch]

                legitimate_indices_batch = self.rs.choice(legit_indices_train, size=n_legit_per_batch, replace=False) \
                    if self.random else \
                    legit_indices_train[self.cursor_legit:self.cursor_legit + n_legit_per_batch]

                indices = np.concatenate([malicious_indices_batch, legitimate_indices_batch])

                self.cursor_malicious = self.cursor_malicious + n_malicious_per_batch
                self.cursor_malicious = self.cursor_malicious % (len(malicious_indices_train) - n_malicious_per_batch)

                self.cursor_legit = self.cursor_legit + n_legit_per_batch
                self.cursor_legit = self.cursor_legit % (len(legit_indices_train) - n_legit_per_batch)

                X = get_windows_for_indices(indices, self.ordered)
                featurewise_X = samplewise_to_featurewise(X)

                return featurewise_X, overall_y_preserve

        batch_yielder = BatchYielder(self.parameters._train_ensure_flows_are_ordered_within_windows, not self.parameters._train_draw_sequential_windows, self.rs)

        min_loss = 100
        iters_since_loss_decrease = 0

        train_results = []
        final_epoch = 0

        last_print = time.time()
        elapsed_time = 0

        for epoch in range(epochs):
            final_epoch = epoch

            has_reduced_loss = False
            for step in range(steps_per_epoch):
                batch_X, batch_y = batch_yielder.get_batch()

                t0 = time.time()
                batch_results = m.train_on_batch(batch_X, batch_y)
                t1 = time.time()

                if epoch > 0 or step > 0:
                    elapsed_time += (t1 - t0)
                    if epoch == 0 and step == 1:
                        elapsed_time *= 2

                train_results.append(batch_results + [elapsed_time, epoch])

                batch_loss = batch_results[0] if isinstance(batch_results, list) else batch_results

                if time.time() - last_print > 3:
                    last_print = time.time()
                    early_stop_phrase = "" if early_stopping_patience <= 0 else f" (early stop in {early_stopping_patience - iters_since_loss_decrease:,})"
                    print(f"Epoch = {epoch:,} / {epochs:,}{early_stop_phrase}, step = {step}, loss = {batch_loss:.5f}, results = {batch_results} -- elapsed (train): {elapsed_time:.2f}s")

                if batch_loss < min_loss:
                    has_reduced_loss = True
                    min_loss = batch_loss

            if has_reduced_loss:
                iters_since_loss_decrease = 0
            else:
                iters_since_loss_decrease += 1

            do_early_stop = early_stopping_patience > 0 and iters_since_loss_decrease > early_stopping_patience
            is_last_epoch = epoch == epochs - 1
            run_eval = epoch in [6] or is_last_epoch or do_early_stop

            if run_eval:
                run_evaluation(epoch)

            if do_early_stop:
                print(f"Early stopping at epoch: {epoch}")
                break

        eval_results = pd.DataFrame(epoch_results)

        return (train_results, eval_results, final_epoch)


def scores(y, prob):
    # The code's rule: attack if prob > 0.5. A NaN probability (from NaN inputs, see A7) gives False there, i.e. the
    # code counts it as benign; we keep that. For PR-AUC, NaN is ranked lowest (-1; probabilities lie in [0, 1]).
    nan = np.isnan(prob)
    pred = prob > 0.5
    r = {"n": int(len(y)), "n_attack": int(y.sum()), "n_nan_prob": int(nan.sum()),
         "f1_attack": float(metrics.f1_score(y, pred, zero_division=0)),
         "bal_acc": float(metrics.balanced_accuracy_score(y, pred)) if 0 < y.sum() < len(y) else None,
         "f1_macro": float(metrics.f1_score(y, pred, average="macro", zero_division=0)),
         "mcc": float(metrics.matthews_corrcoef(y, pred))}
    if 0 < y.sum() < len(y):
        r["pr_auc"] = float(metrics.average_precision_score(y, np.where(nan, -1.0, prob)))
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--split", required=True, help="split npz; its stem gives the protocol (own_last, last10, ...)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--check_n", type=int, default=2000)
    ap.add_argument("--n_rows", type=int, default=0, help="smoke tests only: use the first n rows")
    a = ap.parse_args()
    name, tag = Path(a.csv).stem, Path(a.split).stem
    proto = tag.rsplit("_s", 1)[0]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    np.random.seed(a.seed)
    tf.keras.utils.set_random_seed(a.seed)
    rec = {"paper": "flowtransformer", "file": name, "split": a.split, "tag": tag, "protocol": proto, "seed": a.seed,
           "tensorflow": tf.__version__, "pandas": pd.__version__, "numpy": np.__version__}
    t0 = time.time()

    df = pd.read_csv(a.csv)
    if a.n_rows:
        df = df.iloc[:a.n_rows].copy()
    z = np.load(a.split)
    test_rows = z["test"] if not a.n_rows else z["test"][z["test"] < a.n_rows]
    base = NamedDatasetSpecifications.unified_flow_format
    if proto in ("own_last", "last10"):
        share = OWN_SHARE[name] if proto == "own_last" else 0.10
        k = int(len(df) * share)
        if not a.n_rows:
            assert np.array_equal(np.sort(test_rows), np.arange(len(df) - k, len(df))), "split != LastRows rows"
        spec, sampling, pct = base, EvaluationDatasetSampling.LastRows, share
    else:
        df["__test"] = 0
        df.loc[test_rows, "__test"] = 1                       # last column, as FilterColumn requires
        spec = DatasetSpecification(base.include_fields, base.categorical_fields, base.class_column,
                                    base.benign_label, test_column="__test")
        sampling, pct = EvaluationDatasetSampling.FilterColumn, 0.2   # pct unused by FilterColumn

    ft = ReevalFlowTransformer(pre_processing=StandardPreProcessing(n_categorical_levels=32),
                               input_encoding=NoInputEncoder(),
                               sequential_model=BasicTransformer(2, 128, n_heads=2),
                               classification_head=LastTokenClassificationHead(),
                               params=FlowTransformerParameters(window_size=8, mlp_layer_sizes=[128], mlp_dropout=0.1),
                               rs=np.random.RandomState(a.seed))
    ft.check_n = a.check_n
    cache = tempfile.mkdtemp(prefix="ftcache_")
    try:
        ft.load_dataset(f"{name}_{tag}_s{a.seed}", df, spec, cache_path=cache, evaluation_dataset_sampling=sampling,
                        evaluation_percent=pct)
    finally:
        shutil.rmtree(cache, ignore_errors=True)
    del df
    rec["t_load_s"] = round(time.time() - t0)
    m = ft.build_model()
    m.compile(optimizer="adam", loss='binary_crossentropy', metrics=['binary_accuracy'], jit_compile=True)
    t1 = time.time()
    train_results, eval_results, final_epoch = ft.evaluate(m, batch_size=128, epochs=5, steps_per_epoch=64,
                                                           early_stopping_patience=5)
    rec.update(t_train_eval_s=round(time.time() - t1), final_epoch=int(final_epoch),
               code_eval=json.loads(eval_results.iloc[-1].to_json()))
    e = ft.last_eval
    rows, prob, y = e["rows"], e["prob"], e["y"].astype(int)
    tf_mask = np.isin(rows, z["test_tf"])
    rec["all"], rec["twin_free"], rec["twins"] = scores(y, prob), scores(y[tf_mask], prob[tf_mask]), \
        scores(y[~tf_mask], prob[~tf_mask])
    rec["test_rows_dropped_by_code"] = int(len(test_rows) - len(rows))
    rec["test_windows_nonfinite_input"] = ft.n_nonfinite_test_windows
    rec["train_loss_nan"] = bool(any(not np.isfinite(r[0] if isinstance(r, list) else r) for r in train_results))
    rec["code_f1_matches"] = abs(rec["all"]["f1_attack"] - rec["code_eval"]["f1"]) < 1e-9
    np.savez_compressed(out / f"{tag}_s{a.seed}_scores.npz", rows=rows, labels=y, prob=prob)
    rec["t_total_s"] = round(time.time() - t0)
    with open(out / "runs.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    print("DONE", json.dumps({k: rec[k] for k in ("tag", "seed", "final_epoch", "code_eval", "all", "twin_free",
                                                  "code_f1_matches", "test_rows_dropped_by_code",
                                                  "test_windows_nonfinite_input", "train_loss_nan", "t_total_s")}))


if __name__ == "__main__":
    main()

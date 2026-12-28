#!/usr/bin/env bash
# FlowTransformer: environment, smoke test on the first 300,000 rows of NF-UNSW-NB15-v2, then one full timing run.
# Run on a CPU VM:  cd ~/reeval && bash ft_smoke.sh 2>&1 | tee ft_smoke.log
set -eu
R=~/reeval; V=$R/venv-ft; export FT_SRC=$R/FlowTransformer TF_CPP_MIN_LOG_LEVEL=2
echo "== 1. environment (versions of the code's time, Oct 2023: TensorFlow 2.14 with Keras 2)"
if ! $V/bin/python -c "import tensorflow, pandas, sklearn" 2>/dev/null; then
  [ -x $V/bin/python ] || python3 -m venv $V
  $V/bin/pip -q install --upgrade pip
  $V/bin/pip -q install tensorflow==2.14.1 numpy==1.26.4 pandas==2.1.4 scikit-learn==1.3.2 pyarrow==14.0.2
fi
$V/bin/python -c "import tensorflow as tf, keras, pandas, numpy, sklearn; print('tensorflow', tf.__version__, 'keras', keras.__version__, 'pandas', pandas.__version__, 'numpy', numpy.__version__, 'sklearn', sklearn.__version__)"
echo "== 2. smoke: random10_s0 split through FilterColumn, first 300,000 rows"
$V/bin/python -W ignore $R/ft_reeval.py --csv $R/nf/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv \
  --split $R/splits/flowtransformer/NF-UNSW-NB15-v2/random10_s0.npz --out $R/ft_smoke --seed 0 --n_rows 300000 \
  2>&1 | grep -E "REEVAL window check|Epoch . yielded|^DONE|Error|error" 
echo "== 3. full timing run: NF-UNSW-NB15-v2 own_last (the code's LastRows 2.5%), seed 0"
$V/bin/python -W ignore $R/ft_reeval.py --csv $R/nf/NF-UNSW-NB15-v2/NF-UNSW-NB15-v2.csv \
  --split $R/splits/flowtransformer/NF-UNSW-NB15-v2/own_last_s0.npz --out $R/ft_smoke/timing --seed 0 \
  2>&1 | grep -E "REEVAL window check|Epoch . yielded|^DONE|Error|error"

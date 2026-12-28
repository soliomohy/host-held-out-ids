#!/usr/bin/env bash
# LUCID (A9): environment + smoke test on a lab VM. Run as the normal user from ~/reeval (files copied by scp).
#   bash lucid_setup.sh env      # Miniconda (per the README) + python 3.9 env 'lucid' + tshark
#   bash lucid_setup.sh smoke    # parse the repo's sample pcaps (t=100, n=100) and run the runner in --smoke mode
set -euo pipefail
R=~/reeval; L=$R/lucid-ddos; C=~/miniconda3
case "${1:-}" in
env)
  sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq tshark wireshark-common >/dev/null
  tshark --version | head -1
  if [ ! -x $C/bin/conda ]; then
    wget -q https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O /tmp/mc.sh
    bash /tmp/mc.sh -b -p $C && rm /tmp/mc.sh
  fi
  # conda-forge only: Anaconda's default channels need a Terms-of-Service acceptance (2026-12-01)
  [ -x $C/envs/lucid/bin/python ] || $C/bin/conda create -y -q -n lucid --override-channels -c conda-forge python=3.9 >/dev/null
  $C/envs/lucid/bin/pip install -q tensorflow-cpu==2.7.1 "protobuf==3.19.6" "numpy<1.22" scikit-learn h5py pyshark
  $C/envs/lucid/bin/python -c "import tensorflow as tf, sklearn, pyshark, numpy; print('tf', tf.__version__, 'numpy', numpy.__version__, 'sklearn', sklearn.__version__)"
  ;;
smoke)
  PY=$C/envs/lucid/bin/python; S=$R/lucid_smoke; rm -rf $S; mkdir -p $S; cp $L/sample-dataset/*.pcap $S/
  ( cd $L && $PY lucid_dataset_parser.py --dataset_type DOS2019 --dataset_folder $S/ --packets_per_flow 100 \
      --dataset_id DOS2019 --traffic_type all --time_window 100 ) > $S/parse.log 2>&1
  ls -l $S/*.data
  D=$(ls $S/100t-100n-DOS2019-preprocess.data)
  for p in own time; do
    ( cd $L && $PY $R/lucid_reeval.py --lucid $L --trace A=$D --trace B=$D --host-trace B --proto $p --seed 0 \
        --out $S/runs --smoke ) > $S/$p.log 2>&1 && grep -E "^DONE|not applicable" $S/$p.log || { echo "$p FAILED"; tail -20 $S/$p.log; }
  done
  ( cd $L && $PY $R/lucid_reeval.py --lucid $L --trace A=$D --trace B=$D --host-trace B --proto host --seed 0 \
      --out $S/runs --smoke ) > $S/host.log 2>&1; grep -E "^DONE|NOT APPLICABLE|Error" $S/host.log | tail -2 || true
  echo "smoke finished (results not used)"
  ;;
*) echo "usage: bash lucid_setup.sh env|smoke"; exit 1;;
esac

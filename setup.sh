#!/usr/bin/env bash
# Builds the three Python environments the tools need, and fetches the two third-party tools at the exact commits
# used in the paper. Needs: git, curl or python3, internet access. Takes about 5-10 minutes.
# Run from the package folder:  bash setup.sh
set -eu
cd "$(dirname "$0")"
echo "== 1. uv (Python and package installer; downloads the exact Python versions)"
if ! command -v uv >/dev/null 2>&1 && [ ! -x .uvboot/bin/uv ]; then
  python3 -m venv .uvboot && .uvboot/bin/pip -q install uv
fi
UV=$(command -v uv || echo .uvboot/bin/uv)
"$UV" --version
echo "== 2. third-party tools at the paper's commits"
mkdir -p third_party
[ -d third_party/DataBadSmells ] || git clone -q https://github.com/DataBadSmells/DataBadSmells.git third_party/DataBadSmells
git -C third_party/DataBadSmells checkout -q 88f3278a30ff3be33a49d072e53463ba2f800a09
[ -d third_party/leakdepth ] || git clone -q https://github.com/Aksamha/leakdepth.git third_party/leakdepth
git -C third_party/leakdepth checkout -q c5c7e0399d97408b59fa2d4d0751ff51ef793f8a
echo "== 3. environments"
"$UV" venv -q --python 3.12.4 .venv
"$UV" pip install -q --python .venv/bin/python -r requirements/main.txt
"$UV" venv -q --python 3.11.4 third_party/venv_ld
"$UV" pip install -q --python third_party/venv_ld/bin/python -r requirements/leakdepth.txt
"$UV" pip install -q --python third_party/venv_ld/bin/python --no-deps ./third_party/leakdepth
"$UV" venv -q --python 3.11.4 third_party/venv_dbs
"$UV" pip install -q --python third_party/venv_dbs/bin/python -r requirements/dbs.txt
echo "== 4. check"
.venv/bin/python -c "import numpy, pandas, sklearn; print('main', numpy.__version__, pandas.__version__, sklearn.__version__)"
PYTHONPATH=idsaudit/src .venv/bin/python -c "import idsaudit; print('idsaudit ok')"
third_party/venv_ld/bin/python -c "import leakdepth; print('leakdepth', getattr(leakdepth, '__version__', '?'))"
third_party/venv_dbs/bin/python -c "import pandas, sklearn, yellowbrick; print('dbs', pandas.__version__, sklearn.__version__)"
echo "SETUP OK"

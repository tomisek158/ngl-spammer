#!/bin/bash
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR" || exit 1
export LD_LIBRARY_PATH="$DIR/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH"
export PYTHONPATH="$DIR/.venv-libs:$PYTHONPATH"
python3 "$DIR/ngl.py" "$@"

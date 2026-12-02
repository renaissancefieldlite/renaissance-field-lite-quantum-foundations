#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
QISKIT_PYTHON="${QISKIT_PYTHON:-python3}"
CUDAQ_PYTHON="${CUDAQ_PYTHON:-python3}"
echo "=== Qiskit Hadamard implementation ==="
"$QISKIT_PYTHON" "$HERE/qiskit_hadamard.py"
echo
echo "=== CUDA-Q Hadamard implementation ==="
"$CUDAQ_PYTHON" "$HERE/cudaq_hadamard.py"
echo
echo "=== Qiskit Bell implementation ==="
"$QISKIT_PYTHON" "$HERE/qiskit_bell.py"
echo
echo "=== CUDA-Q Bell implementation ==="
"$CUDAQ_PYTHON" "$HERE/cudaq_bell.py"

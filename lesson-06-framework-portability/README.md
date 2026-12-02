# Lesson 06 — Framework Portability: Qiskit vs CUDA-Q

Compare the same Hadamard and Bell-state ideas in Qiskit and CUDA-Q. We run four local programs, inspect their syntax, and verify that different seeded counts preserve the same quantum patterns.

## Run

Create one Qiskit environment and one CUDA-Q environment, then run:

    QISKIT_PYTHON=/path/to/qiskit/python \
    CUDAQ_PYTHON=/path/to/cudaq/python \
    ./run.sh

CUDA-Q platform support varies; consult NVIDIA CUDA-Q installation documentation for your system.

## Verified result

Qiskit measured 507/493 for Hadamard and 507/493 for Bell 00/11. CUDA-Q measured 525/475 for Hadamard and 511/489 for Bell 00/11. Both Bell runs were 100% correlated.

## Included files

- runnable lesson source and portable runner
- exact dependency versions in requirements.txt
- preserved terminal output and structured measured data
- reproducible measured-results plotting script
- synchronized SRT and WebVTT captions
- official lesson thumbnail and SHA-256 manifest

## Boundary

This is a controlled public educational simulation. It does not expose private cohort work, provider credentials, proprietary mechanics, or hardware claims.

Renaissance Field Lite · Codex 67 Quantum Foundations

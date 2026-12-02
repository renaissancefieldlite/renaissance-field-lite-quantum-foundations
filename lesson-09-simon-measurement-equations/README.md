# Lesson 09 — Simon Measurement Equations

Run the complete six-qubit Simon circuit and test the measured orthogonality equations. All 4,096 seeded shots land on vectors y satisfying y dot 101 = 0 modulo 2.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

The six-qubit circuit produced counts 000:1051, 010:1056, 101:1020, and 111:969. All 4,096 shots satisfy y dot 101 = 0 modulo 2, with zero invalid outcomes.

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

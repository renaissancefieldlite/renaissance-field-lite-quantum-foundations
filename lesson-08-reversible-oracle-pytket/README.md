# Lesson 08 — Reversible Oracle in pytket

Translate the verified Simon truth table into controlled-X operations on six qubits. We test every basis input with local Aer and verify an exact eight-out-of-eight match.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

All eight three-bit basis inputs were compiled and executed on local Aer. Every measured output register exactly matched the public Simon oracle truth table, producing 8/8 PASS.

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

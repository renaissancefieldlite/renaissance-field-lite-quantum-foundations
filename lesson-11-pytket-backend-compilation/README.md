# Lesson 11 — pytket Backend Compilation

Compile the Simon circuit for pytket's local Aer backend and test semantic preservation. Gate representation changes to TK1, CX, and measurement while counts, equations, and recovered secret remain valid.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

The original circuit uses CX, H, and Measure; the compiled circuit uses CX, TK1, and Measure. AerBackend validity is true, the seeded counts remain valid, and secret recovery remains 101.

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

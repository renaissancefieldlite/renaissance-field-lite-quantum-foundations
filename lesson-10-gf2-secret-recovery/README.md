# Lesson 10 — GF(2) Secret Recovery

Turn Simon measurement outcomes into a binary linear system. We row-reduce the equations over GF(2), compute a one-dimensional nullspace, and recover the public secret 101.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

Measured rows 010, 101, and 111 reduce to rank two with pivot columns 0 and 1. The one-dimensional nonzero nullspace contains 101, exactly recovering the public secret.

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

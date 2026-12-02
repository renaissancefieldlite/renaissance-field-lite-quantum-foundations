# Lesson 07 — Simon Promise and Hidden String

Introduce Simon's algorithm through a public three-bit promise problem. We verify all eight inputs, four collision pairs, and the hidden string 101 before constructing any quantum oracle.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

The public secret 101 produces four collision pairs. All eight inputs pass f(x) = f(x XOR s), there are four distinct outputs, and every output has exactly two preimages.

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

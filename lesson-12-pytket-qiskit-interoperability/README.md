# Lesson 12 — pytket and Qiskit Interoperability

Convert the complete Simon circuit from pytket to Qiskit and back, then validate measured behavior. Dimensions and depth survive, seeded counts match exactly, and both forms recover secret 101.

## Run

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    ./run.sh
    python plot_results.py

## Verified result

The pytket original, Qiskit form, and pytket round trip preserve the six-qubit, three-bit circuit. Original and round-trip seeded counts match exactly, both recover 101, and interoperability status passes.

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

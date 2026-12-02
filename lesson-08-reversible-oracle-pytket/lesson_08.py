"""Lesson 08: verify a reversible pytket implementation of the public oracle."""

from pytket.extensions.qiskit import AerBackend

from simon_public.simon_core import (
    N,
    ORACLE_ROWS,
    SEED,
    bits_to_string,
    build_oracle_basis_circuit,
    int_to_bits,
    oracle_function,
    simplify_counts,
)


def main():
    backend = AerBackend()
    passes = 0

    print("Lesson 08 — Reversible Simon oracle in pytket")
    print("Linear oracle rows:")
    for row in ORACLE_ROWS:
        print(" ", bits_to_string(row))
    print()
    print("x   | expected f(x) | circuit f(x) | check")

    for value in range(2**N):
        input_bits = int_to_bits(value)
        circuit = build_oracle_basis_circuit(input_bits)
        compiled = backend.get_compiled_circuit(circuit)
        handle = backend.process_circuit(compiled, n_shots=1, seed=SEED)
        counts = simplify_counts(backend.get_result(handle).get_counts())
        observed = next(iter(counts))
        expected = bits_to_string(oracle_function(input_bits))
        passed = observed == expected
        passes += int(passed)
        print(
            f"{bits_to_string(input_bits)} | {expected:13s} | "
            f"{observed:12s} | {'PASS' if passed else 'FAIL'}"
        )

    print()
    print(f"Basis-state checks: {passes}/{2**N}")
    print("ORACLE STATUS:", "PASS" if passes == 2**N else "FAIL")

    if passes != 2**N:
        raise SystemExit("Reversible oracle verification failed")


if __name__ == "__main__":
    main()

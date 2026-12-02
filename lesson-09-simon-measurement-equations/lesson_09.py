"""Lesson 09: sample Simon measurement equations with pytket and local Aer."""

from simon_public.simon_core import (
    SECRET,
    SHOTS,
    bits_to_string,
    build_simon_circuit,
    dot_gf2,
    execute_counts,
    invalid_equation_counts,
)


def main():
    circuit = build_simon_circuit()
    counts, compiled, backend = execute_counts(circuit)
    invalid = invalid_equation_counts(counts)

    print("Lesson 09 — Simon measurement equations")
    print("Secret used for validation:", bits_to_string(SECRET))
    print(
        f"Circuit: {circuit.n_qubits} qubits, {circuit.n_bits} classical bits, "
        f"{circuit.n_gates} gates, depth {circuit.depth()}"
    )
    print("Backend-compiled circuit valid:", backend.valid_circuit(compiled))
    print()
    print("y   | shots | y dot s mod 2")
    for bit_string, count in counts.items():
        equation = tuple(int(bit) for bit in bit_string)
        print(f"{bit_string} | {count:5d} | {dot_gf2(equation, SECRET)}")

    invalid_shots = sum(invalid.values())
    print()
    print(f"Total shots: {sum(counts.values())}/{SHOTS}")
    print("Invalid outcomes:", invalid)
    print("ORTHOGONALITY STATUS:", "PASS" if invalid_shots == 0 else "FAIL")

    if invalid_shots:
        raise SystemExit("Observed a measurement that violates y dot s = 0")


if __name__ == "__main__":
    main()

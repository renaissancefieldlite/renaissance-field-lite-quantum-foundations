"""Lesson 12: round-trip the Simon circuit through Qiskit."""

from pytket.extensions.qiskit import qiskit_to_tk, tk_to_qiskit

from simon_public.simon_core import (
    N,
    SECRET,
    bits_to_string,
    build_simon_circuit,
    equation_rows,
    execute_counts,
    invalid_equation_counts,
    recover_secret,
)


def main():
    original = build_simon_circuit()
    qiskit_circuit = tk_to_qiskit(original)
    round_trip = qiskit_to_tk(qiskit_circuit)

    original_counts, _, _ = execute_counts(original)
    round_trip_counts, _, _ = execute_counts(round_trip)

    original_secret = recover_secret(equation_rows(original_counts), width=N)
    round_trip_secret = recover_secret(equation_rows(round_trip_counts), width=N)
    invalid = invalid_equation_counts(round_trip_counts)

    print("Lesson 12 — pytket and Qiskit interoperability")
    print(
        f"pytket original: qubits={original.n_qubits}, bits={original.n_bits}, "
        f"gates={original.n_gates}, depth={original.depth()}"
    )
    print(
        f"Qiskit form: qubits={qiskit_circuit.num_qubits}, "
        f"bits={qiskit_circuit.num_clbits}, depth={qiskit_circuit.depth()}"
    )
    print(
        f"pytket round trip: qubits={round_trip.n_qubits}, "
        f"bits={round_trip.n_bits}, gates={round_trip.n_gates}, "
        f"depth={round_trip.depth()}"
    )
    print("Original counts:", original_counts)
    print("Round-trip counts:", round_trip_counts)
    print("Original recovery:", bits_to_string(original_secret))
    print("Round-trip recovery:", bits_to_string(round_trip_secret))

    passed = (
        original_counts == round_trip_counts
        and original_secret == SECRET
        and round_trip_secret == SECRET
        and not invalid
    )
    print("INTEROPERABILITY STATUS:", "PASS" if passed else "FAIL")

    if not passed:
        raise SystemExit("pytket/Qiskit interoperability validation failed")


if __name__ == "__main__":
    main()

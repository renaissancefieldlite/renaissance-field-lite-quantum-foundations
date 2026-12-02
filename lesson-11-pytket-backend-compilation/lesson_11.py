"""Lesson 11: compile the Simon circuit for pytket's local Aer backend."""

from pytket.extensions.qiskit import AerBackend

from simon_public.simon_core import (
    N,
    SECRET,
    SEED,
    SHOTS,
    bits_to_string,
    build_simon_circuit,
    command_types,
    equation_rows,
    invalid_equation_counts,
    recover_secret,
    simplify_counts,
)


def main():
    original = build_simon_circuit()
    backend = AerBackend()
    compiled = backend.get_compiled_circuit(original, optimisation_level=2)

    handle = backend.process_circuit(compiled, n_shots=SHOTS, seed=SEED)
    counts = simplify_counts(backend.get_result(handle).get_counts())
    recovered = recover_secret(equation_rows(counts), width=N)
    invalid = invalid_equation_counts(counts)

    print("Lesson 11 — pytket backend compilation")
    print(
        f"Original: gates={original.n_gates}, depth={original.depth()}, "
        f"operations={command_types(original)}"
    )
    print(
        f"Compiled: gates={compiled.n_gates}, depth={compiled.depth()}, "
        f"operations={command_types(compiled)}"
    )
    print("Compiled circuit valid for AerBackend:", backend.valid_circuit(compiled))
    print("Counts:", dict(sorted(counts.items())))
    print("Invalid equations:", invalid)
    print("Recovered secret:", bits_to_string(recovered))
    passed = backend.valid_circuit(compiled) and not invalid and recovered == SECRET
    print("COMPILATION STATUS:", "PASS" if passed else "FAIL")

    if not passed:
        raise SystemExit("Compiled-circuit validation failed")


if __name__ == "__main__":
    main()

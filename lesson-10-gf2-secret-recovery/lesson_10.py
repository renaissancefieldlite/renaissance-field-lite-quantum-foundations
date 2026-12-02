"""Lesson 10: recover the public Simon secret from measured GF(2) equations."""

from simon_public.simon_core import (
    N,
    SECRET,
    bits_to_string,
    build_simon_circuit,
    equation_rows,
    execute_counts,
    nullspace_basis_gf2,
    recover_secret,
    rref_gf2,
)


def main():
    counts, _, _ = execute_counts(build_simon_circuit())
    equations = equation_rows(counts)
    reduced, pivots = rref_gf2(equations, width=N)
    basis = nullspace_basis_gf2(equations, width=N)
    recovered = recover_secret(equations, width=N)

    print("Lesson 10 — Recover the hidden string over GF(2)")
    print("Measured nonzero equations:")
    for row in equations:
        print(" ", bits_to_string(row))
    print("RREF rows:")
    for row in reduced:
        print(" ", bits_to_string(row))
    print("Pivot columns:", pivots)
    print("Rank:", len(pivots))
    print("Nullspace basis:", [bits_to_string(row) for row in basis])
    print("Recovered secret:", bits_to_string(recovered))
    print("Expected secret: ", bits_to_string(SECRET))
    print("RECOVERY STATUS:", "PASS" if recovered == SECRET else "FAIL")

    if recovered != SECRET:
        raise SystemExit("GF(2) secret recovery failed")


if __name__ == "__main__":
    main()

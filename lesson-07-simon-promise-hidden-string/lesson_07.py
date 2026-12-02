"""Lesson 07: verify the public Simon promise exhaustively."""

from simon_public.simon_core import (
    SECRET,
    bits_to_string,
    collision_pairs,
    oracle_function,
    validate_promise,
)


def main():
    valid, output_multiplicity = validate_promise()

    print("Lesson 07 — Simon promise and hidden string")
    print("Public secret s:", bits_to_string(SECRET))
    print("Promise: f(x) = f(x xor s)")
    print()
    print("x   | x xor s | f(x) | f(x xor s) | check")
    for left, right in collision_pairs():
        left_output = oracle_function(left)
        right_output = oracle_function(right)
        print(
            f"{bits_to_string(left)} | {bits_to_string(right):7s} | "
            f"{bits_to_string(left_output):4s} | "
            f"{bits_to_string(right_output):10s} | "
            f"{'PASS' if left_output == right_output else 'FAIL'}"
        )

    multiplicities = sorted(output_multiplicity.values())
    print()
    print("Distinct outputs:", len(output_multiplicity))
    print("Preimages per output:", multiplicities)
    print("PROMISE STATUS:", "PASS" if valid else "FAIL")

    if not valid:
        raise SystemExit("Simon promise verification failed")


if __name__ == "__main__":
    main()

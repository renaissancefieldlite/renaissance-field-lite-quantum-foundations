"""Public three-bit Simon problem used by lessons 07 through 12.

The construction is a controlled textbook example. Bit strings are written in
q[0], q[1], q[2] order from left to right.
"""

from __future__ import annotations

from collections import Counter
from typing import Iterable, Sequence

from pytket import Circuit
from pytket.extensions.qiskit import AerBackend


N = 3
SECRET = (1, 0, 1)
ORACLE_ROWS = (
    (0, 1, 0),
    (1, 0, 1),
    (1, 1, 1),
)
SHOTS = 4_096
SEED = 67


def bits_to_string(bits: Sequence[int]) -> str:
    return "".join(str(int(bit)) for bit in bits)


def int_to_bits(value: int, width: int = N) -> tuple[int, ...]:
    return tuple((value >> (width - 1 - index)) & 1 for index in range(width))


def xor_bits(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    return tuple(int(a) ^ int(b) for a, b in zip(left, right, strict=True))


def dot_gf2(left: Sequence[int], right: Sequence[int]) -> int:
    return sum(int(a) * int(b) for a, b in zip(left, right, strict=True)) % 2


def oracle_function(bits: Sequence[int]) -> tuple[int, ...]:
    if len(bits) != N:
        raise ValueError(f"Expected {N} input bits")
    return tuple(dot_gf2(row, bits) for row in ORACLE_ROWS)


def collision_pairs() -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    pairs = []
    seen: set[tuple[int, ...]] = set()
    for value in range(2**N):
        left = int_to_bits(value)
        if left in seen:
            continue
        right = xor_bits(left, SECRET)
        seen.update((left, right))
        pairs.append((left, right))
    return sorted(pairs)


def validate_promise() -> tuple[bool, Counter[tuple[int, ...]]]:
    outputs = Counter()
    valid = True
    for value in range(2**N):
        x = int_to_bits(value)
        partner = xor_bits(x, SECRET)
        fx = oracle_function(x)
        outputs[fx] += 1
        valid = valid and fx == oracle_function(partner)
    valid = valid and len(outputs) == 2 ** (N - 1)
    valid = valid and set(outputs.values()) == {2}
    return valid, outputs


def apply_oracle(circuit: Circuit) -> None:
    for output_index, row in enumerate(ORACLE_ROWS):
        for input_index, enabled in enumerate(row):
            if enabled:
                circuit.CX(input_index, N + output_index)


def build_oracle_basis_circuit(input_bits: Sequence[int]) -> Circuit:
    if len(input_bits) != N:
        raise ValueError(f"Expected {N} input bits")
    circuit = Circuit(2 * N, N)
    for index, bit in enumerate(input_bits):
        if int(bit):
            circuit.X(index)
    apply_oracle(circuit)
    for index in range(N):
        circuit.Measure(N + index, index)
    return circuit


def build_simon_circuit() -> Circuit:
    circuit = Circuit(2 * N, N)
    for index in range(N):
        circuit.H(index)
    apply_oracle(circuit)
    for index in range(N):
        circuit.H(index)
        circuit.Measure(index, index)
    return circuit


def simplify_counts(raw_counts) -> dict[str, int]:
    return {
        bits_to_string(bits): int(count)
        for bits, count in raw_counts.items()
    }


def execute_counts(
    circuit: Circuit,
    shots: int = SHOTS,
    seed: int = SEED,
    optimisation_level: int = 1,
) -> tuple[dict[str, int], Circuit, AerBackend]:
    backend = AerBackend()
    compiled = backend.get_compiled_circuit(
        circuit, optimisation_level=optimisation_level
    )
    handle = backend.process_circuit(compiled, n_shots=shots, seed=seed)
    counts = simplify_counts(backend.get_result(handle).get_counts())
    return dict(sorted(counts.items())), compiled, backend


def equation_rows(
    counts: dict[str, int],
    include_zero: bool = False,
) -> list[tuple[int, ...]]:
    rows = []
    for bit_string in sorted(counts):
        row = tuple(int(bit) for bit in bit_string)
        if include_zero or any(row):
            rows.append(row)
    return rows


def rref_gf2(
    rows: Iterable[Sequence[int]],
    width: int = N,
) -> tuple[list[tuple[int, ...]], list[int]]:
    matrix = [list(int(value) % 2 for value in row) for row in rows]
    if any(len(row) != width for row in matrix):
        raise ValueError("Equation width mismatch")

    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(width):
        source = next(
            (index for index in range(pivot_row, len(matrix)) if matrix[index][column]),
            None,
        )
        if source is None:
            continue
        matrix[pivot_row], matrix[source] = matrix[source], matrix[pivot_row]
        for index in range(len(matrix)):
            if index != pivot_row and matrix[index][column]:
                matrix[index] = [
                    left ^ right
                    for left, right in zip(matrix[index], matrix[pivot_row], strict=True)
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(matrix):
            break

    reduced = [tuple(row) for row in matrix if any(row)]
    return reduced, pivot_columns


def nullspace_basis_gf2(
    rows: Iterable[Sequence[int]],
    width: int = N,
) -> list[tuple[int, ...]]:
    reduced, pivot_columns = rref_gf2(rows, width=width)
    free_columns = [column for column in range(width) if column not in pivot_columns]
    basis = []
    for free_column in free_columns:
        vector = [0] * width
        vector[free_column] = 1
        for row_index in range(len(pivot_columns) - 1, -1, -1):
            pivot = pivot_columns[row_index]
            row = reduced[row_index]
            vector[pivot] = sum(
                row[column] * vector[column]
                for column in range(pivot + 1, width)
            ) % 2
        basis.append(tuple(vector))
    return basis


def recover_secret(rows: Iterable[Sequence[int]], width: int = N) -> tuple[int, ...]:
    basis = nullspace_basis_gf2(rows, width=width)
    if len(basis) != 1 or not any(basis[0]):
        raise ValueError(f"Expected one nonzero nullspace vector, got {basis}")
    return basis[0]


def invalid_equation_counts(
    counts: dict[str, int],
    secret: Sequence[int] = SECRET,
) -> dict[str, int]:
    return {
        bit_string: count
        for bit_string, count in counts.items()
        if dot_gf2(tuple(int(bit) for bit in bit_string), secret)
    }


def command_types(circuit: Circuit) -> list[str]:
    return sorted({command.op.type.name for command in circuit.get_commands()})

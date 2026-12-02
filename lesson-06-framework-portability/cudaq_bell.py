"""CUDA-Q demonstration: create and measure a two-qubit Bell state."""

import warnings

warnings.filterwarnings(
    "ignore",
    message=r"The CUDA-Q `sample` and `observe` algorithmic primitives will change.*",
    category=FutureWarning,
)

import cudaq


SHOTS = 1_000


@cudaq.kernel
def bell_pair():
    """Create (|00> + |11>) / sqrt(2) and measure both qubits."""
    qubits = cudaq.qvector(2)
    h(qubits[0])
    x.ctrl(qubits[0], qubits[1])
    mz(qubits)


def main():
    counts = cudaq.sample(bell_pair, shots_count=SHOTS)
    counts_00 = counts.count("00")
    counts_01 = counts.count("01")
    counts_10 = counts.count("10")
    counts_11 = counts.count("11")
    total = counts.get_total_shots()

    print("CUDA-Q Bell-pair demonstration")
    print(f"Shots: {total}")
    print(
        "Counts: "
        f"00 -> {counts_00}, 01 -> {counts_01}, "
        f"10 -> {counts_10}, 11 -> {counts_11}"
    )
    correlated = counts_00 + counts_11
    print(f"Correlated outcomes (00 or 11): {correlated / total:.1%}")


if __name__ == "__main__":
    main()

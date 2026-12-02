"""Basic CUDA-Q demonstration: a quantum coin flip with one qubit."""

import warnings

warnings.filterwarnings(
    "ignore",
    message=r"The CUDA-Q `sample` and `observe` algorithmic primitives will change.*",
    category=FutureWarning,
)

import cudaq


SHOTS = 1_000


@cudaq.kernel
def hadamard_coin():
    """Prepare |0>, create an equal superposition, and measure."""
    qubit = cudaq.qubit()
    h(qubit)
    mz(qubit)


def main():
    counts = cudaq.sample(hadamard_coin, shots_count=SHOTS)
    zero_count = counts.count("0")
    one_count = counts.count("1")
    total = counts.get_total_shots()

    print("CUDA-Q Hadamard quantum coin")
    print(f"Shots: {total}")
    print(f"Counts: 0 -> {zero_count}, 1 -> {one_count}")
    print(f"Percentages: 0 -> {zero_count / total:.1%}, 1 -> {one_count / total:.1%}")


if __name__ == "__main__":
    main()

"""Qiskit demonstration: create and measure a two-qubit Bell state."""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler


SHOTS = 1_000
SEED = 67


def build_circuit():
    """Create (|00> + |11>) / sqrt(2) and measure both qubits."""
    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure_all()
    return circuit


def main():
    circuit = build_circuit()
    sampler = StatevectorSampler(seed=SEED)
    result = sampler.run([circuit], shots=SHOTS).result()
    counts = result[0].data.meas.get_counts()
    counts_00 = counts.get("00", 0)
    counts_01 = counts.get("01", 0)
    counts_10 = counts.get("10", 0)
    counts_11 = counts.get("11", 0)
    total = sum(counts.values())

    print("Qiskit Bell-pair demonstration")
    print(circuit.draw(output="text"))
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

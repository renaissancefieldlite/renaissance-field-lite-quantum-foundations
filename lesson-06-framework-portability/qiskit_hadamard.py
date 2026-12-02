"""Basic Qiskit demonstration: a quantum coin flip with one qubit."""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler


SHOTS = 1_000
SEED = 67


def build_circuit():
    """Prepare |0>, create an equal superposition, and measure."""
    circuit = QuantumCircuit(1)
    circuit.h(0)
    circuit.measure_all()
    return circuit


def main():
    circuit = build_circuit()
    sampler = StatevectorSampler(seed=SEED)
    result = sampler.run([circuit], shots=SHOTS).result()
    counts = result[0].data.meas.get_counts()
    zero_count = counts.get("0", 0)
    one_count = counts.get("1", 0)
    total = zero_count + one_count

    print("Qiskit Hadamard quantum coin")
    print(circuit.draw(output="text"))
    print(f"Shots: {total}")
    print(f"Counts: 0 -> {zero_count}, 1 -> {one_count}")
    print(f"Percentages: 0 -> {zero_count / total:.1%}, 1 -> {one_count / total:.1%}")


if __name__ == "__main__":
    main()

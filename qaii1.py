from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# Create a 16-qubit quantum circuit with 16 classical bits
qc = QuantumCircuit(16, 16)

# Apply Hadamard to all 16 qubits → generate superposition
qc.h(range(16))

# Measure all qubits
qc.measure(range(16), range(16))

# Display the circuit
print("\nQuantum Circuit:")
print(qc.draw())

# Run the circuit on simulator
sim = AerSimulator()
job = sim.run(qc, shots=1)   # Single shot gives 1 random 16-bit number
result = job.result()
counts = result.get_counts()

# Display output
print("\nGenerated 16-bit Random Number:")
for bitstring in counts:
    print(bitstring)

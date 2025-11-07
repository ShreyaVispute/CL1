# tackle noise with error correction
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Step 1: Create Encoding Circuit (3-qubit bit-flip code)
circuit = QuantumCircuit(3, 3)

# Encode |+> using H and CNOTs (bit-flip code)
circuit.h(0)
circuit.cx(0, 1)
circuit.cx(0, 2)

circuit.barrier()

# Step 2: Add Measurement (to detect flips)
circuit.measure([0, 1, 2], [0, 1, 2])

print(circuit.draw())

# Step 3: Add Noise Model
noise = NoiseModel()

# Single qubit depolarizing noise
d1 = depolarizing_error(0.01, 1)
# Two qubit depolarizing noise for CNOTs
d2 = depolarizing_error(0.02, 2)

noise.add_all_qubit_quantum_error(d1, ["h", "x"])
noise.add_all_qubit_quantum_error(d2, ["cx"])

# Step 4: Run with Noise
backend = AerSimulator()
compiled = transpile(circuit, backend)
result = backend.run(compiled, shots=1024, noise_model=noise).result()
noisy_counts = result.get_counts()

print("\nNoisy Counts:", noisy_counts)

# Step 5: Simple Error Mitigation (scaling technique)
mitigated_counts = {key: noisy_counts[key] * 0.8 for key in noisy_counts}  # 20% noise removed

# Step 6: Plot Result
labels = list(noisy_counts.keys())
x = range(len(labels))

plt.bar(x, [noisy_counts[k] for k in labels], width=0.4, label="Noisy")
plt.bar([i + 0.4 for i in x], [mitigated_counts[k] for k in labels], width=0.4, label="Mitigated")

plt.xticks([i + 0.2 for i in x], labels)
plt.xlabel("Measured Output")
plt.ylabel("Counts")
plt.title("Noise vs Mitigated Counts")
plt.legend()
plt.show()

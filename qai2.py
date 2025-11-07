# # #implement quantum teleportation algorithm in python
# from qiskit import QuantumCircuit,QuantumRegister,ClassicalRegister,transpile
# from qiskit_aer import AerSimulator
# from qiskit.visualization import plot_histogram, circuit_drawer
# circuit = QuantumCircuit(3,3)
# circuit.x([0])
# circuit.barrier(range(3))
# circuit.h([1])
# circuit.cx(1,2)

# circuit.cx(0,1)
# circuit.h([0])
# circuit.barrier(range(3))
# circuit.measure(range(2),range(2))
# circuit.barrier(range(3))
# circuit.cx(1,2)
# circuit.cz(0,2)
# circuit.draw()
# circuit_drawer(circuit,output="mpl")
# backend = AerSimulator()
# output = transpile(circuit,backend)
# output = backend.run(output,shots= 100).result()
# a = output.get_counts()
# plot_histogram(a)


# Option 2
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# Quantum Teleportation Circuit (3 qubits, 2 classical bits)
circuit = QuantumCircuit(3, 2)

# Step 1: Prepare the qubit to teleport (Alice's qubit: qubit 0)
circuit.x(0)  # You can change this to any state preparation
circuit.barrier()

# Step 2: Create Bell pair between qubit 1 (Alice) and qubit 2 (Bob)
circuit.h(1)
circuit.cx(1, 2)
circuit.barrier()

# Step 3: Alice performs Bell measurement on qubit 0 & 1
circuit.cx(0, 1)
circuit.h(0)
circuit.barrier()

# Measure qubits 0 and 1
circuit.measure(0, 0)
circuit.measure(1, 1)
circuit.barrier()

# Step 4: Bob applies conditional operations based on Alice’s measurement
circuit.cx(1, 2)     # If classical bit 1 = 1, apply X gate
circuit.cz(0, 2)     # If classical bit 0 = 1, apply Z gate

print(circuit.draw())

# Run the circuit
backend = AerSimulator()
compiled = transpile(circuit, backend)
result = backend.run(compiled, shots=1000).result()
counts = result.get_counts()

print("\nMeasurement Results:", counts)
plot_histogram(counts)

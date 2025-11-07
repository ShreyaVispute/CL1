# implement tarrataca's quantum production system with the 3-puzzle problem
from qiskit import QuantumRegister,QuantumCircuit,ClassicalRegister,transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import GroverOperator
from qiskit.visualization import plot_histogram
def puzzle():
    circuit = QuantumCircuit(3,3)
    circuit.cx(0,1)
    circuit.cx(1,2)
    circuit.h(1)
    circuit.h(2)
    circuit.h(0)
    orcale = QuantumCircuit(3)
    orcale.z(0)
    orcale_gate = orcale.to_gate(label = "Oracle")
    groveoperator = GroverOperator(orcale)
    circuit.append(groveoperator,range(3))
    circuit.measure(range(3),range(3))
    return circuit
circuit = puzzle()
backend = AerSimulator()
output = transpile(circuit,backend)
output = backend.run(output,shots=100).result()
output.get_counts()
plot_histogram(output.get_counts())

# Simple Tarrataca-style Quantum Production System (3-puzzle, 2-step rules)
# Requires qiskit and qiskit-aer installed.

# from qiskit import QuantumCircuit, transpile
# from qiskit_aer import AerSimulator
# from qiskit.visualization import plot_histogram

# # ---------------------------
# # PARAMETERS: change these if needed
# # ---------------------------
# initial_state_bits = "101"   # initial 3-bit state (q2 q1 q0 ordering used below)
# goal_state_bits    = "000"   # desired goal 3-bit state
# shots = 1024

# # ---------------------------
# # Helper: mapping of rule-index -> resulting state (manual / educational)
# # ---------------------------
# # For simplicity we predefine 4 'atomic' rules (per step). Each rule is a 3-bit target
# # delta relative to the current state. In a real QPS these would be reversible rule unitaries.
# # Here rules are:
# # 0 -> identity (do nothing)
# # 1 -> flip bit 0
# # 2 -> flip bit 1
# # 3 -> flip bit 2
# # Represented as bitstrings of which bits are toggled.
# rule_delta = {
#     0: "000",  # no-op
#     1: "001",  # flip q0
#     2: "010",  # flip q1
#     3: "100"   # flip q2
# }

# # ---------------------------
# # Circuit registers:
# # - state: 3 qubits (q0 = least significant bit)
# # - r1, r2: 2 qubits each encode 4 possible rules for step1 and step2
# # - anc: 1 ancilla for oracle phase flip
# # ---------------------------
# state_n = 3
# r_bits = 2  # log2(number_of_rules) = 2
# r1_n = r_bits
# r2_n = r_bits
# anc_n = 1

# total_qubits = state_n + r1_n + r2_n + anc_n
# qc = QuantumCircuit(total_qubits, r1_n + r2_n)  # classical bits store measured rule registers

# # layout indices
# state_idx = list(range(0, state_n))                    # [0,1,2]
# r1_idx = list(range(state_n, state_n + r1_n))          # [3,4]
# r2_idx = list(range(state_n + r1_n, state_n + r1_n + r2_n))  # [5,6]
# anc_idx = state_n + r1_n + r2_n                       # 7

# # ---------------------------
# # Prepare initial state on state register
# # initial_state_bits provided as string like "101" -> q2 q1 q0
# # We'll map initial_state_bits[0] -> state_idx[2], ... so ensure correct orientation:
# # We'll assume state_idx[2] is most significant q2; but we'll prepare matching bit order below.
# # ---------------------------
# # clear (circuit starts in |000>); apply X where initial bit == '1'
# for i, b in enumerate(reversed(initial_state_bits)):  # reversed so LSB-> q0 (state_idx[0])
#     if b == '1':
#         qc.x(state_idx[i])

# # ---------------------------
# # Prepare rule registers in uniform superposition (try all rules)
# # ---------------------------
# for q in r1_idx + r2_idx:
#     qc.h(q)

# # ---------------------------
# # Apply controlled rule 1 (step 1): for each rule value (00..11) toggle the state bits
# # Controlled by r1_idx (2 qubits). We implement value-controlled toggles using X to flip controls,
# # then use multi-controlled X (mcx) to toggle state qubits where needed.
# # ---------------------------
# # helper to apply controlled toggles: controls = r1_idx, when control value == v apply X on state bits indicated by delta
# def apply_controlled_rule(qc, controls, value_int, delta_bits, state_idx):
#     """Apply X gates on state positions where delta_bits has '1', controlled on 'controls' == value_int."""
#     bin_str = format(value_int, f'0{len(controls)}b')  # e.g. '01'
#     # flip controls where bin_str has '0' to make them all-ones control
#     for ctrl, bit in zip(controls, bin_str):
#         if bit == '0':
#             qc.x(ctrl)
#     # For each state qubit where delta bit is 1, perform multi-controlled X with controls -> target
#     # For small #controls (2) Qiskit's mcx supports 'noancilla'
#     for si, db in enumerate(reversed(delta_bits)):  # reversed to align LSB with state_idx[0]
#         if db == '1':
#             qc.mcx(controls, state_idx[si])  # flip that state qubit when controls match
#     # unflip the controls that were flipped
#     for ctrl, bit in zip(controls, bin_str):
#         if bit == '0':
#             qc.x(ctrl)

# # Apply step1: controlled by r1_idx for each of 4 rule values
# for v in range(4):
#     apply_controlled_rule(qc, r1_idx, v, rule_delta[v], state_idx)

# # ---------------------------
# # Apply controlled rule 2 (step 2) similarly, controlled by r2_idx
# # ---------------------------
# for v in range(4):
#     apply_controlled_rule(qc, r2_idx, v, rule_delta[v], state_idx)

# # ---------------------------
# # Oracle that flips phase if state == goal_state_bits
# # Implement phase oracle using ancilla: prepare ancilla in |-> so X control becomes Z-phase flip
# # Steps:
# #  - prepare ancilla in |1> then H -> |-> 
# #  - To check equality: flip state qubits where goal bit is 0 (so all controls become 1 for matching)
# #  - Use multi-controlled X with controls=state_idx and target=ancilla (mcx)
# #  - Uncompute flips and ancilla prep
# # ---------------------------
# # prepare ancilla in |-> :
# qc.x(anc_idx)
# qc.h(anc_idx)

# # flip state qubits where goal bit is '0' to convert equality test into all-ones test
# for i, b in enumerate(reversed(goal_state_bits)):
#     if b == '0':
#         qc.x(state_idx[i])

# # multi-controlled X: controlled on all state qubits -> flip ancilla
# qc.mcx(state_idx, anc_idx)

# # undo flips on state qubits
# for i, b in enumerate(reversed(goal_state_bits)):
#     if b == '0':
#         qc.x(state_idx[i])

# # unprepare ancilla
# qc.h(anc_idx)
# qc.x(anc_idx)

# # ---------------------------
# # Now perform diffusion (inversion about average) on rule registers (r1 + r2) jointly
# # We'll implement a simple diffusion on the 4-qubit rule register:
# #  - apply H on each rule qubit
# #  - X on each rule qubit
# #  - multi-controlled Z (using mcx + H on last) across the 4 rule qubits
# #  - X on each rule qubit
# #  - H on each rule qubit
# # For 4 controls we can use ancilla as needed. Here we reuse 'anc_idx' briefly (it's back to |0>).
# # ---------------------------
# rule_regs = r1_idx + r2_idx  # list of 4 rule qubits

# # diffusion (Grover) on rule_regs
# def diffusion(qc, regs, anc):
#     # H
#     for q in regs:
#         qc.h(q)
#     # X
#     for q in regs:
#         qc.x(q)
#     # multi-controlled Z: implement via mcx onto ancilla and then Z on ancilla
#     qc.h(regs[-1])  # convert target to Z-phase
#     qc.mcx(regs[:-1], regs[-1])  # controls = all but last, target = last
#     qc.h(regs[-1])
#     # X
#     for q in regs:
#         qc.x(q)
#     # H
#     for q in regs:
#         qc.h(q)

# # Apply one Grover iteration: oracle already applied above (phase flip on good states),
# # so now apply diffusion to amplify rule amplitudes.
# diffusion(qc, rule_regs, anc_idx)

# # ---------------------------
# # Measure the rule registers to classical bits to read the rule sequence
# # We measure r1 then r2 into classical bits 0..3
# # ---------------------------
# # classical register ordering in our QuantumCircuit created earlier: qc has classical bits = r1_n + r2_n
# # measure r1, r2
# for i, q in enumerate(r1_idx + r2_idx):
#     qc.measure(q, i)

# # Print the circuit (text)
# print(qc.draw())

# # ---------------------------
# # Run the circuit
# # ---------------------------
# backend = AerSimulator()
# compiled = transpile(qc, backend)
# job = backend.run(compiled, shots=shots)
# res = job.result()
# counts = res.get_counts()

# print("\nMeasured rule-register results (classical bits r1 then r2):")
# print(counts)

# # Interpret top result(s)
# top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
# print("\nTop measured sequences (rule indices r1,r2) and frequencies:")
# for k, v in top:
#     # classical string k has bits ordered 'r2 r1' depending on measurement ordering; we measured r1 then r2
#     print(k, v)

# # Show histogram (if running in notebook, this will display)
# plot_histogram(counts)

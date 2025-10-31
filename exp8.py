# Experiment No. 8 – Implement and Run Grover's Algorithm to Search for Marked State

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Marked state (the "key box" we want to find)
marked_state = '11'

# Step 1: Create 2-qubit quantum circuit with 2 classical bits
qc = QuantumCircuit(2, 2)

# Step 2: Apply Hadamard gates to create superposition
qc.h([0, 1])

# Step 3: Oracle – flips the phase of the marked state
# (For marked_state = '11', this applies a controlled-Z gate directly)
if marked_state[0] == '0':
    qc.x(0)
if marked_state[1] == '0':
    qc.x(1)

qc.cz(0, 1)

if marked_state[0] == '0':
    qc.x(0)
if marked_state[1] == '0':
    qc.x(1)

# Step 4: Diffusion operator (inversion about mean)
qc.h([0, 1])
qc.x([0, 1])
qc.h(1)
qc.cx(0, 1)
qc.h(1)
qc.x([0, 1])
qc.h([0, 1])

# Step 5: Measurement
qc.measure([0, 1], [0, 1])

# Display circuit
print(qc.draw("text"))

# Step 6: Run simulation
sim = AerSimulator()
compiled = transpile(qc, sim)
job = sim.run(compiled, shots=1024)
result = job.result()
counts = result.get_counts()

# Step 7: Display results
print("Marked state:", marked_state)
print("Measurement counts:", counts)

# Step 8: Plot histogram
plot_histogram(counts)
plt.show()
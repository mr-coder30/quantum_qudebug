from circuit_builder import CircuitBuilder
from executor import run_statevector, run_shots_simulator
import math

cb = CircuitBuilder(1)
cb.add_gate("h", target=0)

qc = cb.build()

print("=== Statevector mode ===")
sv = run_statevector(qc)
print(sv)

print("\n=== Shot-based simulator ===")
counts = run_shots_simulator(qc, shots=1000)
print(counts)

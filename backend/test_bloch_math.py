from circuit_builder import CircuitBuilder
from executor import run_statevector
from state_extractor import statevector_to_density_matrix, reduced_density_matrices
from bloch_math import bloch_vector, purity
import math

# Test 1: |0>
cb = CircuitBuilder(1)
qc = cb.build()

sv = run_statevector(qc)
rho = statevector_to_density_matrix(sv)
red = reduced_density_matrices(rho, 1)

print("Test |0>")
print("Bloch:", bloch_vector(red[0]))
print("Purity:", purity(red[0]))

# Test 2: |+>
cb = CircuitBuilder(1)
cb.add_gate("h", target=0)
qc = cb.build()

sv = run_statevector(qc)
rho = statevector_to_density_matrix(sv)
red = reduced_density_matrices(rho, 1)

print("\nTest |+>")
print("Bloch:", bloch_vector(red[0]))
print("Purity:", purity(red[0]))

# Test 3: Bell state
cb = CircuitBuilder(2)
cb.add_gate("h", target=0)
cb.add_gate("cx", target=1, control=0)
qc = cb.build()

sv = run_statevector(qc)
rho = statevector_to_density_matrix(sv)
red = reduced_density_matrices(rho, 2)

print("\nBell state qubit 0")
print("Bloch:", bloch_vector(red[0]))
print("Purity:", purity(red[0]))

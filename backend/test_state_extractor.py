from circuit_builder import CircuitBuilder
from executor import run_statevector
from state_extractor import statevector_to_density_matrix, reduced_density_matrices
import math

# Build Bell state
cb = CircuitBuilder(2)
cb.add_gate("h", target=0)
cb.add_gate("cx", target=1, control=0)

qc = cb.build()

sv = run_statevector(qc)
rho = statevector_to_density_matrix(sv)

reduced = reduced_density_matrices(rho, n_qubits=2)

print("Reduced density matrix of qubit 0:")
print(reduced[0])

print("\nReduced density matrix of qubit 1:")
print(reduced[1])

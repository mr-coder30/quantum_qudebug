import numpy as np
from qiskit.quantum_info import DensityMatrix, partial_trace


def statevector_to_density_matrix(statevector):
    """
    Convert Statevector to full density matrix.
    """
    return DensityMatrix(statevector)


def reduced_density_matrices(full_density_matrix, n_qubits):
    """
    Compute single-qubit reduced density matrices
    using partial trace.

    Returns:
        dict: {qubit_index: 2x2 DensityMatrix}
    """
    reduced = {}

    for qubit in range(n_qubits):
        # Trace out all other qubits
        trace_out = [i for i in range(n_qubits) if i != qubit]

        rho_i = partial_trace(full_density_matrix, trace_out)
        reduced[qubit] = rho_i

    return reduced

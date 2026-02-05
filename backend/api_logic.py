from executor import run_statevector
from state_extractor import statevector_to_density_matrix, reduced_density_matrices
from bloch_math import bloch_vector, purity


def analyze_circuit_step(qc, step_index, n_qubits):
    """
    Analyze circuit up to a given step index.
    Returns JSON-serializable Bloch data.
    """
    # Run deterministically
    sv = run_statevector(qc)

    # Density matrix
    rho = statevector_to_density_matrix(sv)

    # Reduced states
    reduced = reduced_density_matrices(rho, n_qubits)

    qubit_data = []

    for i in range(n_qubits):
        x, y, z = bloch_vector(reduced[i])
        p = purity(reduced[i])

        qubit_data.append({
            "index": i,
            "bloch": {
                "x": float(x),
                "y": float(y),
                "z": float(z)
            },
            "purity": float(p)
        })

    return qubit_data

import numpy as np
from qiskit_aer import AerSimulator
from qiskit.quantum_info import DensityMatrix, partial_trace
from bloch_math import bloch_vector


def counts_to_density_matrix(counts, n_qubits):
    shots = sum(counts.values())
    dim = 2 ** n_qubits

    rho = np.zeros((dim, dim), dtype=complex)

    for bitstring, count in counts.items():
        idx = int(bitstring, 2)
        rho[idx, idx] = count / shots

    return DensityMatrix(rho)


def shot_based_bloch_cloud(qc, n_qubits, shots=256, batches=30):
    backend = AerSimulator()

    qc_meas = qc.copy()
    qc_meas.measure_all()

    clouds = {q: [] for q in range(n_qubits)}

    for _ in range(batches):
        result = backend.run(qc_meas, shots=shots).result()
        counts = result.get_counts()

        rho_full = counts_to_density_matrix(counts, n_qubits)

        for q in range(n_qubits):
            reduced = partial_trace(
                rho_full,
                [i for i in range(n_qubits) if i != q]
            )
            x, y, z = bloch_vector(reduced)
            clouds[q].append({"x": x, "y": y, "z": z})

    return clouds

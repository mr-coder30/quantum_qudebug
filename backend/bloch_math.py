import numpy as np
from qiskit.quantum_info import Pauli


def bloch_vector(rho):
    """
    Compute Bloch vector (x, y, z) from a 2x2 DensityMatrix.
    """
    sigma_x = Pauli("X").to_matrix()
    sigma_y = Pauli("Y").to_matrix()
    sigma_z = Pauli("Z").to_matrix()

    rho_mat = rho.data

    x = np.real(np.trace(rho_mat @ sigma_x))
    y = np.real(np.trace(rho_mat @ sigma_y))
    z = np.real(np.trace(rho_mat @ sigma_z))

    return x, y, z


def purity(rho):
    """
    Compute purity Tr(rho^2).
    """
    rho_mat = rho.data
    return np.real(np.trace(rho_mat @ rho_mat))

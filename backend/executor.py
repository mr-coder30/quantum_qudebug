from qiskit_aer import AerSimulator
from qiskit import transpile
from qiskit.quantum_info import Statevector
from ibm_config import get_best_backend

def run_statevector(qc):
    """
    Deterministically compute the statevector
    directly from the circuit (no simulator).
    """
    return Statevector.from_instruction(qc)



def run_shots_simulator(qc, shots=1024):
    """
    Run circuit on Aer qasm simulator (shot-based).
    Measurement is added automatically.
    """
    backend = AerSimulator()

    qc_meas = qc.copy()
    qc_meas.measure_all()

    tqc = transpile(qc_meas, backend)
    result = backend.run(tqc, shots=shots).result()

    return result.get_counts()


def run_ibm_hardware(qc, shots=1024, min_qubits=2):
    """
    Run circuit on real IBM hardware (shot-based).
    Returns counts dictionary and backend info.
    """
    backend = get_best_backend(min_qubits=min_qubits)
    tqc = transpile(qc, backend)

    job = backend.run(tqc, shots=shots)
    result = job.result()
    counts = result.get_counts()

    return {
        "backend": backend.name,
        "counts": counts
    }

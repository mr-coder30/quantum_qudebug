import os
from dotenv import load_dotenv
from qiskit_ibm_runtime import QiskitRuntimeService

# Load .env file
load_dotenv()

IBM_TOKEN = os.getenv("IBM_QUANTUM_TOKEN")
IBM_INSTANCE = os.getenv("IBM_QUANTUM_INSTANCE")

if IBM_TOKEN is None:
    raise RuntimeError("IBM_QUANTUM_TOKEN not found in .env file")

if IBM_INSTANCE is None:
    raise RuntimeError("IBM_QUANTUM_INSTANCE not found in .env file")


def get_ibm_service():
    return QiskitRuntimeService(
        channel="ibm_quantum_platform",
        token=IBM_TOKEN,
        instance=IBM_INSTANCE
    )



def get_best_backend(min_qubits=2):
    service = get_ibm_service()

    backends = service.backends(
        operational=True,
        simulator=False,
        min_num_qubits=min_qubits
    )

    if not backends:
        raise RuntimeError("No operational IBM backends available")

    backends.sort(key=lambda b: b.status().pending_jobs)
    return backends[0]

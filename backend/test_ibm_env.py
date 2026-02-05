from ibm_config import get_best_backend

backend = get_best_backend(min_qubits=2)

print("Selected backend:")
print("Name:", backend.name)
print("Qubits:", backend.num_qubits)
print("Pending jobs:", backend.status().pending_jobs)

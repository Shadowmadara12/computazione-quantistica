from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService()

backends = service.backends(simulator=False)

print("Backend disponibili:\n")

for backend in backends:
    print(backend.name)
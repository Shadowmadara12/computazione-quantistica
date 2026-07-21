from qiskit_ibm_runtime import QiskitRuntimeService

QiskitRuntimeService.save_account(
    channel="ibm_quantum_platform",
    token="H46x4xiUKdV0Y8LpCvOlHs_o3OjlG4QCiOfphk1rbVL3",
    overwrite=True
)

print("Account IBM configurato correttamente!")
from qiskit_ibm_runtime import QiskitRuntimeService
service=QiskitRuntimeService()
job=service.job("d96g7n8tcv6s73djo480")
print("Job ID:", job.job_id())
print("Stato:",job.status())
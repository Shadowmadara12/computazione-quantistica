from qiskit_ibm_runtime import QiskitRuntimeService

# Connessione al servizio IBM
service = QiskitRuntimeService()

# Recupero del job
job = service.job("d96g7n8tcv6s73djo480")

print("Job ID:", job.job_id())
print("Stato:", job.status())

# Recupero del risultato
result = job.result()

# Primo risultato del Sampler
pub_result = result[0]

# Estrazione dei bit misurati
bit_array = pub_result.data.c

print("\nNumero di shot:", bit_array.num_shots)
print("Numero di bit:", bit_array.num_bits)

print("\nConteggi:")
print(bit_array.get_counts())
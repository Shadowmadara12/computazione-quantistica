from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

# =====================================================
# Connessione a IBM Quantum
# =====================================================

service = QiskitRuntimeService()

# Seleziona automaticamente il backend meno occupato
backend = service.least_busy(simulator=False)

print(f"\nBackend scelto: {backend.name}")

# =====================================================
# Creazione del circuito di Quantum Teleportation
# =====================================================

qc = QuantumCircuit(3, 3)

# Stato da teleportare
qc.h(0)

qc.barrier()

# Creazione della coppia entangled
qc.h(1)
qc.cx(1, 2)

qc.barrier()

# Operazioni di Alice
qc.cx(0, 1)
qc.h(0)

qc.barrier()

# Misure
qc.measure(0, 0)
qc.measure(1, 1)

qc.barrier()

# Correzioni classiche di Bob
with qc.if_test((qc.clbits[1], 1)):
    qc.x(2)

with qc.if_test((qc.clbits[0], 1)):
    qc.z(2)

qc.barrier()

# Misura finale
qc.measure(2, 2)

print("\nCircuito originale:\n")
print(qc.draw(output="text"))

# =====================================================
# Conversione del circuito nel formato ISA richiesto
# =====================================================

pm = generate_preset_pass_manager(
    backend=backend,
    optimization_level=1
)

isa_qc = pm.run(qc)

print("\nCircuito ISA:\n")
print(isa_qc.draw(output="text"))

# =====================================================
# Invio del circuito
# =====================================================

sampler = Sampler(mode=backend)

job = sampler.run([isa_qc])

print("\n========================================")
print("JOB INVIATO CON SUCCESSO!")
print("========================================")
print("Backend :", backend.name)
print("Job ID  :", job.job_id())

# =====================================================
# Attesa del risultato
# =====================================================

print("\nAttendo il completamento del job...")

result = job.result()

print("\n========================================")
print("RISULTATO")
print("========================================")

print(result)
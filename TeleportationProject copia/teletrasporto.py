"""
Progetto di Quantum Teleportation

Repository di riferimento:
https://github.com/Caephas/Quantum-teleportation

Il codice originale è stato adattato per essere compatibile con
Qiskit 2.5.0, sostituendo le parti non più aggiornate e migliorando
la visualizzazione del circuito e dei risultati.
"""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def quantum_teleportation(qubit_to_send_op='H', shots=1024):

    qc = QuantumCircuit(3, 3)

    # =====================================
    # Preparazione dello stato da teleportare
    # =====================================

    if qubit_to_send_op == 'H':
        qc.h(0)
    elif qubit_to_send_op == 'X':
        qc.x(0)
    elif qubit_to_send_op == 'Y':
        qc.y(0)
    elif qubit_to_send_op == 'Z':
        qc.z(0)
    elif qubit_to_send_op == 'S':
        qc.s(0)
    elif qubit_to_send_op == 'T':
        qc.t(0)
    else:
        raise ValueError("Porta non supportata")

    qc.barrier()

    # =====================================
    # Creazione della coppia entangled
    # =====================================

    qc.h(1)
    qc.cx(1, 2)

    qc.barrier()

    # =====================================
    # Operazioni di Alice
    # =====================================

    qc.cx(0, 1)
    qc.h(0)

    qc.barrier()

    # =====================================
    # Misura dei qubit di Alice
    # =====================================

    qc.measure(0, 0)
    qc.measure(1, 1)

    qc.barrier()

    # =====================================
    # Correzioni di Bob (VERSIONE MODERNA)
    # =====================================

    # Se il bit classico c1 vale 1 -> applica X
    with qc.if_test((qc.clbits[1], 1)):
        qc.x(2)

    # Se il bit classico c0 vale 1 -> applica Z
    with qc.if_test((qc.clbits[0], 1)):
        qc.z(2)

    qc.barrier()

    # Misura finale del qubit di Bob
    qc.measure(2, 2)

    # =====================================
    # Disegno del circuito
    # =====================================

    print("\nCircuito:\n")
    print(qc.draw(output="text"))

    # =====================================
    # Simulazione
    # =====================================

    simulator = AerSimulator()

    compiled_circuit = transpile(qc, simulator)

    result = simulator.run(compiled_circuit, shots=shots).result()

    counts = result.get_counts()

    print("\nRisultati:")
    print(counts)

    plot_histogram(counts)
    plt.show()


if __name__ == "__main__":
    quantum_teleportation('H')
import numpy as np
import time

# Padding the Gates up to higher qubits
def gen_matrix(gate, qub_cnt):
    identity = np.identity(1)
    for i in range(1, qub_cnt):
        identity = np.kron(identity, np.identity(2))
    return np.kron(gate, identity)

# Hadamard gate implementation
def H_gate(state, qub_cnt):
    H_gate = np.array([[1, 1], [1, -1]]) / (2 ** 0.5)
    H_gate = gen_matrix(H_gate, qub_cnt)
    return np.matmul(H_gate, state)

#CNOT gate implementation
def CNOT_gate(state):
    CNOT_gate = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
        [0, 0, 1, 0]
    ])
    return np.matmul(CNOT_gate, state)

# X_gate implementation
def X_gate(state, qub_cnt):
    X_gate = np.array([[0, 1], [1, 0]])
    X_gate = gen_matrix(X_gate, qub_cnt)
    return np.matmul(X_gate, state)

# Z_gate implementation
def Z_gate(state, qub_cnt):
    Z_gate = np.array([[1, 0], [0, -1]])
    Z_gate = gen_matrix(Z_gate, qub_cnt)
    return np.matmul(Z_gate, state)


def main():
    # Defining basic basis matrices
    ket_zero = np.array([1, 0])
    ket_one = np.array([0, 1])

    # Scaling basic 1 qubit matrices to 2 qubit matrices using tensor product
    state = np.kron(ket_zero, ket_zero)
    print("Initial state: ", state)

    # Starting time for the total program
    start_total = time.perf_counter()

    # Starting timer for the gate execution
    start_gate_time = time.perf_counter()

    # Hadamard gate execution
    state = H_gate(state, 2)

    # Ending timer for the gate execution
    end_gate_time = time.perf_counter()

    # Calculating the time difference for the gate execution
    h_time = (end_gate_time - start_gate_time) * 1000

    # CNOT gate execution on the vector
    state = CNOT_gate(state)

    # Ending timer for the total program execution
    end_total = time.perf_counter()

    # Calculating the time difference for total program execution
    total_time = (end_total - start_total) * 1000

    # Calculating probabilies of all the possible basis of a 2 qubit system and storing in an array
    prob = np.abs(state) ** 2

    # Printing the probabilities
    print("-----------FINAL SIMULATION REPORT--------------\n")
    print("Final State Vector:    " , state)
    print("Probability of |00>:   " , prob[0])
    print("Probability of |01>:   " , prob[1])
    print("Probability of |10>:   " , prob[2])
    print("Probability of |11>:   " , prob[3])

    # Printing the benchmark metrics
    print("\n\n----------------BENCHMARK METRICS (KPIs)-------------------\n")
    print(f"Number of Qubits:      2")
    print(f"State Vector Size:     {len(state)} elements")
    print(f"H-Gate Execution Time: {h_time:.4f} ms")
    print(f"Total Circuit Time:    {total_time:.4f} ms")

if __name__ == "__main__":
    main()
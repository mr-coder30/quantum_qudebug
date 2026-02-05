from qiskit import QuantumCircuit
import math


class CircuitBuilder:
    def __init__(self, n_qubits: int):
        if n_qubits < 1:
            raise ValueError("Number of qubits must be >= 1")

        self.n_qubits = n_qubits
        self.gates = []

    def add_gate(self, gate: str, target: int, control: int = None, param: float = None):
        self.gates.append({
            "gate": gate.lower(),
            "target": target,
            "control": control,
            "param": param
        })

    def build(self, upto: int = None) -> QuantumCircuit:
        """
        Debugger-correct semantics:
        upto = -1  -> initial state (NO gates)
        upto = 0   -> after gate 0
        upto = 1   -> after gate 1
        """
        qc = QuantumCircuit(self.n_qubits)

        if upto is None or upto < 0:
            return qc  # INITIAL STATE

        for i, g in enumerate(self.gates):
            if i > upto:
                break

            gate = g["gate"]
            t = g["target"]
            c = g["control"]
            p = g["param"]

            if gate == "x":
                qc.x(t)
            elif gate == "y":
                qc.y(t)
            elif gate == "z":
                qc.z(t)
            elif gate == "h":
                qc.h(t)
            elif gate == "rx":
                qc.rx(p, t)
            elif gate == "ry":
                qc.ry(p, t)
            elif gate == "rz":
                qc.rz(p, t)
            elif gate == "cx":
                if c is None:
                    raise ValueError("CX gate requires control qubit")
                qc.cx(c, t)
            else:
                raise ValueError(f"Unsupported gate: {gate}")

        return qc

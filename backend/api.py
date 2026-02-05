from circuit_builder import CircuitBuilder
from api_logic import analyze_circuit_step

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    n_qubits = data["n_qubits"]
    gates = data["gates"]
    step = data.get("step", None)

    cb = CircuitBuilder(n_qubits)

    for g in gates:
        cb.add_gate(
            gate=g["gate"],
            target=g["target"],
            control=g.get("control"),
            param=g.get("param")
        )

    qc = cb.build(upto=step)

    result = analyze_circuit_step(
        qc=qc,
        step_index=step,
        n_qubits=n_qubits
    )

    return jsonify({
        "step": step,
        "backend": "statevector",
        "n_qubits": n_qubits,
        "qubits": result
    })


from shot_clouds import shot_based_bloch_cloud


@app.route("/analyze_shots", methods=["POST"])
def analyze_shots():
    data = request.json

    n_qubits = data["n_qubits"]
    gates = data["gates"]
    step = data.get("step", -1)

    cb = CircuitBuilder(n_qubits)
    for g in gates:
        cb.add_gate(
            g["gate"],
            g["target"],
            g.get("control"),
            g.get("param")
        )

    qc = cb.build(step)

    clouds = shot_based_bloch_cloud(
        qc,
        n_qubits=n_qubits
    )

    return jsonify({
        "mode": "shots",
        "clouds": clouds
    })



if __name__ == "__main__":
    app.run(debug=True)

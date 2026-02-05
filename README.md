
# QuDebug — Quantum State Visualizer & Debugger

QuDebug is a **quantum circuit debugging tool** that lets you **see the internal state of each qubit** in a circuit using **Bloch sphere visualization**.

Instead of only showing final measurement results, QuDebug shows **what happens to every qubit at every step** of the circuit.

---

## What Problem This Solves

Typical quantum workflows:

* Build a circuit
* Run it
* Get measurement counts
* ❌ No idea *why* the result happened

QuDebug solves this by:

* Visualizing **intermediate qubit states**
* Making **entanglement visible** via reduced states
* Showing **statistical behavior** using shot-based dot clouds

---

## Key Features

* User-defined quantum circuits (choose qubits and gates)
* Step-by-step circuit execution
* One Bloch sphere **per qubit**
* Exact statevector visualization
* Shot-based Bloch **dot clouds**
* Clean separation between ideal and statistical behavior

---

## Tech Stack

**Backend**

* Python 3.9+
* Qiskit
* Qiskit Aer
* Flask + Flask-CORS
* NumPy

**Frontend**

* HTML, CSS, JavaScript
* Plotly.js (3D Bloch spheres)

---

## Project Structure

```
qudebug/
├── backend/
│   ├── api.py
│   ├── circuit_builder.py
│   ├── executor.py
│   ├── state_extractor.py
│   ├── bloch_math.py
│   └── shot_clouds.py
│
└── frontend/
    ├── index.html
    ├── styles.css
    └── bloch.js
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/qudebug.git
cd qudebug
```

---

### 2. Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install qiskit qiskit-aer flask flask-cors numpy
```

Start the backend server:

```bash
python3 api.py
```

Backend runs at:

```
http://127.0.0.1:5000
```

---

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend
python3 -m http.server 8000
```

Open in browser:

```
http://localhost:8000
```

---

## How to Use QuDebug

### 1. Create a Circuit

* Set the **number of qubits**
* Add gates (H, X, RX, CX, etc.)
* Gates are added to a timeline

---

### 2. Use the Step Slider

| Step | Meaning                          |
| ---- | -------------------------------- |
| `-1` | Initial state (no gates applied) |
| `0`  | After first gate                 |
| `1`  | After second gate                |
| `n`  | After gate `n`                   |

This lets you inspect the circuit **gate by gate**.

---

### 3. Visualization Modes

#### Statevector (Exact)

* Uses ideal simulation
* Shows a **single Bloch vector** per qubit
* Useful for understanding pure states and entanglement

#### Shot-Based (Cloud)

* Uses repeated measurements
* Reconstructs approximate states
* Shows **dot clouds** instead of single vectors
* Useful for understanding randomness and noise

Switch modes using the **Execution Mode** dropdown.

---

## Example: Bell State

1. Set **Qubits = 2**
2. Add:

   * `H` on qubit `0`
   * `CX` (control `0`, target `1`)
3. Move slider:

   * `-1` → both qubits at north pole
   * `0` → qubit 0 in superposition
   * `1` → both qubits collapse to center (entanglement)
4. Switch to **Shot-based mode** to see statistical clouds

---

## How to Interpret the Bloch Spheres

* **Long vector** → pure state
* **Short vector** → mixed state
* **Center collapse** → entanglement or decoherence
* **Tight cloud** → stable behavior
* **Wide cloud** → statistical noise

This behavior is **physically correct**, not an error.

---

## Who This Is For

* Students learning quantum computing
* Developers debugging quantum circuits
* Educators teaching Bloch spheres
* Anyone who wants intuition instead of raw math

---

## Notes

* Bloch spheres show **single-qubit reduced states**
* Entanglement appears as loss of purity
* Shot-based clouds show statistical effects, not bugs

---

## Future Work

* IBM Quantum hardware comparison
* Noise model overlays
* Fidelity tracking
* Circuit import/export

---

## Summary

QuDebug turns quantum circuits from **black boxes** into **inspectable systems**.

If you want to understand **why** your quantum circuit behaves the way it does, this tool is built for that.


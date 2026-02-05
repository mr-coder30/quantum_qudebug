let circuit = {
    n_qubits: 2,
    gates: []
};

const nQubitsInput = document.getElementById("n-qubits");
const setQubitsBtn = document.getElementById("set-qubits");
const gateType = document.getElementById("gate-type");
const targetInput = document.getElementById("target");
const controlInput = document.getElementById("control");
const angleInput = document.getElementById("angle");
const addGateBtn = document.getElementById("add-gate");
const gateList = document.getElementById("gate-list");
const clearBtn = document.getElementById("clear-circuit");

const slider = document.getElementById("step");
const stepValue = document.getElementById("step-value");

const executionMode = document.getElementById("execution-mode");


// ---------------- UI LOGIC ----------------

setQubitsBtn.onclick = () => {
    circuit.n_qubits = parseInt(nQubitsInput.value);
    circuit.gates = [];
    updateGateList();
    updateSlider();
    fetchAndRender(-1);
};

addGateBtn.onclick = () => {
    const gate = gateType.value;
    const target = parseInt(targetInput.value);
    const control = parseInt(controlInput.value);
    const angle = parseFloat(angleInput.value);

    if (target >= circuit.n_qubits) {
        alert("Invalid target qubit");
        return;
    }

    if (gate === "cx") {
        if (control >= circuit.n_qubits || control === target) {
            alert("Invalid control qubit");
            return;
        }
        circuit.gates.push({ gate, target, control });
    } else if (gate.startsWith("r")) {
        circuit.gates.push({ gate, target, param: angle });
    } else {
        circuit.gates.push({ gate, target });
    }

    updateGateList();
    updateSlider();
    fetchAndRender(parseInt(slider.value));
};

clearBtn.onclick = () => {
    circuit.gates = [];
    updateGateList();
    updateSlider();
    fetchAndRender(-1);
};

slider.oninput = () => {
    stepValue.innerText = slider.value;
    fetchAndRender(parseInt(slider.value));
};

function updateGateList() {
    gateList.innerHTML = "";
    circuit.gates.forEach((g, i) => {
        const li = document.createElement("li");
        li.textContent = `${i}: ${JSON.stringify(g)}`;
        gateList.appendChild(li);
    });
}

function updateSlider() {
    slider.min = -1;
    slider.max = circuit.gates.length - 1;
    slider.value = -1;
    stepValue.innerText = "-1";
}

// ---------------- BACKEND CALL ----------------

function fetchAndRender(step) {
    const endpoint =
        executionMode.value === "shots"
        ? "http://127.0.0.1:5000/analyze_shots"
        : "http://127.0.0.1:5000/analyze";

    fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            n_qubits: circuit.n_qubits,
            gates: circuit.gates,
            step: step
        })
    })
    .then(res => res.json())
    .then(data => {
        if (executionMode.value === "shots") {
            renderShotClouds(data.clouds);
        } else {
            renderAllBloch(data.qubits);
        }
    });
}


// ---------------- MULTI BLOCH RENDER ----------------

function renderAllBloch(qubits) {
    const grid = document.getElementById("bloch-grid");
    grid.innerHTML = "";

    qubits.forEach(q => {
        const div = document.createElement("div");
        div.className = "bloch-sphere";
        grid.appendChild(div);

        renderSingleBloch(q, div);
    });
}

function renderSingleBloch(q, container) {
    const sphere = {
        type: "surface",
        x: [], y: [], z: [],
        opacity: 0.15,
        showscale: false
    };

    const steps = 30;
    for (let i = 0; i <= steps; i++) {
        const theta = i * Math.PI / steps;
        const rowX = [], rowY = [], rowZ = [];

        for (let j = 0; j <= steps; j++) {
            const phi = j * 2 * Math.PI / steps;
            rowX.push(Math.sin(theta) * Math.cos(phi));
            rowY.push(Math.sin(theta) * Math.sin(phi));
            rowZ.push(Math.cos(theta));
        }

        sphere.x.push(rowX);
        sphere.y.push(rowY);
        sphere.z.push(rowZ);
    }

    const vector = {
        type: "scatter3d",
        mode: "lines+markers",
        x: [0, q.bloch.x],
        y: [0, q.bloch.y],
        z: [0, q.bloch.z],
        line: { width: 6 },
        marker: { size: 4 }
    };

    Plotly.newPlot(container, [sphere, vector], {
        title: `Qubit ${q.index} | Purity ${q.purity.toFixed(2)}`,
        scene: {
            xaxis: { range: [-1, 1] },
            yaxis: { range: [-1, 1] },
            zaxis: { range: [-1, 1] },
            aspectmode: "cube"
        },
        margin: { l: 0, r: 0, t: 30, b: 0 }
    });
}

function renderShotClouds(clouds) {
    const grid = document.getElementById("bloch-grid");
    grid.innerHTML = "";

    Object.keys(clouds).forEach(q => {
        const div = document.createElement("div");
        div.className = "bloch-sphere";
        grid.appendChild(div);

        const pts = clouds[q];

        Plotly.newPlot(div, [{
            type: "scatter3d",
            mode: "markers",
            x: pts.map(p => p.x),
            y: pts.map(p => p.y),
            z: pts.map(p => p.z),
            marker: {
                size: 3,
                opacity: 0.6
            }
        }], {
            title: `Qubit ${q} — Shot Cloud`,
            scene: {
                xaxis: { range: [-1, 1] },
                yaxis: { range: [-1, 1] },
                zaxis: { range: [-1, 1] },
                aspectmode: "cube"
            },
            margin: { l: 0, r: 0, t: 30, b: 0 }
        });
    });
}

// Initial render
fetchAndRender(-1);

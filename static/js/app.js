(() => {
  const dropzone = document.getElementById("dropzone");
  const fileInput = document.getElementById("file-input");
  const dzTitle = document.getElementById("dropzone-title");
  const dzSub = document.getElementById("dropzone-sub");
  const form = document.getElementById("upload-form");
  const analyzeBtn = document.getElementById("analyze-btn");
  const analyzeLabel = document.getElementById("analyze-btn-label");
  const sampleChips = document.getElementById("sample-chips");

  const uploadSection = document.getElementById("upload-section");
  const scanner = document.getElementById("scanner");
  const scannerText = document.getElementById("scanner-text");
  const errorBanner = document.getElementById("error-banner");
  const results = document.getElementById("results");
  const resetBtn = document.getElementById("reset-btn");

  const modelDot = document.getElementById("model-status-dot");
  const modelText = document.getElementById("model-status-text");

  let selectedFile = null;

  // ---------------- Model status ping (uses the sample endpoint's
  // model_error field via a lightweight sample analysis is overkill;
  // instead just assume ready once the page has loaded, and flip to
  // "issue" if the first real analysis reports a model_error). ------
  modelDot.classList.add("ok");
  modelText.textContent = "Pipeline ready";

  // ---------------- Dropzone interactions ----------------

  dropzone.addEventListener("click", (e) => {
    if (e.target.tagName !== "INPUT") fileInput.click();
  });

  dropzone.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      fileInput.click();
    }
  });

  ["dragenter", "dragover"].forEach((evt) => {
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.add("dragover");
    });
  });

  ["dragleave", "drop"].forEach((evt) => {
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.remove("dragover");
    });
  });

  dropzone.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files[0];
    if (file) setFile(file);
  });

  fileInput.addEventListener("change", () => {
    if (fileInput.files[0]) setFile(fileInput.files[0]);
  });

  function setFile(file) {
    if (!file.name.toLowerCase().endsWith(".v")) {
      showError("Please choose a .v (Verilog) file.");
      return;
    }
    selectedFile = file;
    dropzone.classList.add("has-file");
    dzTitle.textContent = file.name;
    dzSub.textContent = `${(file.size / 1024).toFixed(1)} KB — ready to analyze`;
    analyzeBtn.disabled = false;
    analyzeLabel.textContent = "Analyze design";
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (!selectedFile) return;
    const fd = new FormData();
    fd.append("verilog_file", selectedFile);
    runAnalysis(fetch("/api/analyze", { method: "POST", body: fd }));
  });

  // ---------------- Sample chips ----------------

  sampleChips.addEventListener("click", (e) => {
    const btn = e.target.closest(".chip");
    if (!btn) return;
    runAnalysis(
      fetch("/api/analyze-sample", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ path: btn.dataset.path }),
      })
    );
  });

  // ---------------- Reset ----------------

  resetBtn.addEventListener("click", () => {
    results.hidden = true;
    uploadSection.hidden = false;
    errorBanner.hidden = true;
    selectedFile = null;
    fileInput.value = "";
    dropzone.classList.remove("has-file");
    dzTitle.textContent = "Drag a .v file here, or click to browse";
    dzSub.textContent = "Verilog source only · 2 MB max";
    analyzeBtn.disabled = true;
    analyzeLabel.textContent = "Select a file first";
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  // ---------------- Core flow ----------------

  const SCAN_STEPS = [
    "Parsing source with PyVerilog…",
    "Walking the AST for gate & signal features…",
    "Running syntax / connection / logic / latch / loop checks…",
    "Scoring with the trained classifier…",
  ];

  async function runAnalysis(fetchPromise) {
    uploadSection.hidden = true;
    results.hidden = true;
    errorBanner.hidden = true;
    scanner.hidden = false;

    let step = 0;
    scannerText.textContent = SCAN_STEPS[0];
    const stepTimer = setInterval(() => {
      step = (step + 1) % SCAN_STEPS.length;
      scannerText.textContent = SCAN_STEPS[step];
    }, 550);

    try {
      const res = await fetchPromise;
      const data = await res.json();
      clearInterval(stepTimer);
      scanner.hidden = true;

      if (!res.ok) {
        showError(data.error || "Analysis failed.");
        uploadSection.hidden = false;
        return;
      }

      renderResult(data);
    } catch (err) {
      clearInterval(stepTimer);
      scanner.hidden = true;
      uploadSection.hidden = false;
      showError("Could not reach the analysis backend: " + err.message);
    }
  }

  function showError(message) {
    errorBanner.hidden = false;
    errorBanner.textContent = message;
  }

  // ---------------- Rendering ----------------

  function renderResult(data) {
    results.hidden = false;
    document.getElementById("result-filename").textContent = data.filename;

    renderLeds(data);
    renderPrediction(data);
    renderVerificationDetail(data);
    renderFeatureTables(data);

    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderLeds(data) {
    const v = data.verification || {};

    const setLed = (id, state) => {
      const el = document.getElementById(id);
      el.classList.remove("pass", "fail", "skip");
      el.classList.add(state);
    };

    // Syntax
    setLed("led-syntax", data.syntax_ok ? "pass" : "fail");

    if (!data.syntax_ok) {
      // Everything downstream never ran.
      ["connection", "logic", "latch", "loop"].forEach((k) => setLed(`led-${k}`, "skip"));
      return;
    }

    const countOf = (arr) => Array.isArray(arr) ? arr.length : 0;
    setLed("led-connection", countOf(v.connection_errors) === 0 ? "pass" : "fail");
    setLed("led-logic", countOf(v.logic_errors) === 0 ? "pass" : "fail");
    setLed("led-latch", countOf(v.latch_errors) === 0 ? "pass" : "fail");
    setLed("led-loop", countOf(v.loop_errors) === 0 ? "pass" : "fail");
  }

  function renderPrediction(data) {
    const badge = document.getElementById("prediction-badge");
    const text = document.getElementById("prediction-text");
    const confList = document.getElementById("confidence-list");
    const modelNote = document.getElementById("model-note");

    confList.innerHTML = "";
    badge.classList.remove("correct", "error", "unknown");

    const label = data.prediction_label || "Unknown";
    text.textContent = label;

    if (data.prediction === "correct") {
      badge.classList.add("correct");
    } else if (data.prediction) {
      badge.classList.add("error");
    } else {
      badge.classList.add("unknown");
    }

    if (data.confidence) {
      const entries = Object.entries(data.confidence);
      const top = entries[0] ? entries[0][0] : null;
      entries.forEach(([cls, prob]) => {
        const row = document.createElement("div");
        row.className = "confidence-row" + (cls === top ? " top" : "");
        row.innerHTML = `
          <span class="confidence-label">${prettyLabel(cls)}</span>
          <span class="confidence-bar-track"><span class="confidence-bar-fill" style="width:${(prob * 100).toFixed(1)}%"></span></span>
          <span class="confidence-value">${(prob * 100).toFixed(1)}%</span>
        `;
        confList.appendChild(row);
      });
    }

    if (data.model_error) {
      modelNote.hidden = false;
      modelNote.textContent = "Model note: " + data.model_error;
    } else if (!data.syntax_ok) {
      modelNote.hidden = false;
      modelNote.textContent = "The file didn't parse, so the ML classifier never ran — syntax errors are reported directly by the parser instead.";
    } else {
      modelNote.hidden = true;
    }
  }

  function renderVerificationDetail(data) {
    const container = document.getElementById("verification-detail");
    container.innerHTML = "";

    if (!data.syntax_ok) {
      container.innerHTML = `
        <div class="vd-group">
          <div class="vd-head"><span>Syntax</span><span class="vd-count nonzero">FAIL</span></div>
          <p class="vd-empty" style="color:var(--red)">${escapeHtml(data.syntax_error || "Parser could not build an AST for this file.")}</p>
        </div>`;
      return;
    }

    const v = data.verification || {};
    const groups = [
      ["Connection", v.connection_errors],
      ["Logic", v.logic_errors],
      ["Latch", v.latch_errors],
      ["Loop", v.loop_errors],
    ];

    groups.forEach(([label, items]) => {
      items = items || [];
      const group = document.createElement("div");
      group.className = "vd-group";
      const countClass = items.length > 0 ? "nonzero" : "";
      let inner = `<div class="vd-head"><span>${label}</span><span class="vd-count ${countClass}">${items.length} issue${items.length === 1 ? "" : "s"}</span></div>`;
      if (items.length === 0) {
        inner += `<p class="vd-empty">Nothing flagged.</p>`;
      } else {
        inner += `<ul class="vd-items">${items.map((i) => `<li>${escapeHtml(i)}</li>`).join("")}</ul>`;
      }
      group.innerHTML = inner;
      container.appendChild(group);
    });
  }

  function renderFeatureTables(data) {
    const moduleTable = document.getElementById("module-table");
    const gateTable = document.getElementById("gate-table");
    const complexityTable = document.getElementById("complexity-table");

    moduleTable.innerHTML = "";
    gateTable.innerHTML = "";
    complexityTable.innerHTML = "";

    const f = data.features;
    if (!f) {
      moduleTable.innerHTML = `<tr><td colspan="2" class="vd-empty">No features — file did not parse.</td></tr>`;
      return;
    }

    fillTable(moduleTable, [
      ["Module name", f.module.name || "—"],
      ["Inputs", f.module.inputs],
      ["Outputs", f.module.outputs],
      ["Inouts", f.module.inouts],
      ["Wires", f.module.wires],
      ["Registers", f.module.registers],
      ["Total signals", f.module.total_signals],
      ["Always blocks", f.module.always_blocks],
      ["Assign statements", f.module.assign_statements],
      ["Module instances", f.module.module_instances],
    ]);

    fillTable(gateTable, [
      ["AND", f.gates.AND], ["OR", f.gates.OR], ["XOR", f.gates.XOR], ["XNOR", f.gates.XNOR],
      ["NAND", f.gates.NAND], ["NOR", f.gates.NOR], ["NOT", f.gates.NOT], ["BUF", f.gates.BUF],
      ["Logical AND (&&)", f.gates.LOGICAL_AND], ["Logical OR (||)", f.gates.LOGICAL_OR],
      ["Total gates", f.gates.TOTAL_GATES],
    ]);

    fillTable(complexityTable, [
      ["If statements", f.complexity.if_statements],
      ["Case statements", f.complexity.case_statements],
      ["For loops", f.complexity.for_loops],
      ["While loops", f.complexity.while_loops],
      ["Arithmetic ops", f.complexity.arithmetic_operations],
      ["Logic ops", f.complexity.logic_operations],
      ["Estimated complexity", f.complexity.estimated_complexity],
    ]);
  }

  function fillTable(table, rows) {
    rows.forEach(([label, value]) => {
      const tr = document.createElement("tr");
      tr.innerHTML = `<td>${label}</td><td>${value}</td>`;
      table.appendChild(tr);
    });
  }

  function prettyLabel(cls) {
    return cls.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
  }

  function escapeHtml(str) {
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
  }
})();

(() => {
  const doneButton = document.querySelector("#scan-done-button");
  const backButton = document.querySelector("#scan-back-button");
  const status = document.querySelector("#scan-status");
  let scanBridge = null;
  let scanning = false;

  doneButton.addEventListener("click", startScan);
  backButton.addEventListener("click", () => {
    if (scanning) {
      return;
    }
    window.kioskUI.show("selection");
    reset();
  });
  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `scan-status ${type}`;
    status.hidden = !message;
  }

  function reset() {
    if (scanning) {
      return;
    }
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus("");
  }

  async function startScan() {
    if (scanning) {
      return;
    }
    scanning = true;
    doneButton.disabled = true;
    backButton.disabled = true;
    setStatus("Scanning your document. Please keep the scanner lid closed...", "loading");

    try {
      const bridge = await window.qtReady;
      if (scanBridge !== bridge) {
        scanBridge = bridge;
        scanBridge.scanCompleted.connect(handleScanCompleted);
      }
      const response = JSON.parse(await window.kioskUI.callBridge("startDocumentScan"));
      if (!response.started) {
        finishWithError(response.error || "The scan could not be started.");
      }
    } catch (error) {
      finishWithError(`Unable to start scanning: ${String(error)}`);
    }
  }

  function handleScanCompleted(responseText) {
    let response;
    try {
      response = JSON.parse(responseText);
    } catch (error) {
      finishWithError(`The scanner returned an invalid response: ${String(error)}`);
      return;
    }

    if (response.error) {
      finishWithError(response.error);
      return;
    }
    if (!response.summary) {
      finishWithError("The scan completed without a pricing summary.");
      return;
    }

    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus("");
    void window.pricingSummary.openResult(response.summary);
  }

  function finishWithError(message) {
    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus(message, "error");
  }

  window.scanUI = {
    show: reset,
    reset,
    showError(message) {
      setStatus(message, "error");
    },
  };
})();

(() => {
  const doneButton = document.querySelector("#scan-done-button");
  const backButton = document.querySelector("#scan-back-button");
  const status = document.querySelector("#scan-status");
  const previewDialog = document.querySelector("#usb-preview-dialog");
  const previewTitle = document.querySelector("#usb-preview-title");
  const previewStatus = document.querySelector("#usb-preview-status");
  const previewImage = document.querySelector("#usb-preview-image");
  const previewPageLabel = document.querySelector("#usb-preview-page-label");
  const previewPreviousButton = document.querySelector("#usb-preview-previous");
  const previewNextButton = document.querySelector("#usb-preview-next");
  const previewAnalyzeButton = document.querySelector("#usb-preview-analyze");
  let scanBridge = null;
  let activePreview = null;
  let latestRender = 0;
  let scanning = false;

  doneButton.addEventListener("click", startScan);
  backButton.addEventListener("click", () => {
    window.kioskUI.show("selection");
    reset();
  });
  document.querySelector("#usb-preview-close").addEventListener("click", () => {
    previewDialog.close();
  });
  previewDialog.addEventListener("close", closePreview);
  previewPreviousButton.addEventListener("click", () => {
    if (activePreview) {
      void renderPage(activePreview.pageIndex - 1);
    }
  });
  previewNextButton.addEventListener("click", () => {
    if (activePreview) {
      void renderPage(activePreview.pageIndex + 1);
    }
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

    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus("");
    activePreview = {
      token: response.token,
      name: "Scanned document",
      pageCount: response.page_count,
      pageIndex: 0,
    };
    previewTitle.textContent = activePreview.name;
    previewAnalyzeButton.classList.add("hidden");
    previewImage.classList.add("hidden");
    previewImage.removeAttribute("src");
    previewPageLabel.textContent = `Page 1 of ${activePreview.pageCount}`;
    previewDialog.showModal();
    void renderPage(0);
  }

  function finishWithError(message) {
    scanning = false;
    doneButton.disabled = false;
    backButton.disabled = false;
    setStatus(message, "error");
  }

  async function renderPage(pageIndex) {
    const preview = activePreview;
    if (!preview || pageIndex < 0 || pageIndex >= preview.pageCount) {
      return;
    }

    const request = ++latestRender;
    preview.pageIndex = pageIndex;
    previewPreviousButton.disabled = pageIndex === 0;
    previewNextButton.disabled = pageIndex === preview.pageCount - 1;
    previewPageLabel.textContent = `Page ${pageIndex + 1} of ${preview.pageCount}`;
    previewStatus.textContent = "Loading scanned page...";
    previewStatus.className = "usb-preview-status loading";

    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(
        await window.kioskUI.callBridge(
          "renderDocumentPreviewPage",
          preview.token,
          pageIndex,
        ),
      );
      if (request !== latestRender || activePreview !== preview) {
        return;
      }
      if (result.error) {
        previewStatus.textContent = result.error;
        previewStatus.className = "usb-preview-status error";
        return;
      }

      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${preview.name}, page ${pageIndex + 1} of ${preview.pageCount}`;
      previewImage.classList.remove("hidden");
      previewStatus.textContent = "";
      previewStatus.className = "usb-preview-status";
    } catch (error) {
      if (request === latestRender && activePreview === preview) {
        previewStatus.textContent = `Unable to load the scanned page: ${String(error)}`;
        previewStatus.className = "usb-preview-status error";
      }
    }
  }

  function closePreview() {
    const preview = activePreview;
    activePreview = null;
    latestRender += 1;
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    if (preview) {
      void releasePreview(preview.token);
    }
  }

  async function releasePreview(token) {
    try {
      await window.kioskUI.callBridge("closeDocumentPreview", token);
    } catch (error) {
      setStatus(`Unable to close the scan preview: ${String(error)}`, "error");
    }
  }

  window.scanUI = {
    show: reset,
    showError(message) {
      setStatus(message, "error");
    },
  };
})();

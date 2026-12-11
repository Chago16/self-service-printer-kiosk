(() => {
  const screen = document.querySelector("#printing-screen");
  if (!screen) {
    return;
  }

  const documentName = document.querySelector("#printing-document-name");
  const paymentDetail = document.querySelector("#printing-payment-detail");
  const pageIndicator = document.querySelector("#printing-page-indicator");
  const previousButton = document.querySelector("#printing-previous-button");
  const nextButton = document.querySelector("#printing-next-button");
  const status = document.querySelector("#printing-status");
  const previewImage = document.querySelector("#printing-preview-image");
  const printButton = document.querySelector("#printing-start-button");
  const finishButton = document.querySelector("#printing-finish-button");
  const thankYouButton = document.querySelector("#thank-you-another-button");
  let token = null;
  let selectedPages = [];
  let pageCount = 0;
  let currentPage = 0;
  let renderRequest = 0;
  let busy = false;
  let visible = false;
  let printSubmitted = false;
  let thankYouTimer = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `printing-status ${type}`;
  }

  function updatePageIndicator() {
    pageIndicator.textContent = pageCount
      ? `Selected page ${currentPage + 1} of ${pageCount} · document page ${selectedPages[currentPage]}`
      : "Page 0 of 0";
    previousButton.disabled = currentPage <= 0;
    nextButton.disabled = currentPage >= pageCount - 1;
  }

  async function renderCurrentPage() {
    const request = ++renderRequest;
    updatePageIndicator();
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    if (!token || pageCount < 1) {
      setStatus("The document preview is unavailable.", "error");
      return;
    }

    setStatus("Loading print preview...", "loading");
    try {
      const result = parseResult(
        await window.kioskUI.callBridge(
          "renderDocumentPreviewPage",
          token,
          selectedPages[currentPage] - 1,
        ),
      );
      if (!visible || request !== renderRequest) {
        return;
      }
      if (result.error || !result.image) {
        setStatus(result.error || "The selected page preview is unavailable.", "error");
        return;
      }
      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${documentName.textContent}, document page ${selectedPages[currentPage]}`;
      previewImage.classList.remove("hidden");
      setStatus("");
    } catch (error) {
      if (visible && request === renderRequest) {
        setStatus(`Unable to load this page preview: ${String(error)}`, "error");
      }
    }
  }

  async function printDocument() {
    if (busy) {
      return false;
    }
    busy = true;
    printButton.disabled = true;
    setStatus("Sending the document to the printer...", "loading");
    let completed = false;
    try {
      const result = parseResult(await window.kioskUI.callBridge("printDocument"));
      if (result.error) {
        setStatus(result.error, "error");
        printButton.disabled = false;
      } else if (result.completed) {
        printSubmitted = true;
        completed = true;
        setStatus(
          result.message ||
            (result.status === "submitted" ? "Print job sent." : "Printing completed."),
          "success",
        );
        printButton.classList.add("hidden");
      } else if (result.status === "failed") {
        setStatus(result.message || "The printer could not complete this job.", "error");
        printButton.disabled = false;
      } else {
        setStatus(
          result.message || "The print job was submitted. Please wait for the printer to finish.",
        );
        printButton.disabled = false;
      }
    } catch (error) {
      setStatus(`Unable to submit the print job: ${String(error)}`, "error");
      printButton.disabled = false;
    } finally {
      busy = false;
    }
    return completed ? finishTransaction() : false;
  }

  async function finishTransaction() {
    if (busy) {
      return false;
    }
    busy = true;
    finishButton.disabled = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("finishTransaction"));
      if (result.error) {
        setStatus(result.error, "error");
        finishButton.disabled = false;
        finishButton.textContent = "Retry Cleanup";
        finishButton.classList.remove("hidden");
        return false;
      }
      hide();
      window.kioskUI.show("thank-you-screen");
      await window.sessionCleanup.showIfNeeded(result);
      thankYouTimer = window.setTimeout(returnToHome, 5000);
      return true;
    } catch (error) {
      setStatus(`Unable to finish this transaction: ${String(error)}`, "error");
      finishButton.disabled = false;
      finishButton.textContent = "Retry Cleanup";
      finishButton.classList.remove("hidden");
      return false;
    } finally {
      busy = false;
    }
  }

  function returnToHome() {
    if (thankYouTimer !== null) {
      window.clearTimeout(thankYouTimer);
      thankYouTimer = null;
    }
    hide();
    window.kioskUI.show("selection");
    const selectionStatus = document.querySelector("#selection-status");
    selectionStatus.textContent = "";
    selectionStatus.classList.add("hidden");
    selectionStatus.classList.remove("error");
  }

  function show(payment) {
    visible = true;
    token = payment.preview_token || null;
    const pageTotal = Number(payment.page_count) || 0;
    printSubmitted = false;
    selectedPages = Array.isArray(payment.selected_pages) && payment.selected_pages.length
      ? payment.selected_pages.map(Number)
      : Array.from({ length: pageTotal }, (_, index) => index + 1);
    pageCount = selectedPages.length;
    previewImage.classList.toggle("grayscale-preview", payment.color_mode === "grayscale");
    currentPage = 0;
    busy = false;
    documentName.textContent = payment.document_name || "Document";
    paymentDetail.textContent =
      `Paid ${formatPrice(payment.amount_received)} of ${formatPrice(payment.amount_due)}.`;
    printButton.disabled = false;
    printButton.classList.remove("hidden");
    finishButton.disabled = false;
    finishButton.textContent = "Retry Cleanup";
    finishButton.classList.add("hidden");
    window.kioskUI.show("printing-screen");
    renderRequest += 1;
    if (pageCount > 0) {
      void renderCurrentPage();
    } else {
      updatePageIndicator();
      setStatus("The document was accepted, but no preview pages are available.", "error");
    }
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function hide() {
    visible = false;
    renderRequest += 1;
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    previewImage.classList.remove("grayscale-preview");
    token = null;
    printSubmitted = false;
    selectedPages = [];
    pageCount = 0;
    currentPage = 0;
  }

  previousButton.addEventListener("click", () => {
    if (currentPage > 0) {
      currentPage -= 1;
      void renderCurrentPage();
    }
  });
  nextButton.addEventListener("click", () => {
    if (currentPage < pageCount - 1) {
      currentPage += 1;
      void renderCurrentPage();
    }
  });
  printButton.addEventListener("click", () => {
    void printDocument();
  });
  finishButton.addEventListener("click", () => {
    void finishTransaction();
  });
  thankYouButton.addEventListener("click", returnToHome);

  window.printingUI = {
    show,
    hide,
    printAfterInactivity() {
      return printSubmitted ? finishTransaction() : printDocument();
    },
  };
})();

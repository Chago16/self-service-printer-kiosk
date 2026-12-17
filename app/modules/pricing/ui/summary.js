(() => {
  const screen = document.querySelector("#pricing-summary");
  if (!screen) {
    return;
  }

  const status = document.querySelector("#pricing-status");
  const documentName = document.querySelector("#pricing-document-name");
  const pageModeSelect = document.querySelector("#pricing-page-mode");
  const pageRangeWrap = document.querySelector("#pricing-page-range-wrap");
  const pageRangeInput = document.querySelector("#pricing-page-range");
  const orientationSelect = document.querySelector("#pricing-orientation");
  const colorModeSelect = document.querySelector("#pricing-color-mode");
  const previewStatus = document.querySelector("#pricing-preview-status");
  const previewStage = document.querySelector("#pricing-preview-stage");
  const previewImage = document.querySelector("#pricing-preview-image");
  const pageIndicator = document.querySelector("#pricing-page-indicator");
  const previousButton = document.querySelector("#pricing-previous");
  const nextButton = document.querySelector("#pricing-next");
  const pageStrip = document.querySelector("#pricing-page-strip");
  const continueButton = document.querySelector("#pricing-continue-payment");
  const state = {
    token: null,
    source: null,
    name: "",
    pages: [],
    currentPage: 1,
    pageMode: "all",
    orientation: "portrait",
    colorMode: "color",
    request: 0,
    pageRender: 0,
  };

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `pricing-status ${type}`;
  }

  function setPreviewStatus(message, type = "info") {
    previewStatus.textContent = message;
    previewStatus.className = `pricing-preview-status ${type}`;
  }

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function formatAdjustment(value) {
    const amount = Number(value);
    if (!Number.isFinite(amount)) {
      return "₱0.00";
    }
    const sign = amount > 0 ? "+" : amount < 0 ? "-" : "";
    return `${sign}₱${Math.abs(amount).toFixed(2)}`;
  }

  function pageDetection(page) {
    const coverage = Number(page.color_coverage);
    if (coverage <= 0) {
      return "Detected: no color (0% coverage)";
    }
    return `Color coverage detected: ${coverage.toFixed(2)}%`;
  }

  function renderPageStrip() {
    pageStrip.replaceChildren();
    const page = state.pages[state.currentPage - 1];
    if (!page) {
      return;
    }

    const card = document.createElement("div");
    card.className = "pricing-page-card";
    card.classList.toggle("excluded", !page.active);
    card.setAttribute(
      "aria-label",
      `Page ${page.page_number}, ${pageDetection(page)}, ${formatPrice(page.price)}, ${page.active ? "included" : "not included"}`,
    );

    const title = document.createElement("strong");
    title.textContent = `Page ${page.page_number}`;
    const detection = document.createElement("span");
    detection.className = "pricing-page-detection";
    detection.textContent = pageDetection(page);
    const appliedRate = document.createElement("span");
    appliedRate.className = "pricing-page-mode";
    appliedRate.textContent = `Rate: ${page.pricing_category}${state.colorMode === "grayscale" ? " · Grayscale" : ""}`;
    const price = document.createElement("span");
    price.className = "pricing-page-price";
    price.textContent = page.active ? formatPrice(page.price) : `Excluded · ${formatPrice(page.price)}`;

    card.append(title, detection, appliedRate, price);
    pageStrip.appendChild(card);
  }

  function renderBreakdown(summary) {
    document.querySelector("#pricing-active-page-count").textContent =
      String(summary.total_active_pages);
    document.querySelector("#pricing-black-page-count").textContent =
      `${summary.black_pages} ${summary.black_pages === 1 ? "page" : "pages"}`;
    document.querySelector("#pricing-color-page-count").textContent =
      `${summary.colored_pages} ${summary.colored_pages === 1 ? "page" : "pages"}`;
    document.querySelector("#pricing-black-subtotal").textContent =
      formatPrice(summary.black_subtotal);
    document.querySelector("#pricing-color-subtotal").textContent =
      formatPrice(summary.color_subtotal);
    document.querySelector("#pricing-original-total").textContent =
      formatPrice(summary.original_total);
    document.querySelector("#pricing-rounding-adjustment").textContent =
      formatAdjustment(summary.rounding_adjustment);
    document.querySelector("#pricing-grand-total").textContent =
      formatPrice(summary.grand_total);

    const tiers = document.querySelector("#pricing-color-tiers");
    tiers.replaceChildren();
    summary.color_tiers
      .filter((tier) => tier.page_count > 0)
      .forEach((tier) => {
        const row = document.createElement("div");
        const label = document.createElement("span");
        label.textContent = `${tier.label} · ${tier.page_count} ${tier.page_count === 1 ? "page" : "pages"}`;
        const subtotal = document.createElement("strong");
        subtotal.textContent = formatPrice(tier.subtotal);
        row.append(label, subtotal);
        tiers.appendChild(row);
      });
  }

  function renderQuote(result) {
    state.pages = result.pages;
    const selectedPages = state.pages.filter((page) => page.active);
    if (
      selectedPages.length &&
      !selectedPages.some((page) => page.page_number === state.currentPage)
    ) {
      state.currentPage = selectedPages[0].page_number;
    }
    renderBreakdown(result.summary);
    renderPageStrip();
    updatePageIndicator();
    continueButton.disabled = result.summary.total_active_pages < 1;
    setStatus(
      `${result.summary.total_active_pages} active ${result.summary.total_active_pages === 1 ? "page" : "pages"} · Estimated total ${formatPrice(result.summary.grand_total)}`,
      "success",
    );
  }

  function navigablePages() {
    return state.pageMode === "current"
      ? state.pages
      : state.pages.filter((page) => page.active);
  }

  function updatePageIndicator() {
    const pages = navigablePages();
    const pagePosition = pages.findIndex((page) => page.page_number === state.currentPage);
    pageIndicator.textContent =
      state.pageMode === "custom"
        ? `Page ${state.currentPage} of ${state.pages.length} · selected ${pagePosition + 1} of ${pages.length}`
        : `Page ${state.currentPage} of ${state.pages.length}`;
    previousButton.disabled = pagePosition <= 0;
    nextButton.disabled = pagePosition < 0 || pagePosition >= pages.length - 1;
  }

  async function renderCurrentPage() {
    if (!state.token || !state.pages.length) {
      return;
    }
    const pageIndex = state.currentPage - 1;
    const page = state.pages[pageIndex];
    if (!page) {
      return;
    }

    const request = ++state.pageRender;
    previewStage.classList.toggle("landscape", state.orientation === "landscape");
    previewImage.classList.toggle("grayscale-preview", state.colorMode === "grayscale");
    const pageIsLandscape = Number(page.page_width) > Number(page.page_height);
    previewImage.classList.toggle(
      "rotated",
      (state.orientation === "landscape") !== pageIsLandscape,
    );
    previewImage.classList.add("hidden");
    previewImage.removeAttribute("src");
    setPreviewStatus("Loading page preview...", "loading");
    updatePageIndicator();

    try {
      const result = parseResult(
        await kioskUI.callBridge("renderDocumentPreviewPage", state.token, pageIndex),
      );
      if (request !== state.pageRender) {
        return;
      }
      if (result.error) {
        setPreviewStatus(result.error, "error");
        return;
      }
      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${state.name}, page ${state.currentPage} of ${state.pages.length}`;
      previewImage.classList.remove("hidden");
      setPreviewStatus("");
    } catch (error) {
      if (request === state.pageRender) {
        setPreviewStatus(`Unable to load this page: ${String(error)}`, "error");
      }
    }
  }

  async function updateOptions() {
    if (!state.token) {
      return;
    }
    const request = ++state.request;
    state.pageMode = pageModeSelect.value;
    state.orientation = orientationSelect.value;
    state.colorMode = colorModeSelect.value;
    pageRangeWrap.classList.toggle("hidden", state.pageMode !== "custom");
    previewStage.classList.toggle("landscape", state.orientation === "landscape");

    try {
      const result = parseResult(
        await kioskUI.callBridge(
          "updatePricingSummaryOptions",
          state.token,
          state.pageMode,
          pageRangeInput.value,
          state.currentPage,
          state.orientation,
          state.colorMode,
        ),
      );
      if (request !== state.request) {
        return;
      }
      if (result.error) {
        continueButton.disabled = true;
        setStatus(result.error, "error");
        return;
      }
      renderQuote(result);
      await renderCurrentPage();
    } catch (error) {
      if (request === state.request) {
        continueButton.disabled = true;
        setStatus(`Unable to update the estimate: ${String(error)}`, "error");
      }
    }
  }

  async function selectPage(pageNumber) {
    if (!navigablePages().some((page) => page.page_number === pageNumber)) {
      return;
    }
    state.currentPage = pageNumber;
    renderPageStrip();
    updatePageIndicator();
    if (state.pageMode === "current") {
      await updateOptions();
    } else {
      await renderCurrentPage();
    }
  }

  function prepareSummary(name, source) {
    const request = ++state.request;
    state.pageRender += 1;
    state.name = name;
    state.source = source;
    state.token = null;
    state.pages = [];
    state.currentPage = 1;
    state.pageMode = "all";
    state.orientation = "portrait";
    state.colorMode = "color";
    pageModeSelect.value = state.pageMode;
    pageRangeInput.value = "";
    orientationSelect.value = state.orientation;
    colorModeSelect.value = state.colorMode;
    pageRangeWrap.classList.add("hidden");
    continueButton.disabled = true;
    documentName.textContent = name;
    document.querySelector("#pricing-back-button").textContent =
      source === "scan" ? "Back to scanner" : "Back to files";
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    previewImage.classList.remove("grayscale-preview");
    pageStrip.replaceChildren();
    setStatus("Analyzing pages and calculating the estimate...", "loading");
    setPreviewStatus("");
    kioskUI.show("pricing-summary");
    if (window.bluetoothUI) {
      window.bluetoothUI.hide();
    }
    return request;
  }

  // async function open(path, name, source) {
  //   const request = prepareSummary(name, source);

  //   try {
  //     const result = parseResult(
  //       await kioskUI.callBridge("openPricingSummary", path, source),
  //     );
  //     if (request !== state.request) {
  //       if (result.token) {
  //         await kioskUI.callBridge("closePricingSummary", result.token);
  //       }
  //       return;
  //     }
  //     if (result.error) {
  //       setStatus(result.error, "error");
  //       return;
  //     }
  //     state.token = result.token;
  //     documentName.textContent = result.document_name || name;
  //     state.currentPage = 1;
  //     renderQuote(result);
  //     await renderCurrentPage();
  //   } catch (error) {
  //     if (request === state.request) {
  //       setStatus(`Unable to prepare this document: ${String(error)}`, "error");
  //     }
  //   }
  // }

    async function open(path, name, source) {
    const files = Array.isArray(path) ? path : null;
    const isBatch = files && files.length > 1;

    const singlePath = files
      ? files[0]?.path
      : path;

    const displayName = isBatch
      ? `${files.length} selected documents`
      : name;

    const request = prepareSummary(displayName, source);

    try {
      const bridgeResult = isBatch
        ? await kioskUI.callBridge(
            "openUsbBatchPricingSummary",
            JSON.stringify(files.map((file) => file.path)),
          )
        : await kioskUI.callBridge(
            "openPricingSummary",
            singlePath,
            source,
          );

      const result = parseResult(bridgeResult);

      if (request !== state.request) {
        if (result.token) {
          await kioskUI.callBridge(
            "closePricingSummary",
            result.token,
          );
        }
        return;
      }

      if (result.error) {
        setStatus(result.error, "error");
        return;
      }

      state.token = result.token;
      documentName.textContent = result.document_name || displayName;
      state.currentPage = 1;

      renderQuote(result);
      await renderCurrentPage();

    } catch (error) {
      if (request === state.request) {
        setStatus(
          `Unable to prepare this document: ${String(error)}`,
          "error",
        );
      }
    }
  }

  async function continueToPayment() {
    continueButton.disabled = true;
    setStatus("Starting your payment session...", "loading");
    try {
      const result = parseResult(await kioskUI.callBridge("startPayment"));
      if (result.printer_attention_required) {
        if (window.printingUI) {
          window.printingUI.showAttention(result.message);
        }
        setStatus(result.message, "error");
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        continueButton.disabled = false;
        return;
      }
      window.paymentUI.show(result);
    } catch (error) {
      setStatus(`Unable to start payment: ${String(error)}`, "error");
      continueButton.disabled = false;
    }
  }

  async function openResult(result) {
    const request = prepareSummary(
      result && result.document_name ? result.document_name : "Scanned document",
      "scan",
    );
    const name = result && result.document_name ? result.document_name : "Scanned document";
    if (
      !result ||
      result.error ||
      !result.token ||
      !Array.isArray(result.pages) ||
      !result.summary
    ) {
      setStatus(
        result && result.error
          ? result.error
          : "The scanned document could not be prepared for pricing.",
        "error",
      );
      return;
    }

    state.token = result.token;
    try {
      renderQuote(result);
      await renderCurrentPage();
    } catch (error) {
      if (request === state.request) {
        setStatus(`Unable to show the scanned document estimate: ${String(error)}`, "error");
      }
    }
  }

  async function close() {
    if (!state.token) {
      navigateBack();
      return;
    }
    const token = state.token;
    const button = document.querySelector("#pricing-back-button");
    button.disabled = true;
    try {
      const result = parseResult(await kioskUI.callBridge("closePricingSummary", token));
      if (result.error) {
        setStatus(`Unable to close the document preview: ${result.error}`, "error");
        return;
      }
      state.request += 1;
      state.token = null;
      state.pageRender += 1;
      navigateBack();
    } catch (error) {
      setStatus(`Unable to close the document preview: ${String(error)}`, "error");
    } finally {
      button.disabled = false;
    }
  }

  function navigateBack() {
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    pageStrip.replaceChildren();
    const source = state.source;
    state.token = null;
    state.source = null;
    state.pages = [];
    if (source === "scan") {
      kioskUI.show("scan-retrieval");
      if (window.scanUI) {
        window.scanUI.show();
      }
      return;
    }
    kioskUI.show(source === "bluetooth" ? "retrieval" : "usb-retrieval");
    if (source === "bluetooth" && window.bluetoothUI) {
      window.bluetoothUI.show();
    }
  }

  pageModeSelect.addEventListener("change", () => {
    void updateOptions();
  });
  pageRangeInput.addEventListener("input", () => {
    if (pageModeSelect.value === "custom") {
      void updateOptions();
    }
  });
  orientationSelect.addEventListener("change", () => {
    void updateOptions();
  });
  colorModeSelect.addEventListener("change", () => {
    void updateOptions();
  });
  previousButton.addEventListener("click", () => {
    void selectPage(state.currentPage - 1);
  });
  nextButton.addEventListener("click", () => {
    void selectPage(state.currentPage + 1);
  });
  document.querySelector("#pricing-back-button").addEventListener("click", () => {
    void close();
  });
  continueButton.addEventListener("click", () => {
    void continueToPayment();
  });

  window.pricingSummary = { open, openResult };
})();

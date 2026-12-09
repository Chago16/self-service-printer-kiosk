(() => {
  const documentList = document.querySelector("#usb-document-list");
  const description = document.querySelector("#usb-description");
  const locationLabel = document.querySelector("#usb-location");
  const searchInput = document.querySelector("#usb-search");
  const searchWrapper = document.querySelector("#usb-search-wrap");
  const status = document.querySelector("#usb-status");
  const upButton = document.querySelector("#usb-up-button");
  const refreshButton = document.querySelector("#usb-refresh-button");
  const previewDialog = document.querySelector("#usb-preview-dialog");
  const previewTitle = document.querySelector("#usb-preview-title");
  const previewStatus = document.querySelector("#usb-preview-status");
  const previewImage = document.querySelector("#usb-preview-image");
  const previewPageLabel = document.querySelector("#usb-preview-page-label");
  const previewPreviousButton = document.querySelector("#usb-preview-previous");
  const previewNextButton = document.querySelector("#usb-preview-next");
  const previewAnalyzeButton = document.querySelector("#usb-preview-analyze");
  const previewableExtensions = new Set([".doc", ".docx", ".pdf"]);
  const pathHistory = [];
  let latestRequest = 0;
  let latestPreviewRender = 0;
  let activePreview = null;

  refreshButton.addEventListener("click", openUsbBrowser);
  upButton.addEventListener("click", () => {
    if (pathHistory.length > 1) {
      pathHistory.pop();
      void showDirectory(pathHistory[pathHistory.length - 1]);
    }
  });
  searchInput.addEventListener("input", filterEntries);
  document.querySelector("#usb-preview-close").addEventListener("click", () => {
    previewDialog.close();
  });
  previewDialog.addEventListener("close", closeActivePreview);
  previewPreviousButton.addEventListener("click", () => {
    if (activePreview) {
      void renderPreviewPage(activePreview.pageIndex - 1);
    }
  });
  previewNextButton.addEventListener("click", () => {
    if (activePreview) {
      void renderPreviewPage(activePreview.pageIndex + 1);
    }
  });
  previewAnalyzeButton.addEventListener("click", analyzeActivePdf);

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `usb-status ${type}`;
    status.hidden = !message;
  }

  function reset() {
    latestRequest += 1;
    pathHistory.length = 0;
    documentList.replaceChildren();
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.add("hidden");
    setStatus("");
  }

  function addEntryButton(iconText, titleText, detailText, className) {
    const button = document.createElement("button");
    button.className = `usb-entry ${className}`;

    const icon = document.createElement("span");
    icon.className = "usb-entry-icon";
    icon.textContent = iconText;
    icon.setAttribute("aria-hidden", "true");

    const text = document.createElement("span");
    text.className = "usb-entry-text";

    const title = document.createElement("span");
    title.className = "usb-entry-title";
    title.textContent = titleText;

    const detail = document.createElement("span");
    detail.className = "usb-entry-detail";
    detail.textContent = detailText;

    text.append(title, detail);
    button.append(icon, text);
    return button;
  }

  function formatDrive(drive) {
    if (drive.name.trim()) {
      return drive.name.trim();
    }

    const match = drive.path.match(/^([A-Za-z]:)/);
    return match ? `USB drive (${match[1]})` : "USB drive";
  }

  function formatLocation(path) {
    return path.split(/[\\/]+/).filter(Boolean).join(" / ");
  }

  async function openUsbBrowser() {
    const request = ++latestRequest;
    pathHistory.length = 0;
    documentList.replaceChildren();
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.remove("hidden");
    description.textContent =
      "Choose a drive to browse folders. PDFs are currently the only files the kiosk can analyze.";
    setStatus("Checking for USB drives...", "loading");

    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(await bridge.listUsbDrives());
      if (request !== latestRequest) {
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        return;
      }
      if (result.drives.length === 0) {
        setStatus("No USB drives found. Insert a drive, then select Refresh drives.", "empty");
        return;
      }

      setStatus(
        `${result.drives.length} USB ${result.drives.length === 1 ? "drive" : "drives"} found. Select one to browse.`,
      );
      result.drives.forEach((drive) => {
        const button = addEntryButton(
          "💾",
          formatDrive(drive),
          drive.path,
          "usb-drive-entry",
        );
        button.addEventListener("click", () => {
          pathHistory.length = 0;
          pathHistory.push(drive.path);
          void showDirectory(drive.path);
        });
        documentList.appendChild(button);
      });
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list USB drives: ${String(error)}`, "error");
      }
    }
  }

  async function showDirectory(path) {
    const request = ++latestRequest;
    documentList.replaceChildren();
    upButton.classList.toggle("hidden", pathHistory.length <= 1);
    locationLabel.textContent = `Location: ${formatLocation(path)}`;
    locationLabel.classList.remove("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    setStatus("Loading folders and supported documents...", "loading");

    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(await bridge.listUsbEntries(path));
      if (request !== latestRequest) {
        return;
      }
      if (result.error) {
        setStatus(result.error, "error");
        return;
      }
      if (result.entries.length === 0) {
        setStatus("No folders or supported documents in this folder.", "empty");
        return;
      }

      searchWrapper.classList.remove("hidden");
      result.entries.forEach((entry) => {
        const extension = entry.is_directory
          ? ""
          : `.${entry.name.split(".").pop().toLowerCase()}`;
        const button = addEntryButton(
          entry.is_directory ? "📁" : entry.name.toLowerCase().endsWith(".pdf") ? "📕" : "📄",
          entry.name,
          entry.is_directory ? "Folder" : `${extension.slice(1).toUpperCase()} document`,
          entry.is_directory ? "usb-folder-entry" : "usb-file-entry",
        );
        button.dataset.search = `${entry.name} ${entry.is_directory ? "folder" : "file"}`.toLowerCase();
        button.addEventListener("click", () => {
          if (entry.is_directory) {
            pathHistory.push(entry.path);
            void showDirectory(entry.path);
          } else if (previewableExtensions.has(extension)) {
            void openDocumentPreview(entry.path, entry.name, extension === ".pdf");
          } else {
            setStatus("Preview is available for PDF, DOC, and DOCX files.", "info");
          }
        });
        documentList.appendChild(button);
      });

      setStatus(`${result.entries.length} folders and files.`);
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list this USB folder: ${String(error)}`, "error");
      }
    }
  }

  function filterEntries() {
    const query = searchInput.value.trim().toLowerCase();
    let visibleCount = 0;
    documentList.querySelectorAll(".usb-entry").forEach((entry) => {
      const matches = entry.dataset.search.includes(query);
      entry.hidden = !matches;
      if (matches) {
        visibleCount += 1;
      }
    });

    if (query && visibleCount === 0) {
      setStatus("No folders or files match your search.", "empty");
    } else {
      setStatus(`${visibleCount} ${visibleCount === 1 ? "item" : "items"} shown.`);
    }
  }

  function setPreviewStatus(message, type = "info") {
    previewStatus.textContent = message;
    previewStatus.className = `usb-preview-status ${type}`;
  }

  async function openDocumentPreview(path, name, isPdf) {
    const request = ++latestPreviewRender;
    previewTitle.textContent = name;
    previewPageLabel.textContent = "Preparing preview...";
    previewImage.classList.add("hidden");
    previewImage.removeAttribute("src");
    previewAnalyzeButton.classList.toggle("hidden", !isPdf);
    previewDialog.showModal();
    setPreviewStatus("Preparing document preview...", "loading");

    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(await bridge.openDocumentPreview(path));
      if (request !== latestPreviewRender) {
        if (result.token) {
          await bridge.closeDocumentPreview(result.token);
        }
        return;
      }
      if (result.error) {
        setPreviewStatus(result.error, "error");
        previewPageLabel.textContent = "";
        return;
      }

      activePreview = {
        token: result.token,
        path,
        name,
        isPdf,
        pageCount: result.page_count,
        pageIndex: 0,
      };
      await renderPreviewPage(0);
    } catch (error) {
      if (request === latestPreviewRender) {
        setPreviewStatus(`Unable to preview this document: ${String(error)}`, "error");
        previewPageLabel.textContent = "";
      }
    }
  }

  async function renderPreviewPage(pageIndex) {
    const preview = activePreview;
    if (!preview || pageIndex < 0 || pageIndex >= preview.pageCount) {
      return;
    }

    const request = ++latestPreviewRender;
    preview.pageIndex = pageIndex;
    previewPreviousButton.disabled = pageIndex === 0;
    previewNextButton.disabled = pageIndex === preview.pageCount - 1;
    previewPageLabel.textContent = `Page ${pageIndex + 1} of ${preview.pageCount}`;
    setPreviewStatus("Loading page...", "loading");

    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(
        await bridge.renderDocumentPreviewPage(preview.token, pageIndex),
      );
      if (request !== latestPreviewRender || activePreview !== preview) {
        return;
      }
      if (result.error) {
        setPreviewStatus(result.error, "error");
        return;
      }

      previewImage.src = `data:image/png;base64,${result.image}`;
      previewImage.alt = `${preview.name}, page ${pageIndex + 1} of ${preview.pageCount}`;
      previewImage.classList.remove("hidden");
      setPreviewStatus("");
    } catch (error) {
      if (request === latestPreviewRender && activePreview === preview) {
        setPreviewStatus(`Unable to load this page: ${String(error)}`, "error");
      }
    }
  }

  async function analyzeActivePdf() {
    const preview = activePreview;
    if (!preview || !preview.isPdf) {
      return;
    }

    setPreviewStatus("Analyzing PDF...", "loading");
    try {
      const bridge = await window.qtReady;
      const result = await bridge.analyzeDocument(preview.path);
      if (activePreview !== preview) {
        return;
      }
      if (result.startsWith("ERROR:")) {
        setPreviewStatus(result.slice(6), "error");
      } else {
        setPreviewStatus(`Estimated total: ₱${result}`, "success");
      }
    } catch (error) {
      if (activePreview === preview) {
        setPreviewStatus(`Unable to analyze this PDF: ${String(error)}`, "error");
      }
    }
  }

  function closeActivePreview() {
    const preview = activePreview;
    activePreview = null;
    latestPreviewRender += 1;
    previewImage.removeAttribute("src");
    previewImage.classList.add("hidden");
    previewAnalyzeButton.classList.add("hidden");
    if (preview) {
      void releaseDocumentPreview(preview.token);
    }
  }

  async function releaseDocumentPreview(token) {
    try {
      const bridge = await window.qtReady;
      const result = JSON.parse(await bridge.closeDocumentPreview(token));
      if (result.error) {
        setStatus(result.error, "error");
      }
    } catch (error) {
      setStatus(`Unable to close document preview: ${String(error)}`, "error");
    }
  }

  window.usbBrowser = { open: openUsbBrowser, reset };
})();


(() => {
  const documentList = document.querySelector("#usb-document-list");
  const description = document.querySelector("#usb-description");
  const locationLabel = document.querySelector("#usb-location");
  const searchInput = document.querySelector("#usb-search");
  const searchWrapper = document.querySelector("#usb-search-wrap");
  const status = document.querySelector("#usb-status");
  const upButton = document.querySelector("#usb-up-button");
  const refreshButton = document.querySelector("#usb-refresh-button");
  const pagination = document.querySelector("#usb-pagination");
  const pageIndicator = document.querySelector("#usb-page-indicator");
  const previousPageButton = document.querySelector("#usb-page-previous");
  const nextPageButton = document.querySelector("#usb-page-next");

  // Multi-selection elements from index.html
  const selectionToolbar = document.querySelector("#usb-selection-toolbar");
  const selectedCount = document.querySelector("#usb-selected-count");
  const continueButton = document.querySelector("#usb-continue-button");

  const processingDialog = document.querySelector("#usb-processing-dialog");
  const previewableExtensions = new Set([".doc", ".docx", ".pdf"]);
  const pathHistory = [];
  const pageSize = 6;

  let latestRequest = 0;
  let entries = [];
  let currentPage = 0;

  // Stores selected files using their full paths as keys.
  const selectedFiles = new Map();

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `usb-status ${type}`;
    status.hidden = !message;
  }

  function updateSelectionUI() {
    const count = selectedFiles.size;

    if (selectionToolbar) {
      selectionToolbar.classList.toggle("hidden", count === 0);
    }

    if (selectedCount) {
      selectedCount.textContent =
        `${count} ${count === 1 ? "file" : "files"} selected`;
    }

    if (continueButton) {
      continueButton.disabled = count === 0;
    }
  }

  function toggleFileSelection(entry) {
    if (selectedFiles.has(entry.path)) {
      selectedFiles.delete(entry.path);
    } else {
      selectedFiles.set(entry.path, {
        path: entry.path,
        name: entry.name,
      });
    }

    updateSelectionUI();
    renderEntries();
  }

  // Continue with the selected documents.
  // 
  
    
  // Continue with the selected documents.
  if (continueButton) {
    continueButton.addEventListener("click", async () => {
      const files = Array.from(selectedFiles.values());

      if (files.length === 0 || continueButton.disabled) {
        return;
      }

      if (!window.pricingSummary?.open) {
        setStatus("Unable to open the pricing summary.", "error");
        return;
      }

      continueButton.disabled = true;

      try {
        // Show the loading modal first.
        if (processingDialog) {
          processingDialog.showModal();

          // Wait for the browser to render the modal.
          await new Promise(resolve => {
            requestAnimationFrame(() => {
              requestAnimationFrame(resolve);
            });
          });
        }

        // Start processing only after the modal has rendered.
        await window.pricingSummary.open(
          files,
          `${files.length} selected documents`,
          "usb",
        );

      } catch (error) {
        setStatus(
          `Unable to process selected documents: ${String(error)}`,
          "error",
        );

      } finally {
        if (processingDialog?.open) {
          processingDialog.close();
        }

        continueButton.disabled = false;
      }
    });
  }


  refreshButton.addEventListener("click", openUsbBrowser);

  upButton.addEventListener("click", () => {
    if (pathHistory.length > 1) {
      pathHistory.pop();
      void showDirectory(pathHistory[pathHistory.length - 1]);
    }
  });

  searchInput.addEventListener("input", filterEntries);

  previousPageButton.addEventListener("click", () => {
    if (currentPage > 0) {
      currentPage -= 1;
      renderEntries();
    }
  });

  nextPageButton.addEventListener("click", () => {
    const lastPage = Math.ceil(getFilteredEntries().length / pageSize) - 1;

    if (currentPage < lastPage) {
      currentPage += 1;
      renderEntries();
    }
  });

  function reset() {
    latestRequest += 1;
    pathHistory.length = 0;
    documentList.replaceChildren();
    entries = [];
    currentPage = 0;

    selectedFiles.clear();
    updateSelectionUI();

    pagination.classList.add("hidden");
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.add("hidden");

    setStatus("");
  }

  function addEntryButton(iconText, titleText, detailText, className) {
    const button = document.createElement("button");
    button.type = "button";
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

  // Creates a selectable file entry with a checkbox.
  function addFileEntry(item) {
    const label = document.createElement("label");
    label.className = `usb-entry ${item.className}`;

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.className = "usb-entry-checkbox";
    checkbox.checked = selectedFiles.has(item.entry.path);
    checkbox.disabled = !item.selectable;
    checkbox.setAttribute("aria-label", `Select ${item.titleText}`);

    checkbox.addEventListener("change", () => {
      if (item.selectable) {
        toggleFileSelection(item.entry);
      }
    });

    const icon = document.createElement("span");
    icon.className = "usb-entry-icon";
    icon.textContent = item.iconText;
    icon.setAttribute("aria-hidden", "true");

    const text = document.createElement("span");
    text.className = "usb-entry-text";

    const title = document.createElement("span");
    title.className = "usb-entry-title";
    title.textContent = item.titleText;

    const detail = document.createElement("span");
    detail.className = "usb-entry-detail";
    detail.textContent = item.selectable
      ? item.detailText
      : `${item.detailText} · Not supported`;

    text.append(title, detail);
    label.append(checkbox, icon, text);

    return label;
  }

  function getFilteredEntries() {
    const query = searchInput.value.trim().toLowerCase();

    return entries.filter((entry) => entry.search.includes(query));
  }

  function renderEntries() {
    const filteredEntries = getFilteredEntries();

    const pageCount = Math.max(
      1,
      Math.ceil(filteredEntries.length / pageSize)
    );

    currentPage = Math.min(currentPage, pageCount - 1);

    const pageEntries = filteredEntries.slice(
      currentPage * pageSize,
      (currentPage + 1) * pageSize
    );

    documentList.replaceChildren();

    pageEntries.forEach((item) => {
      if (item.kind === "file") {
        const fileElement = addFileEntry(item);
        documentList.appendChild(fileElement);
        return;
      }

      const button = addEntryButton(
        item.iconText,
        item.titleText,
        item.detailText,
        item.className
      );

      button.addEventListener("click", item.onSelect);
      documentList.appendChild(button);
    });

    pagination.classList.toggle(
      "hidden",
      filteredEntries.length <= pageSize
    );

    pageIndicator.textContent = `Page ${currentPage + 1} of ${pageCount}`;
    previousPageButton.disabled = currentPage === 0;
    nextPageButton.disabled = currentPage >= pageCount - 1;

    if (filteredEntries.length === 0) {
      setStatus(
        searchInput.value.trim()
          ? "No folders or files match your search."
          : "No folders or supported documents in this folder.",
        "empty"
      );
      return;
    }

    setStatus(
      `${filteredEntries.length} ${
        filteredEntries.length === 1 ? "item" : "items"
      } · Page ${currentPage + 1} of ${pageCount}.`
    );

    updateSelectionUI();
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
    entries = [];
    currentPage = 0;

    // A new drive selection starts with an empty selection.
    selectedFiles.clear();
    updateSelectionUI();

    pagination.classList.add("hidden");
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.remove("hidden");

    description.textContent =
      "Choose a drive to browse folders. Select PDF, DOC, or DOCX files using the checkboxes.";

    setStatus("Checking for USB drives...", "loading");

    try {
      const result = JSON.parse(
        await kioskUI.callBridge("listUsbDrives")
      );

      if (request !== latestRequest) {
        return;
      }

      if (result.error) {
        setStatus(result.error, "error");
        return;
      }

      if (result.drives.length === 0) {
        setStatus(
          "No USB drives found. Insert a drive, then select Refresh drives.",
          "empty"
        );
        return;
      }

      entries = result.drives.map((drive) => ({
        kind: "drive",
        iconText: "💾",
        titleText: formatDrive(drive),
        detailText: drive.path,
        className: "usb-drive-entry",
        search: `${formatDrive(drive)} ${drive.path}`.toLowerCase(),

        onSelect: () => {
          pathHistory.length = 0;
          pathHistory.push(drive.path);
          void showDirectory(drive.path);
        },
      }));

      renderEntries();
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list USB drives: ${String(error)}`, "error");
      }
    }
  }

  async function showDirectory(path) {
    const request = ++latestRequest;

    documentList.replaceChildren();
    entries = [];
    currentPage = 0;

    pagination.classList.add("hidden");
    upButton.classList.toggle("hidden", pathHistory.length <= 1);

    locationLabel.textContent = `Location: ${formatLocation(path)}`;
    locationLabel.classList.remove("hidden");

    searchWrapper.classList.add("hidden");
    searchInput.value = "";

    setStatus("Loading folders and supported documents...", "loading");

    try {
      const result = JSON.parse(
        await kioskUI.callBridge("listUsbEntries", path)
      );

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

      entries = result.entries.map((entry) => {
        const extension = entry.is_directory
          ? ""
          : `.${entry.name.split(".").pop().toLowerCase()}`;

        const isSelectable =
          !entry.is_directory && previewableExtensions.has(extension);

        if (entry.is_directory) {
          return {
            kind: "folder",
            iconText: "📁",
            titleText: entry.name,
            detailText: "Folder",
            className: "usb-folder-entry",
            search: `${entry.name} folder`.toLowerCase(),

            onSelect: () => {
              pathHistory.push(entry.path);
              void showDirectory(entry.path);
            },
          };
        }

        return {
          kind: "file",
          iconText: extension === ".pdf" ? "📕" : "📄",
          titleText: entry.name,
          detailText: `${extension.slice(1).toUpperCase()} document`,
          className: "usb-file-entry",
          search: `${entry.name} file`.toLowerCase(),
          selectable: isSelectable,
          entry: entry,
        };
      });

      renderEntries();
    } catch (error) {
      if (request === latestRequest) {
        setStatus(
          `Unable to list this USB folder: ${String(error)}`,
          "error"
        );
      }
    }
  }

  function filterEntries() {
    currentPage = 0;
    renderEntries();
  }

  window.usbBrowser = {
    open: openUsbBrowser,
    reset,
  };
})();

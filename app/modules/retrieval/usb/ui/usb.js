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
  const previewableExtensions = new Set([".doc", ".docx", ".pdf"]);
  const pathHistory = [];
  const pageSize = 6;
  let latestRequest = 0;
  let entries = [];
  let currentPage = 0;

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

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `usb-status ${type}`;
    status.hidden = !message;
  }

  function reset() {
    latestRequest += 1;
    pathHistory.length = 0;
    documentList.replaceChildren();
    entries = [];
    currentPage = 0;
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

  function getFilteredEntries() {
    const query = searchInput.value.trim().toLowerCase();
    return entries.filter((entry) => entry.search.includes(query));
  }

  function renderEntries() {
    const filteredEntries = getFilteredEntries();
    const pageCount = Math.max(1, Math.ceil(filteredEntries.length / pageSize));
    currentPage = Math.min(currentPage, pageCount - 1);
    const pageEntries = filteredEntries.slice(
      currentPage * pageSize,
      (currentPage + 1) * pageSize,
    );
    documentList.replaceChildren();

    pageEntries.forEach((item) => {
      const button = addEntryButton(
        item.iconText,
        item.titleText,
        item.detailText,
        item.className,
      );
      button.addEventListener("click", item.onSelect);
      documentList.appendChild(button);
    });

    pagination.classList.toggle("hidden", filteredEntries.length <= pageSize);
    pageIndicator.textContent = `Page ${currentPage + 1} of ${pageCount}`;
    previousPageButton.disabled = currentPage === 0;
    nextPageButton.disabled = currentPage >= pageCount - 1;

    if (filteredEntries.length === 0) {
      setStatus(
        searchInput.value.trim()
          ? "No folders or files match your search."
          : "No folders or supported documents in this folder.",
        "empty",
      );
      return;
    }
    setStatus(
      `${filteredEntries.length} ${filteredEntries.length === 1 ? "item" : "items"} · Page ${currentPage + 1} of ${pageCount}.`,
    );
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
    pagination.classList.add("hidden");
    locationLabel.classList.add("hidden");
    searchWrapper.classList.add("hidden");
    searchInput.value = "";
    upButton.classList.add("hidden");
    refreshButton.classList.remove("hidden");
    description.textContent =
      "Choose a drive to browse folders. Select a PDF, DOC, or DOCX file to review its pages and pricing.";
    setStatus("Checking for USB drives...", "loading");

    try {
      const result = JSON.parse(await kioskUI.callBridge("listUsbDrives"));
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

      entries = result.drives.map((drive) => ({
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
      const result = JSON.parse(await kioskUI.callBridge("listUsbEntries", path));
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
        return {
          iconText: entry.is_directory
            ? "📁"
            : entry.name.toLowerCase().endsWith(".pdf")
              ? "📕"
              : "📄",
          titleText: entry.name,
          detailText: entry.is_directory ? "Folder" : `${extension.slice(1).toUpperCase()} document`,
          className: entry.is_directory ? "usb-folder-entry" : "usb-file-entry",
          search: `${entry.name} ${entry.is_directory ? "folder" : "file"}`.toLowerCase(),
          onSelect: () => {
            if (entry.is_directory) {
              pathHistory.push(entry.path);
              void showDirectory(entry.path);
            } else if (previewableExtensions.has(extension)) {
              void window.pricingSummary.open(entry.path, entry.name, "usb");
            } else {
              setStatus("Pricing summary is available for PDF, DOC, and DOCX files.", "info");
            }
          },
        };
      });
      renderEntries();
    } catch (error) {
      if (request === latestRequest) {
        setStatus(`Unable to list this USB folder: ${String(error)}`, "error");
      }
    }
  }

  function filterEntries() {
    currentPage = 0;
    renderEntries();
  }

  window.usbBrowser = { open: openUsbBrowser, reset };
})();

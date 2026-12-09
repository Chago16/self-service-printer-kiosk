(() => {
  const documentList = document.querySelector("#usb-document-list");
  const description = document.querySelector("#usb-description");
  const locationLabel = document.querySelector("#usb-location");
  const searchInput = document.querySelector("#usb-search");
  const searchWrapper = document.querySelector("#usb-search-wrap");
  const status = document.querySelector("#usb-status");
  const upButton = document.querySelector("#usb-up-button");
  const refreshButton = document.querySelector("#usb-refresh-button");
  const previewableExtensions = new Set([".doc", ".docx", ".pdf"]);
  const pathHistory = [];
  let latestRequest = 0;

  refreshButton.addEventListener("click", openUsbBrowser);
  upButton.addEventListener("click", () => {
    if (pathHistory.length > 1) {
      pathHistory.pop();
      void showDirectory(pathHistory[pathHistory.length - 1]);
    }
  });
  searchInput.addEventListener("input", filterEntries);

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
            void window.pricingSummary.open(entry.path, entry.name, "usb");
          } else {
            setStatus("Pricing summary is available for PDF, DOC, and DOCX files.", "info");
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

  window.usbBrowser = { open: openUsbBrowser, reset };
})();

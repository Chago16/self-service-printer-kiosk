const selection = document.querySelector("#selection");
const retrieval = document.querySelector("#retrieval");
const documentList = document.querySelector("#document-list");
const retrievalTitle = document.querySelector("#retrieval-title");

document.querySelectorAll(".source-button").forEach((button) => {
  button.addEventListener("click", () => openSource(button.dataset.source));
});

document.querySelector("#back-button").addEventListener("click", () => {
  kioskUI.show("selection");
});

function openSource(source) {
  kioskUI.show("retrieval");
  documentList.replaceChildren();

  if (source !== "usb") {
    retrievalTitle.textContent =
      source === "bluetooth" ? "Bluetooth Transfer" : "Document Scanner";
    kioskUI.showMessage("This hardware integration is not configured yet.");
    return;
  }

  retrievalTitle.textContent = "USB Documents";
  if (!window.kioskBridge) {
    kioskUI.showMessage("Backend bridge is not available.");
    return;
  }

  window.kioskBridge.listUsbDocuments().forEach((path) => {
    const button = document.createElement("button");
    button.className = "document-button";
    button.textContent = path.split(/[\\\\/]/).pop();
    button.addEventListener("click", () => {
      const result = window.kioskBridge.analyzeDocument(path);
      if (result.startsWith("ERROR:")) {
        kioskUI.showMessage(result.slice(6));
      } else {
        kioskUI.showMessage(`Estimated total: ₱${result}`);
      }
    });
    documentList.appendChild(button);
  });
}

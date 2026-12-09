const documentList = document.querySelector("#document-list");
const retrievalTitle = document.querySelector("#retrieval-title");
const bluetoothPanel = document.querySelector("#bluetooth-panel");

document.querySelectorAll(".source-button").forEach((button) => {
  button.addEventListener("click", () => openSource(button.dataset.source));
});

document.querySelector("#back-button").addEventListener("click", () => {
  bluetoothUI.hide();
  kioskUI.show("selection");
});

async function openSource(source) {
  bluetoothUI.hide();
  kioskUI.show("retrieval");
  documentList.replaceChildren();
  documentList.classList.toggle("hidden", source === "bluetooth");
  bluetoothPanel.classList.toggle("hidden", source !== "bluetooth");
  kioskUI.clearMessage();

  try {
    const selectedSource = await kioskUI.callBridge("selectSource", source);
    if (selectedSource.startsWith("ERROR:")) {
      kioskUI.showMessage(selectedSource.slice(6));
      return;
    }

    if (source === "bluetooth") {
      retrievalTitle.textContent = "Bluetooth Transfer";
      bluetoothUI.show();
      return;
    }

    bluetoothUI.hide();
    if (source !== "usb") {
      retrievalTitle.textContent = "Document Scanner";
      kioskUI.showMessage("This hardware integration is not configured yet.");
      return;
    }

    retrievalTitle.textContent = "USB Documents";
    documentList.classList.remove("hidden");
    const paths = await kioskUI.callBridge("listUsbDocuments");
    kioskUI.renderDocuments(paths);
  } catch (error) {
    kioskUI.showMessage(error.message);
  }
}

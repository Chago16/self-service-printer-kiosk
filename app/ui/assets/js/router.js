const documentList = document.querySelector("#document-list");
const retrievalTitle = document.querySelector("#retrieval-title");
const bluetoothPanel = document.querySelector("#bluetooth-panel");

document.querySelectorAll(".source-button").forEach((button) => {
  button.addEventListener("click", () => openSource(button.dataset.source));
});

document.querySelector("#back-button").addEventListener("click", () => {
  bluetoothUI.hide();
  window.usbBrowser.reset();
  kioskUI.show("selection");
});

document.querySelector("#usb-back-button").addEventListener("click", () => {
  window.usbBrowser.reset();
  kioskUI.show("selection");
});

async function openSource(source) {
  bluetoothUI.hide();
  window.usbBrowser.reset();
  documentList.replaceChildren();
  kioskUI.clearMessage();
  const isUsb = source === "usb";
  kioskUI.show(isUsb ? "usb-retrieval" : "retrieval");
  documentList.classList.toggle("hidden", isUsb || source === "bluetooth");
  bluetoothPanel.classList.toggle("hidden", source !== "bluetooth");

  try {
    const selectedSource = await kioskUI.callBridge("selectSource", source);
    if (selectedSource.startsWith("ERROR:")) {
      if (isUsb) {
        kioskUI.show("retrieval");
      }
      kioskUI.showMessage(selectedSource.slice(6));
      return;
    }

    if (isUsb) {
      window.usbBrowser.open();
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
  } catch (error) {
    if (isUsb) {
      kioskUI.show("retrieval");
    }
    kioskUI.showMessage(error.message);
  }
}

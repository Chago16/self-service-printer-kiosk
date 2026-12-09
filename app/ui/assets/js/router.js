const retrievalDocumentList = document.querySelector("#document-list");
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
  retrievalDocumentList.replaceChildren();
  kioskUI.clearMessage();
  const isUsb = source === "usb";
  const isScan = source === "scan";
  kioskUI.show(isUsb ? "usb-retrieval" : isScan ? "scan-retrieval" : "retrieval");
  retrievalDocumentList.classList.toggle(
    "hidden",
    isUsb || isScan || source === "bluetooth",
  );
  bluetoothPanel.classList.toggle("hidden", source !== "bluetooth");
  if (isScan) {
    window.scanUI.show();
  }

  try {
    const selectedSource = await kioskUI.callBridge("selectSource", source);
    if (selectedSource.startsWith("ERROR:")) {
      if (isUsb) {
        kioskUI.show("retrieval");
      }
      if (isScan) {
        window.scanUI.showError(selectedSource.slice(6));
      } else {
        kioskUI.showMessage(selectedSource.slice(6));
      }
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

    if (isScan) {
      retrievalTitle.textContent = "Document Scanner";
      return;
    }
  } catch (error) {
    if (isUsb) {
      kioskUI.show("retrieval");
    }
    if (isScan) {
      window.scanUI.showError(error.message);
    } else {
      kioskUI.showMessage(error.message);
    }
  }
}

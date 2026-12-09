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

document.querySelector("#usb-back-button").addEventListener("click", () => {
  window.usbBrowser.reset();
  kioskUI.show("selection");
});

function openSource(source) {
  if (source !== "usb") {
    kioskUI.show("retrieval");
    documentList.replaceChildren();
    retrievalTitle.textContent =
      source === "bluetooth" ? "Bluetooth Transfer" : "Document Scanner";
    kioskUI.showMessage("This hardware integration is not configured yet.");
    return;
  }

  kioskUI.show("usb-retrieval");
  window.usbBrowser.open();
}

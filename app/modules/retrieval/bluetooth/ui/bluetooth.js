(() => {
  const bluetoothPanel = document.querySelector("#bluetooth-panel");
  const bluetoothStatus = document.querySelector("#bluetooth-status");
  const bluetoothDestination = document.querySelector("#bluetooth-destination");
  const retryButton = document.querySelector("#retry-bluetooth-receiver");
  const documentList = document.querySelector("#document-list");
  const retrievalScreen = document.querySelector("#retrieval");
  let pollTimer = null;
  let pollInProgress = false;
  let lastDocumentPaths = null;

  async function updateBluetoothScreen() {
    if (pollInProgress) {
      return;
    }
    pollInProgress = true;

    try {
      bluetoothStatus.textContent = await kioskUI.callBridge("bluetoothStatus");
      bluetoothDestination.textContent = await kioskUI.callBridge("bluetoothReceiveDirectory");
      retryButton.classList.toggle("hidden", !bluetoothStatus.textContent.startsWith("Unavailable:"));
      const paths = await kioskUI.callBridge("listBluetoothDocuments");
      retrievalScreen.classList.toggle("has-documents", paths.length > 0);
      const serializedPaths = JSON.stringify(paths);
      if (serializedPaths !== lastDocumentPaths) {
        const previousPaths = lastDocumentPaths === null
          ? null
          : new Set(JSON.parse(lastDocumentPaths));
        lastDocumentPaths = serializedPaths;
        if (paths.length) {
          documentList.classList.remove("hidden");
          kioskUI.renderDocuments(paths);
        } else {
          documentList.replaceChildren();
          documentList.classList.add("hidden");
          document.querySelector("#bluetooth-pagination").classList.add("hidden");
          kioskUI.clearMessage();
        }
        if (previousPaths !== null) {
          const newlyReceived = paths.filter((path) => !previousPaths.has(path));
          if (newlyReceived.length > 0) {
            const path = newlyReceived[0];
            await window.pricingSummary.open(path, path.split(/[\\/]/).pop(), "bluetooth");
          }
        }
      }
    } catch (error) {
      bluetoothStatus.textContent = error.message;
      retryButton.classList.remove("hidden");
    } finally {
      pollInProgress = false;
    }
  }

  retryButton.addEventListener("click", async () => {
    retryButton.disabled = true;

    try {
      const result = await kioskUI.callBridge("restartBluetoothReceiver");
      if (result.startsWith("ERROR:")) {
        bluetoothStatus.textContent = result.slice(6);
      } else {
        bluetoothStatus.textContent = result;
      }
    } catch (error) {
      bluetoothStatus.textContent = error.message;
    } finally {
      retryButton.disabled = false;
    }
  });

  window.bluetoothUI = {
    show() {
      bluetoothPanel.classList.remove("hidden");
      updateBluetoothScreen();
      pollTimer = window.setInterval(updateBluetoothScreen, 1500);
    },

    hide() {
      bluetoothPanel.classList.add("hidden");
      if (pollTimer !== null) {
        window.clearInterval(pollTimer);
        pollTimer = null;
      }
    },
  };
})();

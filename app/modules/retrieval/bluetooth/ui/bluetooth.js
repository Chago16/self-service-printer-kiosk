(() => {
  const bluetoothPanel = document.querySelector("#bluetooth-panel");
  const receiverIndicator = document.querySelector("#bluetooth-receiver-indicator");
  const receiverMessage = document.querySelector("#bluetooth-receiver-message");
  const bluetoothDestination = document.querySelector("#bluetooth-destination");
  const retryButton = document.querySelector("#retry-bluetooth-receiver");
  const documentList = document.querySelector("#document-list");
  const retrievalScreen = document.querySelector("#retrieval");
  let pollTimer = null;
  let pollInProgress = false;
  let lastDocumentPaths = null;
  let redirectTimer = null;
  let pendingRedirectPath = null;

  const noBluetoothMessage = "No bluetooth detected";
  const assistanceMessage = "Bluetooth is not activated, kindly ask for assistance.";

  function setReceiverMessage(message, state) {
    receiverIndicator.dataset.state = state;
    receiverMessage.textContent = message;
  }

  function updateReceiverStatus(status) {
    if (redirectTimer !== null) {
      return;
    }

    const unavailable =
      status === assistanceMessage ||
      status.startsWith("Unavailable:");
    retryButton.classList.toggle("hidden", !unavailable);

    if (status === noBluetoothMessage) {
      setReceiverMessage(noBluetoothMessage, "error");
    } else if (unavailable) {
      setReceiverMessage(assistanceMessage, "error");
    } else if (status === "Ready to receive a Bluetooth file." || status.startsWith("Received ")) {
      setReceiverMessage("Waiting for your files", "waiting");
    } else if (status === "Receiving a Bluetooth transfer...") {
      setReceiverMessage("Receiving your file...", "receiving");
    } else if (status === "Bluetooth receiver is starting.") {
      setReceiverMessage("Starting the Bluetooth receiver...", "starting");
    } else if (status.startsWith("Transfer rejected:")) {
      setReceiverMessage("The file could not be received. Please check the file and try again.", "error");
    } else if (status.startsWith("Bluetooth transfer failed:") ||
               status.startsWith("Bluetooth transfer interrupted:")) {
      setReceiverMessage("The file transfer was interrupted. Please try sending it again.", "error");
    } else {
      setReceiverMessage(status, "error");
    }
  }

  function announceReceivedFile(path) {
    if (redirectTimer !== null) {
      return;
    }
    pendingRedirectPath = path;
    setReceiverMessage("File received. Redirecting to preview in 3 seconds...", "received");
    redirectTimer = window.setTimeout(() => {
      const receivedPath = pendingRedirectPath;
      redirectTimer = null;
      pendingRedirectPath = null;
      if (receivedPath) {
        void window.pricingSummary.open(
          receivedPath,
          receivedPath.split(/[\\/]/).pop(),
          "bluetooth",
        );
      }
    }, 3000);
  }

  async function updateBluetoothScreen() {
    if (pollInProgress) {
      return;
    }
    pollInProgress = true;

    try {
      const receiverStatus = await kioskUI.callBridge("bluetoothStatus");
      updateReceiverStatus(receiverStatus);
      bluetoothDestination.textContent = await kioskUI.callBridge("bluetoothReceiveDirectory");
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
            announceReceivedFile(newlyReceived[0]);
          }
        }
      }
    } catch (error) {
      updateReceiverStatus(error.message);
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
        updateReceiverStatus(result.slice(6));
      } else {
        updateReceiverStatus(result);
      }
    } catch (error) {
      updateReceiverStatus(error.message);
      retryButton.classList.remove("hidden");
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
      if (redirectTimer !== null) {
        window.clearTimeout(redirectTimer);
        redirectTimer = null;
        pendingRedirectPath = null;
      }
    },
  };
})();

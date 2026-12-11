(() => {
  const bluetoothPanel = document.querySelector("#bluetooth-panel");
  const receiverIndicator = document.querySelector("#bluetooth-receiver-indicator");
  const receiverMessage = document.querySelector("#bluetooth-receiver-message");
  const receivedDialog = document.querySelector("#bluetooth-received-dialog");
  const receivedFilename = document.querySelector("#bluetooth-received-filename");
  const receivedCountdown = document.querySelector("#bluetooth-received-countdown");
  const rejectedDialog = document.querySelector("#bluetooth-rejected-dialog");
  const rejectedCountdown = document.querySelector("#bluetooth-rejected-countdown");
  const retryButton = document.querySelector("#retry-bluetooth-receiver");
  const documentList = document.querySelector("#document-list");
  const retrievalScreen = document.querySelector("#retrieval");
  let pollTimer = null;
  let pollInProgress = false;
  let lastDocumentPaths = null;
  let redirectTimer = null;
  let pendingRedirectPath = null;
  let redirectSecondsRemaining = 0;
  let rejectionTimer = null;
  let rejectionRestartInProgress = false;
  let rejectionSecondsRemaining = 0;
  let receivedBatchPaths = new Set();

  const noBluetoothMessage = "No bluetooth detected";
  const assistanceMessage = "Bluetooth not turned on, ask for assistance.";

  receivedDialog.addEventListener("cancel", (event) => event.preventDefault());
  rejectedDialog.addEventListener("cancel", (event) => event.preventDefault());

  function setReceiverMessage(message, state) {
    receiverIndicator.dataset.state = state;
    receiverMessage.textContent = message;
  }

  function secondsLabel(seconds) {
    return `${seconds} ${seconds === 1 ? "second" : "seconds"}`;
  }

  function updateReceiverStatus(status) {
    if (redirectTimer !== null || (rejectionRestartInProgress && rejectedDialog.open)) {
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
    } else if (status === "Transfer rejected: Only supported document types can be received.") {
      setReceiverMessage("Unsupported file type. Send a PDF, DOC, or DOCX file.", "error");
      announceRejectedTransfer();
    } else if (status.startsWith("Transfer rejected:")) {
      setReceiverMessage("The file could not be received. Please check the file and try again.", "error");
    } else if (status.startsWith("Bluetooth transfer failed:") ||
               status.startsWith("Bluetooth transfer interrupted:")) {
      setReceiverMessage("The file transfer was interrupted. Please try sending it again.", "error");
    } else {
      setReceiverMessage(status, "error");
    }
  }

  function announceRejectedTransfer() {
    if (rejectionRestartInProgress) {
      return;
    }

    rejectionRestartInProgress = true;
    rejectionSecondsRemaining = 3;
    rejectedCountdown.textContent =
      `Returning to Bluetooth in ${secondsLabel(rejectionSecondsRemaining)}...`;
    rejectedDialog.showModal();

    rejectionTimer = window.setInterval(() => {
      rejectionSecondsRemaining -= 1;
      if (rejectionSecondsRemaining > 0) {
        rejectedCountdown.textContent =
          `Returning to Bluetooth in ${secondsLabel(rejectionSecondsRemaining)}...`;
        return;
      }

      window.clearInterval(rejectionTimer);
      rejectionTimer = null;
      rejectedDialog.close();
      void restartBluetoothReceiver();
    }, 1000);
  }

  function announceReceivedFile(path) {
    if (redirectTimer !== null) {
      return;
    }
    pendingRedirectPath = path;
    redirectSecondsRemaining = 3;
    receivedFilename.textContent = path.split(/[\\/]/).pop() || path;
    receivedCountdown.textContent =
      `Opening preview in ${secondsLabel(redirectSecondsRemaining)}...`;
    if (!receivedDialog.open) {
      receivedDialog.showModal();
    }
    setReceiverMessage("File received", "received");

    redirectTimer = window.setInterval(() => {
      redirectSecondsRemaining -= 1;
      if (redirectSecondsRemaining > 0) {
        receivedCountdown.textContent =
          `Opening preview in ${secondsLabel(redirectSecondsRemaining)}...`;
        return;
      }

      window.clearInterval(redirectTimer);
      redirectTimer = null;
      const receivedPath = pendingRedirectPath;
      pendingRedirectPath = null;
      if (receivedDialog.open) {
        receivedDialog.close();
      }
      if (receivedPath) {
        void window.pricingSummary.open(
          receivedPath,
          receivedPath.split(/[\\/]/).pop(),
          "bluetooth",
        );
      }
    }, 1000);
  }

  function showReceivedFilesWithoutPreview() {
    if (redirectTimer !== null) {
      window.clearInterval(redirectTimer);
      redirectTimer = null;
      pendingRedirectPath = null;
    }
    if (receivedDialog.open) {
      receivedDialog.close();
    }
    setReceiverMessage("Files received. Select a file to preview.", "received");
  }

  async function updateBluetoothScreen() {
    if (pollInProgress) {
      return;
    }
    pollInProgress = true;

    try {
      const receiverStatus = await kioskUI.callBridge("bluetoothStatus");
      updateReceiverStatus(receiverStatus);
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
            newlyReceived.forEach((path) => receivedBatchPaths.add(path));
            if (receivedBatchPaths.size > 1) {
              showReceivedFilesWithoutPreview();
            } else {
              announceReceivedFile(newlyReceived[0]);
            }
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

  async function restartBluetoothReceiver() {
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
      rejectionRestartInProgress = false;
    }
  }

  retryButton.addEventListener("click", restartBluetoothReceiver);

  window.bluetoothUI = {
    show() {
      bluetoothPanel.classList.remove("hidden");
      lastDocumentPaths = null;
      receivedBatchPaths = new Set();
      void kioskUI.callBridge("startBluetoothReceiver")
        .then(updateReceiverStatus)
        .catch((error) => {
          updateReceiverStatus(error.message);
          retryButton.classList.remove("hidden");
        });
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
        window.clearInterval(redirectTimer);
        redirectTimer = null;
        pendingRedirectPath = null;
        if (receivedDialog.open) {
          receivedDialog.close();
        }
      }
      if (rejectionTimer !== null) {
        window.clearInterval(rejectionTimer);
        rejectionTimer = null;
        rejectionRestartInProgress = false;
        if (rejectedDialog.open) {
          rejectedDialog.close();
        }
      }
      void kioskUI.callBridge("stopBluetoothReceiver")
        .then((status) => {
          if (status !== "Bluetooth receiver is off.") {
            console.error(`Bluetooth receiver did not stop: ${status}`);
          }
        })
        .catch((error) => {
          console.error("Could not stop the Bluetooth receiver.", error);
        });
    },
  };
})();

(() => {
  const dialog = document.querySelector("#session-cleanup-dialog");
  const title = document.querySelector("#session-cleanup-title");
  const instructions = document.querySelector("#session-cleanup-instructions");
  const status = document.querySelector("#session-cleanup-status");
  let pollTimer = null;
  let pollInProgress = false;
  let pendingPromise = null;
  let resolvePending = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function updateStatus(result) {
    const messages = [];
    if (result.usb_removal_required) {
      title.textContent = "Remove your USB drive";
      instructions.textContent =
        "Please unplug all USB drives from the kiosk. This screen will remain until the drives are removed.";
    } else if (result.bluetooth_cleanup_error) {
      title.textContent = "Cleaning up this session";
      instructions.textContent =
        "The kiosk is retrying Bluetooth file cleanup. Please wait or ask a kiosk attendant for help.";
    }
    if (result.bluetooth_cleanup_error) {
      messages.push(
        `Bluetooth files could not be removed: ${result.bluetooth_cleanup_error}`,
      );
    }
    if (result.usb_removal_error) {
      messages.push(
        `Unable to check connected USB drives: ${result.usb_removal_error}`,
      );
    } else if (result.usb_removal_required) {
      messages.push("Remove all USB drives to continue.");
    }
    status.textContent = messages.join(" ");
  }

  function finish() {
    if (pollTimer !== null) {
      window.clearTimeout(pollTimer);
      pollTimer = null;
    }
    dialog.close();
    window.kioskInactivity.resume();
    const resolve = resolvePending;
    pendingPromise = null;
    resolvePending = null;
    if (resolve) {
      resolve(true);
    }
  }

  async function poll() {
    if (!pendingPromise || pollInProgress) {
      return;
    }
    pollInProgress = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("checkPostSessionCleanup"),
      );
      updateStatus(result);
      if (result.ready) {
        finish();
      }
    } catch (error) {
      status.textContent =
        `Unable to verify that the kiosk is ready: ${String(error)}. ` +
        "Please remove all USB drives or ask a kiosk attendant.";
    } finally {
      pollInProgress = false;
      if (pendingPromise && pollTimer === null) {
        pollTimer = window.setTimeout(() => {
          pollTimer = null;
          void poll();
        }, 1000);
      }
    }
  }

  function showIfNeeded(result) {
    const needsCleanup =
      result.usb_removal_required ||
      result.usb_removal_error ||
      result.bluetooth_cleanup_error;
    if (!needsCleanup) {
      return Promise.resolve(false);
    }
    if (pendingPromise) {
      return pendingPromise;
    }

    pendingPromise = new Promise((resolve) => {
      resolvePending = resolve;
    });
    window.kioskInactivity.suspend();
    updateStatus(result);
    dialog.showModal();
    void poll();
    return pendingPromise;
  }

  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
  });

  window.sessionCleanup = { showIfNeeded };
})();

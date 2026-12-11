(() => {
  const standbyTimeoutMilliseconds = 3 * 60 * 1000;
  const idleTimeoutMilliseconds = 5 * 60 * 1000;
  const warningSeconds = 5;
  const standbyScreen = document.querySelector("#standby-screen");
  const dialog = document.querySelector("#inactivity-dialog");
  const message = document.querySelector("#inactivity-message");
  const countdown = document.querySelector("#inactivity-countdown");
  const continueButton = document.querySelector("#inactivity-continue-button");
  let idleTimer = null;
  let standbyTimer = null;
  let countdownTimer = null;
  let paymentActivityTimer = null;
  let expirationInProgress = false;
  let suspended = false;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function activeScreenId() {
    const activeScreen = document.querySelector("#app > section:not(.hidden)");
    return activeScreen ? activeScreen.id : null;
  }

  function clearIdleTimer() {
    if (idleTimer !== null) {
      window.clearTimeout(idleTimer);
      idleTimer = null;
    }
    if (paymentActivityTimer !== null) {
      window.clearTimeout(paymentActivityTimer);
      paymentActivityTimer = null;
    }
  }

  function clearStandbyTimer() {
    if (standbyTimer !== null) {
      window.clearTimeout(standbyTimer);
      standbyTimer = null;
    }
  }

  function standbyIsVisible() {
    return !standbyScreen.classList.contains("hidden");
  }

  function hideStandby() {
    standbyScreen.classList.add("hidden");
    standbyScreen.setAttribute("aria-hidden", "true");
  }

  function showStandby() {
    standbyTimer = null;
    standbyScreen.classList.remove("hidden");
    standbyScreen.setAttribute("aria-hidden", "false");
  }

  function resetCountdown() {
    if (countdownTimer !== null) {
      window.clearInterval(countdownTimer);
      countdownTimer = null;
    }
  }

  function schedulePaymentIdleReset() {
    if (activeScreenId() !== "payment-screen") {
      return;
    }
    if (paymentActivityTimer !== null) {
      window.clearTimeout(paymentActivityTimer);
    }
    paymentActivityTimer = window.setTimeout(() => {
      paymentActivityTimer = null;
      window.kioskUI.callBridge("resetPaymentIdleTimeout").catch((error) => {
        console.error(`Unable to reset the payment inactivity timer: ${String(error)}`);
      });
    }, 250);
  }

  function screenChanged(screenId) {
    clearIdleTimer();
    clearStandbyTimer();
    resetCountdown();
    expirationInProgress = false;
    if (suspended) {
      return;
    }
    if (!standbyIsVisible()) {
      standbyTimer = window.setTimeout(showStandby, standbyTimeoutMilliseconds);
    }
    if (dialog.open) {
      dialog.close();
    }
    if (screenId === "selection" || screenId === "thank-you-screen") {
      return;
    }
    schedulePaymentIdleReset();
    idleTimer = window.setTimeout(showWarning, idleTimeoutMilliseconds);
  }

  function recordActivity(event) {
    if (suspended || dialog.open || expirationInProgress) {
      return;
    }
    if (standbyIsVisible()) {
      hideStandby();
      if (event.type === "keydown") {
        event.preventDefault();
      }
    }
    screenChanged(activeScreenId());
  }

  function suspend() {
    suspended = true;
    clearIdleTimer();
    clearStandbyTimer();
    resetCountdown();
    expirationInProgress = false;
    if (dialog.open) {
      dialog.close();
    }
  }

  function resume() {
    if (!suspended) {
      return;
    }
    suspended = false;
    screenChanged(activeScreenId());
  }

  function showWarning() {
    const screenId = activeScreenId();
    if (!screenId || screenId === "selection" || screenId === "thank-you-screen") {
      screenChanged(screenId);
      return;
    }
    message.textContent =
      "Your session will return to the home screen in 5 seconds unless you continue.";
    countdown.innerHTML = `Returning in <strong>${warningSeconds}</strong> seconds.`;
    continueButton.disabled = false;
    dialog.showModal();

    let remainingSeconds = warningSeconds;
    countdownTimer = window.setInterval(() => {
      remainingSeconds -= 1;
      if (remainingSeconds <= 0) {
        resetCountdown();
        void expireSession();
        return;
      }
      countdown.innerHTML = `Returning in <strong>${remainingSeconds}</strong> seconds.`;
    }, 1000);
  }

  function showExpirationError(errorMessage) {
    expirationInProgress = false;
    resetCountdown();
    message.textContent = errorMessage;
    countdown.textContent = "";
    continueButton.textContent = "Continue Using Kiosk";
    continueButton.disabled = false;
  }

  async function expireSession() {
    expirationInProgress = true;
    continueButton.disabled = true;
    const screenId = activeScreenId();

    if (screenId === "printing-screen") {
      try {
        const completed = await window.printingUI.printAfterInactivity();
        if (completed) {
          return;
        }
        const status = document.querySelector("#printing-status").textContent;
        showExpirationError(
          status
            ? `The paid print job could not be completed automatically. ${status}`
            : "The paid print job could not be completed automatically. Please ask a kiosk attendant.",
        );
      } catch (error) {
        showExpirationError(
          `The paid print job could not be completed automatically: ${String(error)}`,
        );
      }
      return;
    }

    try {
      const result = parseResult(await window.kioskUI.callBridge("expireInactiveSession"));
      if (result.error) {
        showExpirationError(result.error);
        return;
      }
      if (!result.expired) {
        showExpirationError("The session could not be safely reset. Please ask a kiosk attendant.");
        return;
      }

      window.paymentUI.hide();
      window.printingUI.hide();
      window.bluetoothUI.hide();
      window.usbBrowser.reset();
      window.scanUI.reset();
      dialog.close();
      window.kioskUI.show("selection");

      const selectionStatus = document.querySelector("#selection-status");
      const returnedAmount = Number(result.returned_amount) || 0;
      selectionStatus.textContent = result.message || (returnedAmount > 0
        ? `Session expired. ₱${returnedAmount.toFixed(2)} was returned.`
        : "Session expired due to inactivity.");
      selectionStatus.classList.remove("hidden", "error");
      void window.sessionCleanup.showIfNeeded(result);
    } catch (error) {
      showExpirationError(
        `The session could not be safely reset: ${String(error)}. Please ask a kiosk attendant.`,
      );
    }
  }

  continueButton.addEventListener("click", () => {
    dialog.close();
    continueButton.textContent = "Continue Using Kiosk";
    hideStandby();
    screenChanged(activeScreenId());
  });
  dialog.addEventListener("cancel", (event) => {
    event.preventDefault();
  });

  ["pointerdown", "pointermove", "keydown", "input", "change", "touchstart", "wheel"]
    .forEach((eventName) => {
      document.addEventListener(eventName, recordActivity, {
        passive: eventName !== "keydown",
      });
    });

  window.kioskInactivity = { screenChanged, suspend, resume };
  screenChanged(activeScreenId());
})();

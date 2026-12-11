(() => {
  const screen = document.querySelector("#payment-screen");
  if (!screen) {
    return;
  }

  const requiredAmount = document.querySelector("#payment-required-amount");
  const originalPrintingCost = document.querySelector("#payment-original-printing-cost");
  const roundingAdjustment = document.querySelector("#payment-rounding-adjustment");
  const finalPayableAmount = document.querySelector("#payment-final-payable");
  const insertedAmount = document.querySelector("#payment-inserted-amount");
  const remainingAmount = document.querySelector("#payment-remaining-amount");
  const remainingCard = document.querySelector("#payment-remaining-card");
  const remainingLabel = document.querySelector("#payment-remaining-label");
  const status = document.querySelector("#payment-status");
  const overpaymentWarning = document.querySelector("#payment-overpayment-warning");
  const simulationPanel = document.querySelector("#payment-simulation-panel");
  const simulationToggle = document.querySelector("#payment-simulation-toggle");
  const cashControls = document.querySelector("#payment-cash-controls");
  const confirmButton = document.querySelector("#payment-confirm-button");
  const ejectDialog = document.querySelector("#payment-eject-dialog");
  const ejectMessage = document.querySelector("#payment-eject-message");
  let visible = false;
  let readyToConfirm = false;
  let simulationEnabled = false;
  let busy = false;
  let awaitingDecision = false;
  let pollInProgress = false;
  let pollTimer = null;
  let connectedBridge = null;

  function parseResult(result) {
    return typeof result === "string" ? JSON.parse(result) : result;
  }

  function formatPrice(value) {
    const amount = Number(value);
    return Number.isFinite(amount) ? `₱${amount.toFixed(2)}` : "₱0.00";
  }

  function formatAdjustment(value) {
    const amount = Number(value);
    if (!Number.isFinite(amount)) {
      return "₱0.00";
    }
    const sign = amount > 0 ? "+" : amount < 0 ? "-" : "";
    return `${sign}₱${Math.abs(amount).toFixed(2)}`;
  }

  function setStatus(message, type = "info") {
    status.textContent = message;
    status.className = `payment-status ${type}`;
  }

  function updateState(result) {
    requiredAmount.textContent = formatPrice(result.required_amount);
    originalPrintingCost.textContent = formatPrice(result.original_printing_cost);
    roundingAdjustment.textContent = formatAdjustment(result.rounding_adjustment);
    finalPayableAmount.textContent = formatPrice(result.final_payable_amount);
    insertedAmount.textContent = formatPrice(result.amount_inserted);
    remainingAmount.textContent = formatPrice(result.remaining_amount);
    readyToConfirm = Boolean(result.ready_to_confirm);
    simulationEnabled = Boolean(result.simulation_enabled);
    simulationToggle.checked = simulationEnabled;
    simulationPanel.classList.toggle("hidden", !result.simulation_available);
    cashControls.classList.toggle("hidden", !simulationEnabled);
    remainingCard.classList.toggle("ready", readyToConfirm);
    remainingLabel.textContent = readyToConfirm ? "Status" : "Remaining";
    remainingAmount.textContent = readyToConfirm ? "Ready" : formatPrice(result.remaining_amount);
    confirmButton.disabled = !readyToConfirm || busy;
    overpaymentWarning.classList.toggle("hidden", !result.overpaid);

    if (result.overpaid) {
      setStatus("Required amount reached. Extra funds will not be refunded after confirmation.", "ready");
    } else if (readyToConfirm) {
      setStatus("Required amount received. You can confirm payment.", "ready");
    } else {
      setStatus(
        `Please insert ${formatPrice(result.remaining_amount)} more.`,
        result.status === "failed" ? "error" : "info",
      );
    }

    document.querySelectorAll("[data-denomination]").forEach((button) => {
      button.disabled = !simulationEnabled || busy;
    });
  }

  function setSelectionMessage(message, isError = false) {
    const selectionStatus = document.querySelector("#selection-status");
    selectionStatus.textContent = message;
    selectionStatus.classList.toggle("hidden", !message);
    selectionStatus.classList.toggle("error", isError);
  }

  function stopPolling() {
    if (pollTimer !== null) {
      window.clearInterval(pollTimer);
      pollTimer = null;
    }
  }

  function startPolling() {
    stopPolling();
    pollTimer = window.setInterval(pollPaymentState, 500);
  }

  function showEjectDecision(event) {
    awaitingDecision = true;
    stopPolling();
    insertedAmount.textContent = "₱0.00";
    remainingAmount.textContent = formatPrice(
      Math.max(0, Number(requiredAmount.textContent.replace(/[^\d.]/g, ""))),
    );
    remainingLabel.textContent = "Remaining";
    remainingCard.classList.remove("ready");
    readyToConfirm = false;
    confirmButton.disabled = true;
    ejectMessage.textContent =
      event.message || `Returning ${formatPrice(event.returned_amount)}.`;
    if (!ejectDialog.open) {
      ejectDialog.showModal();
    }
  }

  function leavePayment(message, isError = false, cleanupStatus = null) {
    hide();
    if (ejectDialog.open) {
      ejectDialog.close();
    }
    window.kioskUI.show("selection");
    setSelectionMessage(message, isError);
    if (cleanupStatus) {
      void window.sessionCleanup.showIfNeeded(cleanupStatus);
    }
  }

  function handlePaymentResponse(result) {
    if (result.error) {
      setStatus(result.error, "error");
      return;
    }
    const event = result.event || (result.events || []).find((item) => item.type === "ejected");
    if (event && event.type === "ejected") {
      if (Number(event.returned_amount) > 0) {
        updateState(result);
        showEjectDecision(event);
      } else {
        leavePayment(
          event.message || "Payment cancelled. No cash was inserted.",
          false,
          result,
        );
      }
      return;
    }
    if (result.cancelled) {
      const eventMessage = event && event.message ? event.message : "Transaction cancelled.";
      leavePayment(eventMessage, false, result);
      return;
    }
    if (result.active) {
      updateState(result);
    }
  }

  async function pollPaymentState() {
    if (!visible || busy || awaitingDecision || pollInProgress) {
      return;
    }
    pollInProgress = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("paymentState"));
      handlePaymentResponse(result);
    } catch (error) {
      setStatus(`Unable to read payment status: ${String(error)}`, "error");
    } finally {
      pollInProgress = false;
    }
  }

  async function connectTimeoutSignal() {
    try {
      const bridge = await window.qtReady;
      if (connectedBridge !== bridge) {
        connectedBridge = bridge;
        bridge.paymentTimedOut.connect((resultText) => {
          let result;
          try {
            result = JSON.parse(resultText);
          } catch (error) {
            leavePayment(`Payment timed out. ${String(error)}`, true);
            return;
          }
          leavePayment(
            result.error || result.message || "Payment timed out and the transaction was cancelled.",
            Boolean(result.error),
            result.usb_removal_required !== undefined ||
              result.bluetooth_cleanup_error ||
              result.usb_removal_error
              ? result
              : null,
          );
        });
      }
    } catch (error) {
      setStatus(`Unable to monitor the payment timeout: ${String(error)}`, "error");
    }
  }

  async function setSimulation(enabled) {
    simulationToggle.disabled = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("setMockCashEnabled", enabled),
      );
      if (result.error) {
        simulationToggle.checked = simulationEnabled;
        setStatus(result.error, "error");
        return;
      }
      updateState(result);
    } catch (error) {
      simulationToggle.checked = simulationEnabled;
      setStatus(`Unable to change cash simulation: ${String(error)}`, "error");
    } finally {
      simulationToggle.disabled = false;
    }
  }

  async function insertCash(denomination) {
    if (!simulationEnabled || busy) {
      return;
    }
    busy = true;
    confirmButton.disabled = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("insertMockCash", denomination),
      );
      handlePaymentResponse(result);
    } catch (error) {
      setStatus(`Unable to simulate cash insertion: ${String(error)}`, "error");
    } finally {
      busy = false;
      if (visible && !awaitingDecision) {
        confirmButton.disabled = !readyToConfirm;
      }
    }
  }

  async function handleEjectKey(event) {
    if (event.key !== "Enter") {
      return;
    }
    const inactivityDialog = document.querySelector("#inactivity-dialog");
    if (inactivityDialog && inactivityDialog.open) {
      return;
    }
    event.preventDefault();
    event.stopPropagation();
    event.stopImmediatePropagation();
    const focused = document.activeElement;
    if (focused && typeof focused.blur === "function") {
      focused.blur();
    }
    if (!visible || awaitingDecision || busy) {
      return;
    }

    busy = true;
    stopPolling();
    try {
      const result = parseResult(await window.kioskUI.callBridge("triggerPaymentEject"));
      handlePaymentResponse(result);
      if (visible && !awaitingDecision) {
        startPolling();
      }
    } catch (error) {
      setStatus(`Unable to trigger payment eject: ${String(error)}`, "error");
      startPolling();
    } finally {
      busy = false;
    }
  }

  async function retryPayment() {
    if (busy) {
      return;
    }
    busy = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("retryPayment"));
      if (result.error) {
        ejectMessage.textContent = result.error;
        return;
      }
      ejectDialog.close();
      awaitingDecision = false;
      updateState(result);
      startPolling();
    } catch (error) {
      ejectMessage.textContent = `Unable to retry payment: ${String(error)}`;
    } finally {
      busy = false;
    }
  }

  async function cancelTransaction() {
    if (busy) {
      return;
    }
    busy = true;
    try {
      const result = parseResult(
        await window.kioskUI.callBridge("cancelPaymentTransaction"),
      );
      if (result.error) {
        ejectMessage.textContent = result.error;
        return;
      }
      const event = result.event;
      leavePayment(
        event && event.message ? event.message : "Transaction cancelled.",
        false,
        result,
      );
    } catch (error) {
      ejectMessage.textContent = `Unable to cancel transaction: ${String(error)}`;
    } finally {
      busy = false;
    }
  }

  async function confirmPayment() {
    if (!readyToConfirm || busy) {
      return;
    }
    busy = true;
    stopPolling();
    confirmButton.disabled = true;
    try {
      const result = parseResult(await window.kioskUI.callBridge("confirmPayment"));
      if (result.error) {
        setStatus(result.error, "error");
        startPolling();
        return;
      }
      hide();
      window.printingUI.show(result);
    } catch (error) {
      setStatus(`Unable to confirm payment: ${String(error)}`, "error");
      startPolling();
    } finally {
      busy = false;
    }
  }

  function show(initialState) {
    visible = true;
    awaitingDecision = false;
    busy = false;
    if (ejectDialog.open) {
      ejectDialog.close();
    }
    window.kioskUI.show("payment-screen");
    updateState(initialState);
    document.addEventListener("keydown", handleEjectKey, true);
    void connectTimeoutSignal();
    startPolling();
    setSelectionMessage("");
  }

  function hide() {
    visible = false;
    awaitingDecision = false;
    stopPolling();
    document.removeEventListener("keydown", handleEjectKey, true);
    if (ejectDialog.open) {
      ejectDialog.close();
    }
  }

  simulationToggle.addEventListener("change", () => {
    void setSimulation(simulationToggle.checked);
  });
  document.querySelectorAll("[data-denomination]").forEach((button) => {
    button.addEventListener("click", () => {
      void insertCash(button.dataset.denomination);
    });
  });
  document.querySelector("#payment-retry-button").addEventListener("click", () => {
    void retryPayment();
  });
  document.querySelector("#payment-cancel-button").addEventListener("click", () => {
    void cancelTransaction();
  });
  confirmButton.addEventListener("click", () => {
    void confirmPayment();
  });

  window.paymentUI = { show, hide };
})();

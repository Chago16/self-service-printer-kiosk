window.kioskUI = {
  show(screenId) {
    let activeSection = null;
    document.querySelectorAll("#app > section").forEach((section) => {
      const active = section.id === screenId;
      section.classList.toggle("hidden", !active);
      if (active) {
        activeSection = section;
      }
    });
    if (activeSection) {
      activeSection.classList.remove("screen-enter");
      void activeSection.offsetWidth;
      activeSection.classList.add("screen-enter");
      activeSection.addEventListener(
        "animationend",
        () => activeSection.classList.remove("screen-enter"),
        { once: true },
      );
    }
    if (window.kioskInactivity) {
      window.kioskInactivity.screenChanged(screenId);
    }
  },

  callBridge(method, ...args) {
    return window.qtReady.then((bridge) => new Promise((resolve, reject) => {
      if (typeof bridge[method] !== "function") {
        reject(new Error(`Backend method is unavailable: ${method}`));
        return;
      }
      bridge[method](...args, resolve);
    }));
  },

  showMessage(text) {
    const message = document.querySelector("#status-message");
    message.textContent = text;
    message.classList.remove("hidden");
  },

  clearMessage() {
    const message = document.querySelector("#status-message");
    message.textContent = "";
    message.classList.add("hidden");
  },

  renderDocuments(paths) {
    if (!paths.length) {
      documentList.replaceChildren();
      bluetoothPagination.classList.add("hidden");
      this.showMessage("No supported documents found.");
      return;
    }

    this.clearMessage();
    bluetoothDocuments = paths;
    bluetoothPage = 0;
    renderBluetoothPage();
  },
};

const documentList = document.querySelector("#document-list");
const bluetoothPagination = document.querySelector("#bluetooth-pagination");
const bluetoothPageIndicator = document.querySelector("#bluetooth-page-indicator");
const bluetoothPreviousButton = document.querySelector("#bluetooth-page-previous");
const bluetoothNextButton = document.querySelector("#bluetooth-page-next");
const bluetoothPageSize = 6;
let bluetoothDocuments = [];
let bluetoothPage = 0;

function renderBluetoothPage() {
  documentList.replaceChildren();
  const pageCount = Math.max(1, Math.ceil(bluetoothDocuments.length / bluetoothPageSize));
  bluetoothPage = Math.min(bluetoothPage, pageCount - 1);
  const firstIndex = bluetoothPage * bluetoothPageSize;
  bluetoothDocuments.slice(firstIndex, firstIndex + bluetoothPageSize).forEach((path) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "document-button";
      const name = path.split(/[\\/]/).pop();
      button.textContent = name;
      button.addEventListener("click", async () => {
        await window.pricingSummary.open(path, name, "bluetooth");
      });
      documentList.appendChild(button);
  });

  bluetoothPagination.classList.toggle("hidden", bluetoothDocuments.length <= bluetoothPageSize);
  bluetoothPageIndicator.textContent = `Page ${bluetoothPage + 1} of ${pageCount}`;
  bluetoothPreviousButton.disabled = bluetoothPage === 0;
  bluetoothNextButton.disabled = bluetoothPage >= pageCount - 1;
}

bluetoothPreviousButton.addEventListener("click", () => {
  if (bluetoothPage > 0) {
    bluetoothPage -= 1;
    renderBluetoothPage();
  }
});

bluetoothNextButton.addEventListener("click", () => {
  const lastPage = Math.ceil(bluetoothDocuments.length / bluetoothPageSize) - 1;
  if (bluetoothPage < lastPage) {
    bluetoothPage += 1;
    renderBluetoothPage();
  }
});

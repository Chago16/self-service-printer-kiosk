window.kioskUI = {
  show(screenId) {
    document.querySelectorAll("#app > section").forEach((section) => {
      section.classList.toggle("hidden", section.id !== screenId);
    });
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
    const documentList = document.querySelector("#document-list");
    documentList.replaceChildren();

    if (!paths.length) {
      this.showMessage("No supported documents found.");
      return;
    }

    this.clearMessage();
    paths.forEach((path) => {
      const button = document.createElement("button");
      button.className = "document-button";
      button.textContent = path.split(/[\\/]/).pop();
      button.addEventListener("click", async () => {
        try {
          const result = await this.callBridge("analyzeDocument", path);
          if (result.startsWith("ERROR:")) {
            this.showMessage(result.slice(6));
          } else {
            this.showMessage(`Estimated total: ₱${result}`);
          }
        } catch (error) {
          this.showMessage(error.message);
        }
      });
      documentList.appendChild(button);
    });
  },
};

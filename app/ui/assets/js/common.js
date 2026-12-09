window.kioskUI = {
  show(screenId) {
    document.querySelectorAll("#app > section").forEach((section) => {
      section.classList.toggle("hidden", section.id !== screenId);
    });
  },

  showMessage(text) {
    window.alert(text);
  },
};

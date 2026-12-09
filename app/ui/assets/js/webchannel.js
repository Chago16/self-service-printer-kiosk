window.qtReady = new Promise((resolve, reject) => {
  if (typeof QWebChannel === "undefined") {
    reject(new Error("Qt WebChannel is unavailable."));
    return;
  }

  new QWebChannel(qt.webChannelTransport, (channel) => {
    window.kioskBridge = channel.objects.kiosk;
    resolve(window.kioskBridge);
  });
});

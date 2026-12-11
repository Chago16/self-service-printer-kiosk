# Transaction Lifecycle

SELECTION -> RETRIEVAL -> PRICE_PROCESSING -> PAYMENT -> PRINTING -> COMPLETION

The transaction manager owns the active session. Temporary document data must be isolated and cleaned after success, cancellation, timeout, or startup recovery.

The selected pages' original printing cost is rounded once to the nearest ₱0.50 using decimal half-up rounding. Each completed print is recorded in `transactions.jsonl` under the session data directory with its original cost, rounding adjustment, final payable amount, and amount received. The kiosk also appends a Microsoft Excel-compatible `transactions.csv` file in the persistent transactions directory (the `KIOSK_TRANSACTIONS_DIRECTORY` setting, defaulting to `transactions` in development or the kiosk's Local App Data directory when packaged). It includes the transaction ID, local date/time, document, page count, print mode, and payable, paid, and change amounts in PHP. Change records the amount actually returned; the current payment flow does not refund overpayment after confirmation. CSV logging occurs when a successfully completed print is finalized; cancelled, failed, and incomplete prints are not included.

On print completion, transaction cancellation, inactivity expiry, or application shutdown, the kiosk closes document previews and removes completed Bluetooth-received files. After an active session ends, it blocks the interface and pauses inactivity timers while any removable USB drives remain connected; the user is instructed to unplug them, and the kiosk continues only after they disappear from drive detection.

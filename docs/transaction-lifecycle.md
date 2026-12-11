# Transaction Lifecycle

SELECTION -> RETRIEVAL -> PRICE_PROCESSING -> PAYMENT -> PRINTING -> COMPLETION

The transaction manager owns the active session. Temporary document data must be isolated and cleaned after success, cancellation, timeout, or startup recovery.

The selected pages' original printing cost is rounded once to the nearest ₱0.50 using decimal half-up rounding. Each completed print is recorded in `transactions.jsonl` under the session data directory with its original cost, rounding adjustment, final payable amount, and amount received.

On print completion, transaction cancellation, inactivity expiry, or application shutdown, the kiosk closes document previews and removes completed Bluetooth-received files. After an active session ends, it blocks the interface and pauses inactivity timers while any removable USB drives remain connected; the user is instructed to unplug them, and the kiosk continues only after they disappear from drive detection.

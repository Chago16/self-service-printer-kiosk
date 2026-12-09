# Transaction Lifecycle

SELECTION -> RETRIEVAL -> PRICE_PROCESSING -> PAYMENT -> PRINTING -> COMPLETION

The transaction manager owns the active session. Temporary document data must be isolated and cleaned after success, cancellation, timeout, or startup recovery.

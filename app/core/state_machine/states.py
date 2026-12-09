from enum import Enum


class KioskState(str, Enum):
    SELECTION = "selection"
    RETRIEVAL = "retrieval"
    PRICE_PROCESSING = "price_processing"
    PAYMENT = "payment"
    PRINTING = "printing"
    COMPLETION = "completion"


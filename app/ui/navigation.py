from enum import Enum


class Screen(str, Enum):
    SELECTION = "selection"
    RETRIEVAL = "retrieval"
    PRICING = "pricing"
    PAYMENT = "payment"
    PRINTING = "printing"
    COMPLETION = "completion"

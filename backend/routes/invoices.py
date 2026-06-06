from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class InvoicePreview:
    customer_id: str
    subtotal: Decimal
    tax: Decimal
    total: Decimal


def preview_invoice(customer_id: str, subtotal: Decimal) -> InvoicePreview:
    if not customer_id:
        raise ValueError("customer_id is required")
    if subtotal < 0:
        raise ValueError("subtotal cannot be negative")

    tax = subtotal * Decimal("0.08")
    return InvoicePreview(
        customer_id=customer_id,
        subtotal=subtotal,
        tax=tax,
        total=subtotal + tax,
    )


# ZenithMart Phase 2 - Knowledge Base Facts

FACTS = [
    # Standard shipping
    ("shipping_days", "standard", "3-5 business days"),
    ("shipping_fee", "standard", 49),
    ("free_shipping_threshold", 499),

    # Express shipping
    ("shipping_days", "zenithfast", "1-2 business days"),
    ("shipping_fee", "zenithfast", 99),

    # Payment policy
    ("payment_type", "demo", "simulated"),
    ("collects_card_details", False),
    ("collects_cvv", False),
    ("collects_passwords", False),
    ("collects_otp", False),

    # Order status
    ("order_status", "Pending"),
    ("order_status", "Shipped"),
    ("order_status", "Delivered"),
    ("order_status_sequence", "Pending", "Shipped"),
    ("order_status_sequence", "Shipped", "Delivered"),

    # Cancellation and refunds
    ("cancellation_allowed_status", "Pending"),
    ("refund_days", 5, 7),

    # Returns
    ("return_available_after", "Delivered"),
    ("non_returnable_category", "mobile accessories"),
    ("non_returnable_category", "skincare"),
    ("non_returnable_category", "personal care"),

    # Product categories
    ("product_category", "Apparel"),
    ("product_category", "Footwear"),
    ("product_category", "Electronics"),
    ("product_category", "Grooming"),
    ("product_category", "Accessories"),

    # Customer support
    ("support_email", "support@zenithmart.example"),
]


RULES = [

    # Rule 1: Standard shipping fee
    {
        "name": "standard_shipping_fee",
        "conditions": [
            ("order_amount", "?Amount"),
            ("less_than", "?Amount", 499)
        ],
        "conclusion": ("shipping_fee", "standard", 49)
    },

    # Rule 2: Free standard shipping
    {
        "name": "free_shipping",
        "conditions": [
            ("order_amount", "?Amount"),
            ("greater_equal", "?Amount", 499)
        ],
        "conclusion": ("shipping_fee", "standard", "free")
    },


    # Rule 3: Pending order
    {
        "name": "pending_order_tracking",
        "conditions": [
            ("order_status", "Pending")
        ],
        "conclusion": (
            "order_status_meaning",
            "Pending",
            "Order has not yet been shipped"
        )
    },

    # Rule 4: Shipped order
    {
        "name": "shipped_order_tracking",
        "conditions": [
            ("order_status", "Shipped")
        ],
        "conclusion": (
            "order_status_meaning",
            "Shipped",
            "Order has been dispatched and is on its way"
        )
    },


    # Rule 5: Cancellation allowed
    {
        "name": "cancellation_allowed",
        "conditions": [
            ("cancellation_allowed_status", "?Status"),
            ("order_status", "?Status")
        ],
        "conclusion": (
            "cancellation_decision",
            "?Status",
            "allowed"
        )
    },

    # Rule 6: Cancellation not allowed after shipping
    {
        "name": "cancellation_not_allowed",
        "conditions": [
            ("order_status", "Shipped")
        ],
        "conclusion": (
            "cancellation_decision",
            "Shipped",
            "not_allowed"
        )
    },

    # Rule 7: Return available after delivery
    {
        "name": "return_after_delivery",
        "conditions": [
            ("return_available_after", "Delivered")
        ],
        "conclusion": (
            "return_status",
            "Delivered",
            "available_for_eligible_products"
        )
    },

    # Rule 8: Non-returnable mobile accessories
    {
        "name": "mobile_accessories_non_returnable",
        "conditions": [
            ("non_returnable_category", "mobile accessories")
        ],
        "conclusion": (
            "return_eligibility",
            "mobile accessories",
            "not_eligible"
        )
    },

    # Rule 9: Non-returnable skincare and personal care
    {
        "name": "skincare_personal_care_non_returnable",
        "conditions": [
            ("non_returnable_category", "?Category")
        ],
        "conclusion": (
            "return_eligibility",
            "?Category",
            "not_eligible"
        )
    },

    # Rule 10: Refund processing time
    {
        "name": "refund_processing_time",
        "conditions": [
            ("refund_days", "?Minimum", "?Maximum")
        ],
        "conclusion": (
            "refund_processing_time",
            "?Minimum",
            "?Maximum",
            "business days"
        )
    },

    # Rule 11: Refund after returned product is received
    {
        "name": "refund_after_return_received",
        "conditions": [
            ("return_received", "?Product")
        ],
        "conclusion": (
            "refund_processing",
            "?Product",
            "eligible_to_be_processed"
        )
    },

    # Rule 12: Payment is simulated
    {
        "name": "demo_payment",
        "conditions": [
            ("payment_type", "demo", "simulated")
        ],
        "conclusion": (
            "payment_status",
            "demo",
            "simulated"
        )
    },

    # Rule 13: Sensitive payment information is not collected
    {
        "name": "payment_data_protection",
        "conditions": [
            ("collects_card_details", False),
            ("collects_cvv", False),
            ("collects_passwords", False),
            ("collects_otp", False)
        ],
        "conclusion": (
            "payment_security",
            "sensitive_information",
            "not_collected"
        )
    },

    # Rule 14: Customer support contact
    {
        "name": "customer_support_contact",
        "conditions": [
            ("support_email", "?Email")
        ],
        "conclusion": (
            "customer_support_contact",
            "?Email"
        )
    },

    # Rule 15: Available product categories
    {
        "name": "available_product_categories",
        "conditions": [
            ("product_category", "?Category")
        ],
        "conclusion": (
            "available_category",
            "?Category"
        )
    }


]

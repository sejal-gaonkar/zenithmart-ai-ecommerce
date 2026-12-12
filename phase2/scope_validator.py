
import re


ALLOWED_INTENTS = {
    "order_tracking",
    "order_cancellation",
    "shipping_info",
    "return_policy",
    "refund_info",
    "payment_info",
    "product_categories",
    "customer_support",
    "greeting",
}


OUT_OF_SCOPE_PATTERNS = [
    r"\bwrite\s+(?:a\s+)?(?:java|python|c\+\+|javascript|html|css)\s+(?:program|code|script)\b",
    r"\b(?:write|create|build|debug|fix)\s+(?:a\s+)?(?:program|application|website|script)\b",
    r"\b(?:solve|explain)\s+(?:this\s+)?(?:math|physics|chemistry|coding|programming)\b",
    r"\b(?:tell\s+me\s+)?a\s+joke\b",
    r"\bweather\b",
    r"\bcapital\s+of\b",
    r"\bprime\s+minister\b",
    r"\bpresident\s+of\b",
    r"\bwho\s+won\b",
    r"\bwrite\s+(?:me\s+)?(?:an\s+)?essay\b",
    r"\btranslate\s+(?:this|the following)\b",
    r"\b(?:recipe|football|cricket|movie recommendation)\b",
]


DOMAIN_PATTERNS = [
    # Orders and tracking
    r"\border\b",
    r"\borders\b",
    r"\border id\b",
    r"\btracking\b",
    r"\btracking id\b",
    r"\btrack\b",
    r"\border status\b",

    # Shipping and delivery
    r"\bshipping\b",
    r"\bdelivery\b",
    r"\bshipped\b",
    r"\bdispatched\b",
    r"\bpending\b",
    r"\bdelivered\b",
    r"\bstandard delivery\b",
    r"\bstandard shipping\b",
    r"\bexpress shipping\b",
    r"\bdelivery charges\b",
    r"\bshipping charges\b",

    # Cancellation
    r"\bcancel(?:lation|led|ling)?\b",

    # Returns and refunds
    r"\breturn(?:s|able)?\b",
    r"\brefund(?:s)?\b",
    r"\bexchange\b",

    # Payments and security
    r"\bpayment(?:s)?\b",
    r"\bpay\b",
    r"\bcard details\b",
    r"\bcvv\b",
    r"\botp\b",
    r"\bpasswords?\b",

    # Products and categories
    r"\bproduct(?:s)?\b",
    r"\bcategories\b",
    r"\bcategory\b",
    r"\bprice\b",

    # Customer support
    r"\bcustomer support\b",
    r"\bcustomer care\b",
    r"\bsupport email\b",
    r"\bsupport\b",
    r"\bcontact details\b",
    r"\bemail address\b",

    # Store identity
    r"\bshopping\b",
    r"\bzenithmart\b",
]


def is_out_of_scope_request(message):
    if not isinstance(message, str):
        return True

    message = message.lower().strip()

    for pattern in OUT_OF_SCOPE_PATTERNS:
        if re.search(pattern, message):
            return True

    return False


def is_ecommerce_question(message):
    if not isinstance(message, str):
        return False

    message = message.lower().strip()

    return any(
        re.search(pattern, message)
        for pattern in DOMAIN_PATTERNS
    )


def is_in_scope(message, intent):

    if not isinstance(message, str) or not message.strip():
        return False

    # Explicit out-of-scope requests take priority.
    if is_out_of_scope_request(message):
        return False

    # Accept recognised supported intents.
    if intent in ALLOWED_INTENTS:
        return True

    # Also accept questions containing recognised store topics.
    if is_ecommerce_question(message):
        return True

    return False


def get_out_of_scope_response():
    return (
        "I'm sorry, that request is outside my scope. "
        "I'm Zara, ZenithMart's e-commerce assistant. "
        "I can help with order tracking, cancellations, shipping, "
        "returns, refunds, payments, product categories, "
        "and customer support."
    )

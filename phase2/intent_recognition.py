
import re


# Common domain-specific spelling variations.
# We are not trying to correct every word in a sentence.
WORD_CORRECTIONS = {
    "catagories": "categories",
    "suport": "support",
    "oder": "order",
    "delivry": "delivery",
    "paymant": "payment",
    "shippng": "shipping",
    "refnd": "refund",
    "cancle": "cancel",
}


# Words and expressions associated with each intent.
INTENT_KEYWORDS = {

    "order_cancellation": {
        "action": [
            "cancel", "cancellation", "cancelled",
            "cancelling", "stop", "terminate"
        ],
        "context": [
            "order", "purchase", "my order", "this order"
        ],
        "phrases": [
            "i don't want this order",
            "i do not want this order",
            "change my mind",
            "stop my order",
            "cancel it",
            "cancel this"
        ]
    },

    "order_tracking": {
        "action": [
            "track", "tracking", "status", "where",
            "location", "arrive", "reach", "delivered",
            "dispatched", "shipped"
        ],
        "context": [
            "order", "package", "parcel", "delivery"
        ],
        "phrases": [
            "where is my order",
            "where is it",
            "when will it arrive",
            "has it arrived",
            "track my order",
            "order status"
        ]
    },

    "shipping_info": {
        "action": [
            "shipping", "delivery", "dispatch",
            "charges", "charge", "fee", "cost",
            "price", "fast", "express", "standard",
            "free", "days"
        ],
        "context": [
            "shipping", "delivery", "deliver",
            "shipping charges", "delivery charges"
        ],
        "phrases": [
            "how much is delivery",
            "how much for shipping",
            "delivery time",
            "shipping cost",
            "free delivery",
            "free shipping",
            "express delivery",
            "standard delivery"
        ]
    },

    "return_policy": {
        "action": [
            "return", "returns", "returnable",
            "exchange", "replace", "replacement"
        ],
        "context": [
            "product", "item", "purchase", "order",
            "skincare", "accessories", "personal care"
        ],
        "phrases": [
            "return policy",
            "can i return",
            "how to return",
            "eligible for return",
            "non returnable"
        ]
    },

    "refund_info": {
        "action": [
            "refund", "refunded", "money back",
            "reimbursement", "credited"
        ],
        "context": [
            "money", "payment", "amount", "return",
            "bank", "account"
        ],
        "phrases": [
            "when will i get my money",
            "when will i get my refund",
            "how long for refund",
            "refund status",
            "money back"
        ]
    },

    "payment_info": {
        "action": [
            "payment", "pay", "paid", "paying",
            "transaction", "checkout", "otp",
            "cvv", "password", "card", "security"
        ],
        "context": [
            "payment", "order", "card", "details",
            "method", "methods", "information"
        ],
        "phrases": [
            "how can i pay",
            "how should i pay",
            "payment methods",
            "payment options",
            "how to make payment",
            "do you collect otp",
            "do i need to share my otp",
            "do you collect card details"
        ]
    },

    "product_categories": {
        "action": [
            "sell", "selling", "available",
            "offer", "categories", "category",
            "range", "types", "stock"
        ],
        "context": [
            "product", "products", "items",
            "categories", "category", "goods"
        ],
        "phrases": [
            "what do you sell",
            "what products do you sell",
            "what categories do you sell",
            "product range",
            "available products",
            "available categories",
            "which products are available"
        ]
    },

    "customer_support": {
        "action": [
            "contact", "support", "help",
            "assistance", "email", "care",
            "reach", "team", "representative"
        ],
        "context": [
            "support", "customer", "team",
            "email", "care", "help"
        ],
        "phrases": [
            "contact customer support",
            "contact support",
            "support email",
            "customer care",
            "how can i contact",
            "how do i reach your team",
            "where can i contact support"
        ]
    },

    "greeting": {
        "action": [
            "hi", "hello", "hey",
            "greetings"
        ],
        "context": [],
        "phrases": [
            "good morning",
            "good afternoon",
            "good evening"
        ]
    }
}


def normalize_text(user_input):
    """
    Normalize text and handle common domain-specific spelling variations.
    """

    if not isinstance(user_input, str):
        return ""

    text = user_input.lower().strip()
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    text = re.sub(r"\s+", " ", text)

    words = text.split()

    corrected_words = [
        WORD_CORRECTIONS.get(word, word)
        for word in words
    ]

    return " ".join(corrected_words)


def contains_word(text, keyword):
    """
    Check for a complete word or phrase.
    """

    pattern = r"\b" + re.escape(keyword) + r"\b"
    return re.search(pattern, text) is not None


def recognize_intent(user_input):
    """
    Identify intent using keywords, keyword combinations and phrases.

    Returns:
        Intent name if matched.
        'unknown' if no supported intent is identified.
    """

    text = normalize_text(user_input)

    if not text:
        return "unknown"

    scores = {}

    for intent, groups in INTENT_KEYWORDS.items():

        score = 0

        # Complete phrases provide stronger evidence.
        for phrase in groups["phrases"]:
            if contains_word(text, phrase):
                score += 3

        # Individual action keywords.
        action_matches = sum(
            1 for word in groups["action"]
            if contains_word(text, word)
        )

        # Individual context keywords.
        context_matches = sum(
            1 for word in groups["context"]
            if contains_word(text, word)
        )

        score += action_matches
        score += context_matches

        # Require related keywords for ambiguous intents.
        if intent in (
            "order_cancellation",
            "order_tracking",
            "return_policy",
            "product_categories",
            "customer_support"
        ):
            if action_matches > 0 and context_matches > 0:
                score += 2

        if intent == "greeting":
            # Avoid treating a longer unrelated sentence as a greeting.
            if text in ("hi", "hello", "hey", "greetings",
                        "good morning", "good afternoon",
                        "good evening"):
                score += 2
            else:
                score = 0

        if score > 0:
            scores[intent] = score

    if not scores:
        return "unknown"

    # Select the intent with the strongest keyword match.
    best_intent = max(scores, key=scores.get)

    # Avoid guessing when two intents have equally strong evidence.
    highest_score = scores[best_intent]

    tied_intents = [
        intent for intent, score in scores.items()
        if score == highest_score
    ]

    if len(tied_intents) > 1:
        return "unknown"

    return best_intent


if __name__ == "__main__":

    test_queries = [
        "Where is my order?",
        "Can u cancel my oder?",
        "I don't want this order anymore",
        "Wat catagories do u sell?",
        "Which products are available?",
        "Where can I contact suport?",
        "How do I reach your team?",
        "How much is standrd delivry?",
        "What is the delivery fee?",
        "How do i make paymant?",
        "Do I need to share my OTP?",
        "How long does a refund take?",
        "Can I return skincare products?",
        "Tell me a joke",
        "Write a Java program",
    ]

    for query in test_queries:
        print("Query:", query)
        print("Normalized:", normalize_text(query))
        print("Intent:", recognize_intent(query))
        print("-" * 50)

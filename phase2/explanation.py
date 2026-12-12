
def explain_rule(rule_name, substitutions=None):
    """
    Explain why a particular rule produced a conclusion.
    """

    if substitutions is None:
        substitutions = {}

    explanations = {

        "standard_shipping_fee":
            "Standard shipping costs ₹49 when the order amount is below ₹499.",

        "free_shipping":
            "Free standard shipping is available when the order amount is ₹499 or more.",

        "pending_order_tracking":
            "A Pending order means the order has not yet been shipped.",

        "shipped_order_tracking":
            "A Shipped order means the order has been dispatched and is on its way.",

        "cancellation_allowed":
            "Cancellation is allowed while the order status is Pending.",

        "cancellation_not_allowed":
            "Cancellation is not allowed once the order has been shipped.",

        "return_after_delivery":
            "Returns and exchanges can be requested after delivery for eligible products.",

        "mobile_accessories_non_returnable":
            "Mobile accessories are non-returnable according to ZenithMart's policy.",

        "skincare_personal_care_non_returnable":
            "Skincare and personal care products are non-returnable according to ZenithMart's policy.",

        "refund_processing_time":
            "Refunds are processed within 5–7 business days.",

        "refund_after_return_received":
            "Refund processing begins after the returned product is received.",

        "demo_payment":
            "ZenithMart uses simulated payments for demonstration purposes.",

        "payment_data_protection":
            "ZenithMart does not collect card details, CVVs, passwords, or OTPs.",

        "customer_support_contact":
            "ZenithMart provides customer support through its official support email.",

        "available_product_categories":
            "ZenithMart offers Apparel, Footwear, Electronics, Grooming, and Accessories."
    }

    explanation = explanations.get(rule_name)

    if explanation is None:
        return "I don't have an explanation available for this rule."

    return explanation

if __name__ == "__main__":

    print(explain_rule("free_shipping"))

    print(explain_rule("cancellation_allowed"))

    print(explain_rule("payment_data_protection"))
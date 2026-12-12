
import re

try:
    from .intent_recognition import recognize_intent
    from .inference_engine import forward_chain, backward_chain
    from .facts import FACTS
    from .explanation import explain_rule
    from .scope_validator import (
        is_in_scope,
        get_out_of_scope_response
    )
    from .demo_orders import get_order

except ImportError:
    from intent_recognition import recognize_intent
    from inference_engine import forward_chain, backward_chain
    from facts import FACTS
    from explanation import explain_rule
    from scope_validator import (
        is_in_scope,
        get_out_of_scope_response
    )
    from demo_orders import get_order


class DialogueManager:

    def __init__(self):
        self.conversation_history = []
        self.last_intent = None
        self.pending_question = None
        self.last_shipping_amount = None
        self.last_order_status = None
        self.last_order_id = None

    def save_message(self, role, message):
        self.conversation_history.append({
            "role": role,
            "message": message
        })
        self.conversation_history = self.conversation_history[-12:]

    def extract_amount(self, message):
        match = re.search(
            r'(?:rs\.?|₹|inr)?\s*(\d+)',
            message.lower()
        )

        if match:
            return int(match.group(1))

        return None

    def extract_status(self, message):
        message = message.lower()

        if "pending" in message or "not shipped" in message:
            return "Pending"

        if "shipped" in message or "dispatched" in message:
            return "Shipped"

        if "delivered" in message:
            return "Delivered"

        return None

    def extract_order_id(self, message):
        match = re.search(
            r"\bZM\d{11}\b",
            message.upper()
        )

        if match:
            return match.group(0)

        return None

    def get_small_talk_response(self, message):
        """
        Handle basic conversational messages without external AI.
        """

        normalized = re.sub(
            r"[^\w\s]",
            "",
            message.lower()
        ).strip()

        if normalized in {
            "thanks",
            "thank you",
            "thankyou",
            "thanks a lot",
            "thank you so much"
        }:
            return (
                "You're welcome! I'm happy to help. "
                "Let me know if you have any other ZenithMart questions."
            )

        if normalized in {
            "bye",
            "goodbye",
            "see you",
            "see you later"
        }:
            return (
                "Goodbye! Thank you for shopping with ZenithMart. "
                "Have a great day!"
            )

        if normalized in {"okay", "ok", "alright"}:
            return (
                "Alright! Let me know if you need any more help "
                "with ZenithMart."
            )

        return None

    def get_order_response(self, order_id, purpose):
        """
        Retrieve an order from local simulated order records.
        """

        order = get_order(order_id)

        if order is None:
            return (
                f"I couldn't find an order with ID {order_id}. "
                "Please check the ID and try again. "
                "These are simulated demonstration orders."
            )

        self.last_order_id = order["order_id"]
        self.last_order_status = order["status"]

        if purpose == "order_tracking":
            return (
                f"Order ID: {order['order_id']}\n"
                f"Order status: {order['status']}\n"
                "This is a simulated demonstration order."
            )

        elif purpose == "order_cancellation":
            return self.generate_cancellation_response(
                order["status"]
            )

        return "I couldn't determine what you want to know about this order."

    def get_response(self, user_message):

        if not isinstance(user_message, str) or not user_message.strip():
            return "Please enter your question so I can help you."

        user_message = user_message.strip()
        self.save_message("user", user_message)

        # Handle simple conversational messages first.
        small_talk_response = self.get_small_talk_response(
            user_message
        )

        if small_talk_response:
            self.save_message("assistant", small_talk_response)
            return small_talk_response

        # Recognize the user's intent.
        intent = recognize_intent(user_message)

        # Handle pending Order ID requests.
        if self.pending_question in (
            "order_tracking_id",
            "cancellation_order_id"
        ):

            order_id = self.extract_order_id(user_message)

            if order_id is None:

                # Allow the user to change the pending request.
                if intent == "order_cancellation":
                    self.pending_question = "cancellation_order_id"

                elif intent == "order_tracking":
                    self.pending_question = "order_tracking_id"

                # Reject unrelated requests without losing
                # the pending Order ID request.
                elif not is_in_scope(user_message, intent):
                    response = get_out_of_scope_response()
                    self.save_message("assistant", response)
                    return response

                response = (
                    "Please provide a valid Order ID. "
                    "For example: ZM26121200001"
                )

                self.save_message("assistant", response)
                return response

            # Convert pending state into the actual purpose.
            if self.pending_question == "order_tracking_id":
                purpose = "order_tracking"
            else:
                purpose = "order_cancellation"

            self.pending_question = None

            response = self.get_order_response(
                order_id,
                purpose
            )

            # If the Order ID is invalid, allow another attempt.
            if get_order(order_id) is None:
                self.pending_question = (
                    "order_tracking_id"
                    if purpose == "order_tracking"
                    else "cancellation_order_id"
                )

            self.save_message("assistant", response)
            return response

        # Support follow-up questions about the last checked order.
        message_lower = user_message.lower()

        if self.last_order_id:

            if (
                intent == "unknown"
                and any(word in message_lower for word in (
                    "status",
                    "where is it",
                    "where is my order",
                    "track it",
                    "track my order"
                ))
            ):
                intent = "order_tracking"

        is_why_followup = (
            bool(re.search(r"\bwhy\b", message_lower))
            and (
                self.last_order_status is not None
                or self.last_intent in {
                    "order_tracking",
                    "order_cancellation",
                    "shipping_info",
                    "return_policy",
                    "refund_info",
                    "payment_info"
                }
            )
        )

        # Validate scope.
        if not is_in_scope(user_message, intent) and not is_why_followup:
            response = get_out_of_scope_response()
            self.save_message("assistant", response)
            return response

        # Preserve previous intent for contextual Why questions.
        if not is_why_followup:
            self.last_intent = intent

        response = self.generate_response(intent, user_message)

        self.save_message("assistant", response)

        return response

    def generate_cancellation_response(self, status):

        self.last_order_status = status

        current_facts = [
            fact for fact in FACTS
            if fact[0] != "order_status"
        ]

        current_facts.append(("order_status", status))

        if status == "Pending":

            allowed = backward_chain(
                ("cancellation_decision", "Pending", "allowed"),
                facts=current_facts
            )

            if allowed:
                return (
                    f"Your order {self.last_order_id} is currently "
                    "Pending, so cancellation is allowed before "
                    "shipping. This is a simulated order; no actual "
                    "cancellation has been performed."
                )

        elif status == "Shipped":

            not_allowed = backward_chain(
                ("cancellation_decision", "Shipped", "not_allowed"),
                facts=current_facts
            )

            if not_allowed:
                return (
                    f"Sorry, order {self.last_order_id} has already "
                    "been shipped. Cancellation is not allowed."
                )

        elif status == "Delivered":

            return (
                f"Order {self.last_order_id} has already been delivered. "
                "Cancellation is unavailable, but you may be eligible "
                "for a return."
            )

        return "I couldn't verify the cancellation status."

    def generate_response(self, intent, message):

        message_lower = message.lower()

        # WHY QUESTIONS
        if re.search(r"\bwhy\b", message_lower):

            if "shipping" in message_lower:

                if "free" in message_lower:
                    return explain_rule("free_shipping")

                amount = self.extract_amount(message)

                if amount is None:
                    amount = self.last_shipping_amount

                if amount is not None and amount >= 499:
                    return (
                        f"Your order amount is ₹{amount}, which meets "
                        "the ₹499 minimum requirement. Therefore, "
                        "standard shipping is free."
                    )

                elif amount is not None:
                    return (
                        f"Your order amount is ₹{amount}, which is below "
                        "₹499. Therefore, standard shipping costs ₹49."
                    )

                return (
                    "Standard shipping is free for orders of ₹499 or more. "
                    "Orders below ₹499 have a ₹49 shipping charge."
                )

            elif (
                "cancel" in message_lower
                or self.last_order_status is not None
            ):

                status = self.extract_status(message)

                if status is None:
                    status = self.last_order_status

                if status == "Shipped":
                    return explain_rule("cancellation_not_allowed")

                elif status == "Pending":
                    return explain_rule("cancellation_allowed")

                elif status == "Delivered":
                    return (
                        "Cancellation is unavailable because "
                        "your order has already been delivered. "
                        "You may be eligible for a return."
                    )

                return (
                    "I need to check your order status before "
                    "explaining its cancellation decision."
                )

            elif "payment" in message_lower or "collect" in message_lower:
                return explain_rule("payment_data_protection")

            elif "return" in message_lower:
                return explain_rule("return_after_delivery")

            return (
                "I can explain decisions about shipping, cancellation, "
                "returns, and payments. What would you like to know?"
            )

        # GREETING
        if intent == "greeting":
            return (
                "Hello! Welcome to ZenithMart. "
                "I'm Zara, your shopping assistant. "
                "How can I help you today?"
            )

        # SHIPPING
        elif intent == "shipping_info":

            amount = self.extract_amount(message)

            if "zenithfast" in message_lower or "express" in message_lower:
                return (
                    "ZenithFast delivery takes 1–2 business days "
                    "and costs ₹99."
                )

            if amount is not None:

                self.last_shipping_amount = amount

                derived_facts = forward_chain([
                    ("order_amount", amount)
                ])

                free_shipping = (
                    ("shipping_fee", "standard", "free")
                    in derived_facts
                )

                if free_shipping:
                    return (
                        f"Good news! Your order amount is ₹{amount}, "
                        "so you qualify for free standard shipping. "
                        "Standard delivery takes 3–5 business days."
                    )

                return (
                    f"For your ₹{amount} order, standard shipping "
                    "costs ₹49. Standard delivery takes "
                    "3–5 business days."
                )

            return (
                "Standard shipping costs ₹49 and takes "
                "3–5 business days. Orders of ₹499 or more "
                "qualify for free standard shipping. "
                "ZenithFast costs ₹99 and takes 1–2 business days."
            )

        # ORDER CANCELLATION
        elif intent == "order_cancellation":

            order_id = self.extract_order_id(message)

            if order_id:
                return self.get_order_response(
                    order_id,
                    "order_cancellation"
                )

            if self.last_order_id:
                order = get_order(self.last_order_id)

                if order:
                    return self.generate_cancellation_response(
                        order["status"]
                    )

            self.pending_question = "cancellation_order_id"

            return (
                "I can help with cancellation. "
                "Please provide your Order ID so I can check "
                "its actual status."
            )

        # RETURN POLICY
        elif intent == "return_policy":
            return (
                "Returns and exchanges are available after delivery "
                "for eligible products. Mobile accessories, skincare, "
                "and personal care products are non-returnable. "
                "Please check the product page for its return eligibility."
            )

        # REFUND INFORMATION
        elif intent == "refund_info":
            return (
                "Refunds are processed within 5–7 business days. "
                "For returned products, processing begins after "
                "the returned product is received."
            )

        # PAYMENT INFORMATION
        elif intent == "payment_info":
            return (
                "ZenithMart uses simulated payments in this demo. "
                "We do not collect card details, CVVs, passwords, "
                "or OTPs. No real money is transferred."
            )

        # PRODUCT CATEGORIES
        elif intent == "product_categories":
            return (
                "ZenithMart offers five product categories: "
                "Apparel, Footwear, Electronics, Grooming, "
                "and Accessories."
            )

        # CUSTOMER SUPPORT
        elif intent == "customer_support":
            return (
                "You can contact ZenithMart customer support at "
                "support@zenithmart.example."
            )

        # ORDER TRACKING
        elif intent == "order_tracking":

            order_id = self.extract_order_id(message)

            if order_id:
                return self.get_order_response(
                    order_id,
                    "order_tracking"
                )

            # Reuse the last verified order for follow-up questions.
            if self.last_order_id:
                return self.get_order_response(
                    self.last_order_id,
                    "order_tracking"
                )

            self.pending_question = "order_tracking_id"

            return (
                "Please provide your Order ID so I can check "
                "its status. For example: ZM26121200001"
            )

        # SAFE FALLBACK
        return get_out_of_scope_response()


if __name__ == "__main__":

    bot = DialogueManager()

    test_queries = [
        "Hello",
        "What are the shipping charges?",
        "My order amount is 600, what is the shipping fee?",
        "My order amount is 300, what is the shipping fee?",
        "Can I cancel my order?",
        "Can I return my product?",
        "When will I get my refund?",
        "What payment details do you collect?",
        "What product categories do you have?",
        "How can I contact support?",
        "Where is my order?",
        "Why is shipping free?",
        "Why don't you collect payment details?",
        "Write a Java program to sort an array",
        "What is the capital of France?",
        "Tell me a joke",
        "Thank you",
        "Goodbye"
    ]

    for query in test_queries:
        print("\nCustomer:", query)
        print("Zara:", bot.get_response(query))

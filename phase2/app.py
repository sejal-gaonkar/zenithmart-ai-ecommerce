
try:
    from .dialogue_manager import DialogueManager
except ImportError:
    from dialogue_manager import DialogueManager


def display_welcome():
    print("\n" + "=" * 55)
    print("             ZENITHMART AI CHATBOT")
    print("                  Zara")
    print("=" * 55)
    print("Hello! Welcome to ZenithMart.")
    print("I'm Zara, your shopping assistant.")
    print("\nYou can ask me about:")
    print("- Order tracking")
    print("- Order cancellation")
    print("- Shipping charges")
    print("- Returns and refunds")
    print("- Payment information")
    print("- Product categories")
    print("- Customer support")
    print("\nType 'exit' or 'quit' to end the conversation.")
    print("Type 'reset' to start a new conversation.")
    print("=" * 55)


def run_chatbot():

    bot = DialogueManager()

    display_welcome()

    while True:

        try:
            user_message = input("\nYou: ").strip()

            if not user_message:
                print("Zara: Please enter a question.")
                continue

            command = user_message.lower()

            if command in ("exit", "quit", "bye"):
                print("\nZara: Thank you for visiting ZenithMart!")
                print("Have a great day. Goodbye!")
                break

            if command == "reset":
                bot = DialogueManager()
                print("\nZara: Your conversation has been reset.")
                print("How can I help you?")
                continue

            response = bot.get_response(user_message)

            print("\nZara:", response)

        except KeyboardInterrupt:
            print("\n\nZara: Goodbye! Thank you for visiting ZenithMart.")
            break

        except EOFError:
            print("\n\nZara: Conversation ended.")
            break


if __name__ == "__main__":
    run_chatbot()

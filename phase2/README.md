
# ZenithMart - Zara E-Commerce Chatbot (Phase 2)

## 1. Project Overview

ZenithMart is a demonstration e-commerce chatbot project developed as part of the AI course assignment.

Zara is a rule-based shopping assistant that answers customer questions about the ZenithMart demo store.

Unlike an API-based generative chatbot, this Phase 2 implementation works locally using Python, a knowledge base, intent recognition, and a custom inference engine.

The chatbot does not use OpenAI, Gemini, or any external AI API.

## 2. Features

- Intent recognition using keywords, phrases, and spelling normalization.
- Knowledge base containing ZenithMart store facts.
- Rule-based reasoning using forward chaining and backward chaining.
- First-order logic unification with variables.
- Order tracking using simulated order records.
- Order cancellation decisions based on order status.
- Conversation memory and contextual follow-up questions.
- Explanation of selected rule-based decisions.
- Out-of-scope question validation.
- Standalone browser interface using Streamlit.
- Offline operation without external AI services.

## 3. Technologies Used

- Python
- Regular Expressions
- SQLite / local demo data, where applicable
- Streamlit
- Pytest

No external generative AI API is used in Phase 2.

## 4. Project Structure

```text
phase2/
│
├── UI_app.py
├── app.py
├── dialogue_manager.py
├── explanation.py
├── facts.py
├── inference_engine.py
├── intent_recognition.py
├── knowledge_base.py
├── rules.py
├── scope_validator.py
├── demo_orders.py
│
├── requirements.txt
├── README.md
│
└── tests/
    ├── test_intents.py
    ├── test_knowledge_base.py
    └── test_scope_validator.py
```

## 5. Installation

### Step 1: Install Python

Install Python and ensure that the Python launcher (`py`) is available in the terminal.

### Step 2: Install dependencies

Open the project root directory in the terminal and run:

```bash
py -m pip install -r phase2/requirements.txt
```

## 6. Running the Chatbot

### Option A: Standalone Browser Interface

Run:

```bash
py -m streamlit run phase2/UI_app.py
```

Streamlit opens the Zara chatbot in your default browser.

### Option B: Command-Line Interface

Run:

```bash
py phase2/app.py
```

The chatbot can also be used directly through the terminal.

## 7. Chatbot Capabilities

Zara supports the following e-commerce topics:

| Topic | Example question |
|---|---|
| Order tracking | Where is my order? |
| Order cancellation | Can I cancel my order? |
| Shipping | How much is standard shipping? |
| Returns | Can I return my product? |
| Refunds | When will I receive my refund? |
| Payments | Do you collect OTPs? |
| Product categories | What products do you sell? |
| Customer support | How can I contact support? |

Zara also handles basic conversational messages and rejects unrelated questions outside the e-commerce domain.

## 8. Demo Order Behaviour

The project uses simulated order records for demonstration.

Example Order ID:

```text
ZM26121200001
```

The chatbot checks the local order data and uses the retrieved order status to determine whether cancellation is allowed.

- Pending: cancellation is allowed before shipping.
- Shipped: cancellation is not allowed.
- Delivered: cancellation is unavailable; return eligibility may apply.

These are simulated orders. No real cancellation, payment, or refund transaction is performed.

## 9. Knowledge Base and Reasoning

The knowledge base is represented using facts and IF-THEN rules.

The inference engine implements:

- Unification
- Variable substitution
- Occurs check
- Forward chaining
- Backward chaining

Forward chaining derives conclusions from available facts.

Backward chaining checks whether a requested conclusion can be proved using facts and rules.

The explanation component provides rule-based explanations for supported decisions.

## 10. Testing

Run the automated tests from the project root:

```bash
py -m pytest phase2/tests -v
```

The tests cover:

- Intent recognition
- Knowledge base retrieval
- Scope validation
- Rejection of unrelated questions

## 11. Offline Operation

The Phase 2 chatbot runs locally on the user's computer.

It does not require:
- OpenAI API keys
- Gemini API keys
- External AI services
- Internet access for chatbot reasoning

Internet access may be required initially to install Python packages.

## 12. Limitations

- Order information is based on simulated demonstration records.
- Payment processing is simulated.
- The chatbot supports the predefined ZenithMart e-commerce domain.
- Answers are limited to information represented in its knowledge base and rules.
- It cannot perform actual purchases, cancellations, payments, or refunds.

## 13. Phase 1 and Phase 2

Phase 1 used an AI API-based chatbot as part of the e-commerce application.

Phase 2 replaces the generative chatbot approach with a locally implemented rule-based reasoning system.

The Phase 2 implementation focuses on intent recognition, knowledge representation, logical inference, dialogue management, and explainability.

## 14. Academic Declaration

This project implements a rule-based e-commerce chatbot for academic demonstration.

The implementation and testing of the inference engine, knowledge base, rules, and dialogue system should be reviewed and verified by the project team before submission.

## 15. Project Team

1. SHAZAMA SHARIFF  USN - 1RF24IS105
2. SEJAL SHRAVAN GAONKAR - 1RF24IS101

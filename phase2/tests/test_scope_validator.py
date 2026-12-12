
import pytest

try:
    from phase2.scope_validator import (
        is_in_scope,
        is_out_of_scope_request,
        get_out_of_scope_response
    )
except ImportError:
    from scope_validator import (
        is_in_scope,
        is_out_of_scope_request,
        get_out_of_scope_response
    )


@pytest.mark.parametrize("query,intent", [
    ("Hello", "greeting"),
    ("What are the shipping charges?", "shipping_info"),
    ("Can I cancel my order?", "order_cancellation"),
    ("Why can't I cancel my shipped order?", "unknown"),
    ("Can I return my product?", "return_policy"),
    ("When will I get my refund?", "refund_info"),
    ("What payment methods do you accept?", "payment_info"),
    ("Where is my order?", "order_tracking"),
    ("What products do you sell?", "unknown"),
])
def test_valid_ecommerce_questions(query, intent):
    assert is_in_scope(query, intent) is True


@pytest.mark.parametrize("query", [
    "Write a Java program to sort an array",
    "What is the capital of France?",
    "Tell me a joke",
    "What is the weather today?",
    "Write me an essay about artificial intelligence",
    "Explain this programming problem",
])
def test_out_of_scope_questions(query):
    assert is_out_of_scope_request(query) is True
    assert is_in_scope(query, "unknown") is False


def test_out_of_scope_request_overrides_ecommerce_keyword():
    query = "Write a Java program about online orders"

    assert is_in_scope(query, "order_tracking") is False


def test_empty_question_is_rejected():
    assert is_in_scope("", "unknown") is False


def test_out_of_scope_response_is_available():
    response = get_out_of_scope_response()

    assert isinstance(response, str)
    assert "outside my scope" in response

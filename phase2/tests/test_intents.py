
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from intent_recognition import recognize_intent


def test_order_tracking():
    assert recognize_intent("Where is my order?") == "order_tracking"


def test_order_cancellation():
    assert recognize_intent("I want to cancel my order") == "order_cancellation"


def test_shipping_info():
    assert recognize_intent("What are the shipping charges?") == "shipping_info"


def test_return_policy():
    assert recognize_intent("Can I return my product?") == "return_policy"


def test_refund_info():
    assert recognize_intent("When will I get my refund?") == "refund_info"


def test_unknown_intent():
    assert recognize_intent("Tell me a joke") == "unknown"


def test_empty_input():
    assert recognize_intent("") == "unknown"

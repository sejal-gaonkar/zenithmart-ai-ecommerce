
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from knowledge_base import get_facts, get_fact, fact_exists


def test_get_all_shipping_fees():
    result = get_facts("shipping_fee")

    assert len(result) == 2
    assert ("shipping_fee", "standard", 49) in result
    assert ("shipping_fee", "zenithfast", 99) in result


def test_get_standard_shipping_fee():
    result = get_fact("shipping_fee", "standard")

    assert result == ("shipping_fee", "standard", 49)


def test_get_unknown_fact():
    result = get_fact("unknown_predicate")

    assert result is None


def test_fact_exists():
    assert fact_exists("product_category", "Apparel") is True


def test_fact_does_not_exist():
    assert fact_exists("product_category", "Furniture") is False

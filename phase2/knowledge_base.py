
from facts import FACTS


def get_facts(predicate):
    """
    Retrieve all facts matching a given predicate.

    Example:
        get_facts("shipping_fee")
    """
    return [
        fact for fact in FACTS
        if fact[0] == predicate
    ]


def get_fact(predicate, *arguments):
    """
    Retrieve a fact matching both predicate and arguments.

    Example:
        get_fact("shipping_fee", "standard")
    """
    for fact in FACTS:
        if fact[0] == predicate and fact[1:1 + len(arguments)] == arguments:
            return fact

    return None


def fact_exists(predicate, *arguments):
    """
    Check whether a matching fact exists.
    """
    return get_fact(predicate, *arguments) is not None


if __name__ == "__main__":
    print("Standard shipping fees:")
    print(get_facts("shipping_fee"))

    print("\nStandard shipping fee:")
    print(get_fact("shipping_fee", "standard"))

    print("\nDoes the Apparel category exist?")
    print(fact_exists("product_category", "Apparel"))

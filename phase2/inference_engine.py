from facts import FACTS
from rules import RULES
def is_variable(value):
    """Check whether a value represents a logical variable."""
    return isinstance(value, str) and value.startswith("?")


# Step 1: Resolve variable substitutions
def resolve(value, substitutions):
    visited = set()

    while is_variable(value) and value in substitutions:
        if value in visited:
            raise ValueError("Circular substitution detected")

        visited.add(value)
        value = substitutions[value]

    if isinstance(value, tuple):
        return tuple(resolve(item, substitutions) for item in value)

    if isinstance(value, list):
        return [resolve(item, substitutions) for item in value]

    return value

# Step 2: Perform occurs check
def occurs_check(variable, value, substitutions):
    value = resolve(value, substitutions)

    if variable == value:
        return True

    if isinstance(value, (tuple, list)):
        return any(
            occurs_check(variable, item, substitutions)
            for item in value
        )

    return False
# Step 3: Bind a variable to a value
def bind(variable, value, substitutions):
    """Create a substitution if it does not produce a cycle."""

    value = resolve(value, substitutions)

    if variable == value:
        return True

    if occurs_check(variable, value, substitutions):
        return False

    substitutions[variable] = value
    return True


# Step 4: Unify two terms recursively
def unify_terms(value1, value2, substitutions):
    """Match two terms and update their substitutions."""

    value1 = resolve(value1, substitutions)
    value2 = resolve(value2, substitutions)

    # Case 1: Both values are equal
    if value1 == value2:
        return True

    # Case 2: First value is a variable
    if is_variable(value1):
        return bind(value1, value2, substitutions)

    # Case 3: Second value is a variable
    if is_variable(value2):
        return bind(value2, value1, substitutions)

    # Case 4: Both are compound expressions
    if isinstance(value1, (tuple, list)) and isinstance(value2, (tuple, list)):

        # Container types must match
        if type(value1) != type(value2):
            return False

        # Check argument counts
        if len(value1) != len(value2):
            return False

        # Recursively unify corresponding elements
        for item1, item2 in zip(value1, value2):
            if not unify_terms(item1, item2, substitutions):
                return False

        return True

    # Case 5: Constant mismatch
    return False


# Step 5: Main unification function
def unify(expression1, expression2):
    """
    Match two logical expressions and return variable substitutions.
    """

    # Check predicates
    if expression1[0] != expression2[0]:
        return None

    # Check argument counts
    if len(expression1) != len(expression2):
        return None

    # Initialize substitutions
    substitutions = {}

    # Unify corresponding arguments
    for value1, value2 in zip(expression1[1:], expression2[1:]):

        if not unify_terms(value1, value2, substitutions):
            return None

    # Resolve all final substitutions
    for variable in list(substitutions):
        substitutions[variable] = resolve(
            substitutions[variable], substitutions
        )

    return substitutions


# Step 6: Test all functions
if __name__ == "__main__":

    print("Variable checking:")
    print(is_variable("?X"))
    print(is_variable("laptop"))

    print("\nResolve helper test:")

    test_substitutions = {
        "?X": "?Y",
        "?Y": "laptop"
    }

    print(resolve("?X", test_substitutions))
    print(resolve("?Y", test_substitutions))

    print("\nOccurs Check Tests:")
    print(occurs_check("?X", "?X", {}))
    print(occurs_check("?X", ("details", "?X"), {}))
    print(occurs_check("?X", "laptop", {}))
    print(occurs_check("?X", "?Y", test_substitutions))

    print("\nTest 1: Simple substitution")
    print(unify(
        ("price", "?X"),
        ("price", 500)
    ))

    print("\nTest 2: Constant mismatch")
    print(unify(
        ("price", 500),
        ("price", 600)
    ))

    print("\nTest 3: Different predicates")
    print(unify(
        ("price", "?X"),
        ("shipping", 500)
    ))

    print("\nTest 4: Repeated variable conflict")
    print(unify(
        ("price", "?X", "?X"),
        ("price", "laptop", "phone")
    ))

    print("\nTest 5: Two independent variables")
    print(unify(
        ("product_price", "?X", "?Y"),
        ("product_price", "laptop", 50000)
    ))

    print("\nTest 6: Chained substitutions")
    print(unify(
        ("price", "?X", "?Y"),
        ("price", "?Y", "laptop")
    ))

    print("\nTest 7: Repeated variable success")
    print(unify(
        ("price", "?X", "?X"),
        ("price", "laptop", "laptop")
    ))

    print("\nTest 8: Same variable conflict")
    print(unify(
        ("price", "?X", "?X"),
        ("price", "laptop", "phone")
    ))

    print("\nTest 9: Variable to variable")
    print(unify(
        ("price", "?X"),
        ("price", "?Y")
    ))

    print("\nTest 10: Variable chain")
    print(unify(
        ("price", "?X", "?Y"),
        ("price", "?Y", "laptop")
    ))

    print("\nTest 11: Direct circular substitution")
    print(unify(
        ("price", "?X"),
        ("price", "?X")
    ))

    print("\nTest 12: Variable equality")
    print(unify(
        ("price", "?X", "?Y"),
        ("price", "?Y", "?X")
    ))

    print("\nTest 13: Nested occurs check")
    print(unify(
        ("price", "?X"),
        ("price", ("details", "?X"))
    ))

    print("\nTest 14: Variable with list value")
    print(unify(
        ("product", "?X"),
        ("product", ["details", "laptop"])
    ))

    print("\nTest 15: Compound container mismatch")
    print(unify(
        ("product", ("details", "laptop")),
        ("product", ["details", "laptop"])
    ))

def match_condition(condition, facts):
    """
    Find facts that match a rule condition.
    Return the matching substitutions.
    """
    matches = []

    for fact in facts:
        substitutions = unify(condition, fact)

        if substitutions is not None:
            matches.append(substitutions)

    return matches




def match_conditions(conditions, facts):
    """
    Match all conditions of a rule against available facts.
    Return all valid substitution combinations.
    """

    substitutions_list = [{}]

    for condition in conditions:
        new_substitutions_list = []

        for current_substitutions in substitutions_list:
            resolved_condition = tuple(
                resolve(item, current_substitutions)
                for item in condition
            )

            matches = match_condition(resolved_condition, facts)

            for match in matches:
                combined = current_substitutions.copy()
                valid = True

                for variable, value in match.items():
                    if variable in combined:
                        if resolve(combined[variable], combined) != resolve(value, combined):
                            valid = False
                            break
                    else:
                        combined[variable] = value

                if valid:
                    new_substitutions_list.append(combined)

        substitutions_list = new_substitutions_list

        if not substitutions_list:
            break

    return substitutions_list

def evaluate_comparison(condition, substitutions):
    """
    Evaluate numerical comparison conditions.
    """

    operator, value1, value2 = condition

    value1 = resolve(value1, substitutions)
    value2 = resolve(value2, substitutions)

    if operator == "less_than":
        return value1 < value2

    elif operator == "greater_equal":
        return value1 >= value2

    return False

def evaluate_rule(rule, facts):
    """
    Evaluate one rule against the available facts.
    Return conclusions when all conditions are satisfied.
    """

    normal_conditions = []
    comparison_conditions = []

    for condition in rule["conditions"]:
        if condition[0] in ("less_than", "greater_equal"):
            comparison_conditions.append(condition)
        else:
            normal_conditions.append(condition)

    substitutions_list = match_conditions(normal_conditions, facts)

    conclusions = []

    for substitutions in substitutions_list:
        comparisons_passed = True

        for condition in comparison_conditions:
            if not evaluate_comparison(condition, substitutions):
                comparisons_passed = False
                break

        if comparisons_passed:
            conclusion = tuple(
                resolve(item, substitutions)
                for item in rule["conclusion"]
            )

            conclusions.append(conclusion)

    return conclusions
# -----------------------------
# Forward Chaining
# -----------------------------
def forward_chain(initial_facts=None):
    """
    Apply rules repeatedly until no new facts can be derived.
    Return all original and derived facts.
    """

    working_facts = list(FACTS)

    if initial_facts:
        working_facts.extend(initial_facts)

    changed = True

    while changed:
        changed = False

        for rule in RULES:
            conclusions = evaluate_rule(rule, working_facts)

            for conclusion in conclusions:
                if conclusion not in working_facts:
                    working_facts.append(conclusion)
                    changed = True

    return working_facts
if __name__ == "__main__":
    result = forward_chain([
        ("order_amount", 600)
    ])

    for fact in result:
        if fact[0] == "shipping_fee":
            print(fact)


def find_rules_for_goal(goal, rules):
    """
    Find rules whose conclusions can match the requested goal.
    """
    matching_rules = []

    for rule in rules:
        substitutions = unify(rule["conclusion"], goal)

        if substitutions is not None:
            matching_rules.append((rule, substitutions))

    return matching_rules


def backward_chain(goal, facts=None, rules=None, visited=None):
    """
    Recursively prove a goal using facts and rules.
    """

    if facts is None:
        facts = FACTS

    if rules is None:
        rules = RULES

    if visited is None:
        visited = set()

    goal_key = tuple(goal)

    if goal_key in visited:
        return False

    visited = visited | {goal_key}

    # Step 1: Check whether the goal is already a fact.
    for fact in facts:
        if unify(goal, fact) is not None:
            return True

    # Step 2: Find rules that can prove the goal.
    matching_rules = find_rules_for_goal(goal, rules)

    # Step 3: Try each matching rule.
    for rule, substitutions in matching_rules:

        conditions = [
            tuple(resolve(item, substitutions) for item in condition)
            for condition in rule["conditions"]
        ]

        # Separate normal and comparison conditions.
        normal_conditions = []
        comparison_conditions = []

        for condition in conditions:
            if condition[0] in ("less_than", "greater_equal"):
                comparison_conditions.append(condition)
            else:
                normal_conditions.append(condition)

        # Find possible substitutions for normal conditions.
        matches = match_conditions(normal_conditions, facts)

        for match in matches:
            combined = substitutions.copy()
            combined.update(match)

            # Check numerical comparisons.
            comparisons_passed = all(
                evaluate_comparison(condition, combined)
                for condition in comparison_conditions
            )

            if not comparisons_passed:
                continue

            # Recursively prove every normal condition.
            conditions_proved = True

            for condition in normal_conditions:
                resolved_condition = tuple(
                    resolve(item, combined) for item in condition
                )

                if not backward_chain(
                    resolved_condition,
                    facts,
                    rules,
                    visited.copy()
                ):
                    conditions_proved = False
                    break

            if conditions_proved:
                return True

    return False

if __name__ == "__main__":
    print(
        "Backward chaining:",
        backward_chain(
            ("cancellation_decision", "Pending", "allowed")
        )
    )

    print(
        "Free shipping:",
        backward_chain(
            ("shipping_fee", "standard", "free"),
            facts=FACTS + [("order_amount", 600)]
        )
    )
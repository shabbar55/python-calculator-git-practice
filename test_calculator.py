# Run this file with: python test_calculator.py
from calculator import calculate


def run_tests():
    assert calculate(2, 3, "+") == 5
    assert calculate(10, 4, "-") == 6
    assert calculate(3, 5, "*") == 15
    assert calculate(12, 3, "/") == 4
    assert calculate(1.5, 2, "+") == 3.5

    try:
        calculate(5, 0, "/")
    except ValueError:
        pass
    else:
        raise AssertionError("Division by zero should fail.")

    try:
        calculate(2, 3, "?")
    except ValueError:
        pass
    else:
        raise AssertionError("Unknown operation should fail.")

    print("All 7 calculator tests passed!")


if __name__ == "__main__":
    run_tests()

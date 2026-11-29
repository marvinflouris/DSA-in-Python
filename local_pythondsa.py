"""
local_pythondsa — Self-contained replacement for jovian.pythondsa

Provides test evaluation utilities and binary search helpers
used across the DSA course notebooks and assignments.
No cloud APIs, no API keys, runs entirely locally.
"""

from typing import Any, Callable, Dict, List, Tuple


def evaluate_test_case(
    func: Callable,
    test: Dict[str, Any]
) -> Tuple[Any, bool]:
    """
    Evaluate a single test case.

    Parameters
    ----------
    func : Callable
        The function to test. If test['input'] is a dict,
        func will be called as func(**input). Otherwise func(input).
    test : Dict[str, Any]
        Dictionary with keys:
        - 'input': dict or single argument
        - 'output': expected result

    Returns
    -------
    Tuple[Any, bool]
        (actual_result, passed)
    """
    input_data = test['input']
    expected = test['output']

    # Call the function
    if isinstance(input_data, dict):
        result = func(**input_data)
    else:
        result = func(input_data)

    passed = result == expected
    return result, passed


def evaluate_test_cases(
    func: Callable,
    tests: List[Dict[str, Any]]
) -> List[Tuple[Any, bool]]:
    """
    Evaluate multiple test cases and print a summary.

    Parameters
    ----------
    func : Callable
        The function to test.
    tests : List[Dict[str, Any]]
        List of test dictionaries as described in evaluate_test_case.

    Returns
    -------
    List[Tuple[Any, bool]]
        List of (result, passed) tuples, one per test case.
    """
    results = []
    total = len(tests)
    passed_count = 0

    for i, test in enumerate(tests, start=1):
        result, passed = evaluate_test_case(func, test)
        results.append((result, passed))

        print(f"TEST CASE #{i - 1}")
        print(f"  Input: {test['input']}")
        print(f"  Expected: {test['output']}")
        print(f"  Actual: {result}")
        print(f"  Result: {'PASSED' if passed else 'FAILED'}")

        if passed:
            passed_count += 1

    # Summary
    print(f"\n{'='*40}")
    print(f"SUMMARY: TOTAL: {total}, PASSED: {passed_count}, FAILED: {total - passed_count}")
    print(f"{'='*40}\n")

    return results


def binary_search(
    low: int,
    high: int,
    condition: Callable[[int], str]
) -> int:
    """
    Generic binary search algorithm.

    Parameters
    ----------
    low : int
        Lower bound index (inclusive).
    high : int
        Upper bound index (inclusive).
    condition : Callable[[int], str]
        Function that takes a mid index and returns:
        - 'found' — the target is at mid
        - 'left' — search in the left half
        - 'right' — search in the right half

    Returns
    -------
    int
        Index of the found element, or -1 if not found.
    """
    while low <= high:
        mid = (low + high) // 2
        result = condition(mid)

        if result == 'found':
            return mid
        elif result == 'left':
            high = mid - 1
        elif result == 'right':
            low = mid + 1
        else:
            raise ValueError(
                f"Invalid condition result: {result}. "
                "Must be 'found', 'left', or 'right'."
            )

    return -1
"""Deterministic example of test sensitivity. Requires Python 3.8+."""
from collections import Counter


def submit(mode):
    # In-memory store commits before the first reply goes missing.
    records = []
    attempts = 0

    def store(key):
        nonlocal attempts
        attempts += 1
        if key not in records or mode == "duplicate":
            records.append(key)
        if attempts == 1:
            raise TimeoutError()
        return records.index(key) + 1

    try:
        order_id = store("A")
    except TimeoutError:
        order_id = 1 if mode == "skip-retry" else store("A")
    return order_id, attempts, len(records)


def checks(mode):
    def free(n):
        if mode == "exclusive":
            return n > 100000
        if mode == "cap":
            return 100000 <= n <= 120000
        if mode == "equivalent":
            return n > 99999
        return n >= 100000

    order_id, attempts, saved = submit(mode)
    original = [not free(99999), free(100000), free(100001), order_id == 1]
    extra = [free(150000), attempts == 2, saved == 1]
    return all(original), all(original + extra)


if __name__ == "__main__":
    faults = ["exclusive", "cap", "duplicate", "skip-retry"]
    results = Counter()
    for mode in ["clean", "equivalent"] + faults:
        pair = checks(mode)
        expected = (mode != "exclusive", mode not in faults)
        if pair != expected:
            raise AssertionError((mode, pair, expected))
        for label, passed in zip(["original", "extended"], pair):
            if not passed:
                results[label] += 1
        print(mode, pair)
    print("Detected out of 4 faults:", dict(results))

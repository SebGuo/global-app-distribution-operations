"""Illustrative first-open experiment. Counts are invented for teaching."""
from math import sqrt


def compare(control, treatment):
    """Absolute difference and approximate 95% CI for independent cohorts."""
    rates = []
    variance = 0
    for successes, size in (control, treatment):
        if min(successes, size - successes) < 10:
            raise ValueError("Normal approximation requires larger counts")
        p = successes / size
        variance += p * (1 - p) / size
        rates.append(p)
    delta = rates[1] - rates[0]
    margin = 1.96 * sqrt(variance)
    return tuple(round(x * 100, 2) for x in (delta, delta - margin, delta + margin))


if __name__ == "__main__":
    print("Synthetic difference, lower and upper limits (pp)",
          compare((320, 1000), (355, 1000)))

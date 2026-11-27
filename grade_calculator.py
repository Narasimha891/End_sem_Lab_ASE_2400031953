"""Calculate a student's average and letter grade."""

import argparse
import math
from collections.abc import Sequence


def calculate_average(scores: Sequence[float]) -> float:
    """Return the average of scores from 0 to 100."""
    if not scores:
        raise ValueError("At least one score is required.")
    if any(
        isinstance(score, bool)
        or not isinstance(score, (int, float))
        or not math.isfinite(score)
        or not 0 <= score <= 100
        for score in scores
    ):
        raise ValueError("Scores must be numbers from 0 to 100.")
    return sum(scores) / len(scores)


def letter_grade(average: float) -> str:
    """Convert a percentage average to a letter grade."""
    if (
        isinstance(average, bool)
        or not isinstance(average, (int, float))
        or not math.isfinite(average)
        or not 0 <= average <= 100
    ):
        raise ValueError("Average must be a number from 0 to 100.")
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate an average and letter grade.")
    parser.add_argument("scores", nargs="+", type=float, help="scores from 0 to 100")
    args = parser.parse_args()
    try:
        average = calculate_average(args.scores)
    except ValueError as error:
        parser.error(str(error))
    print(f"Average: {average:.2f}")
    print(f"Letter grade: {letter_grade(average)}")


if __name__ == "__main__":
    main()

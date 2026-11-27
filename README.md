# Grade Calculator

A small Python command-line tool that calculates the average of scores and assigns a letter grade.

## Run

```bash
python grade_calculator.py 85 92 78
```

Scores must be from 0 to 100. Letter grades use these boundaries: A (90+), B (80+), C (70+), D (60+), and F (below 60).

## Test

```bash
python -m unittest discover -v
```

GitHub Actions runs the unit tests on every push and pull request.

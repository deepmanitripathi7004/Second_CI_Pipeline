# Second CI Pipeline

## Overview
This project contains 10 Python programming exercises (Programs 31–40) with their corresponding pytest test cases.

## Project Structure
```text
Second_CI_Pipeline/
├── .github/
│   └── workflows/
│       └── ci.yml
├── Code/
│   ├── 31_pangram.py
│   ├── 32_count_words.py
│   ├── 33_first_non_repeating.py
│   ├── 34_check_sorted.py
│   ├── 35_move_zeros.py
│   ├── 36_most_frequent.py
│   ├── 37_rotate_string.py
│   ├── 38_missing_number_xor.py
│   ├── 39_transpose_matrix.py
│   └── 40_gcd.py
├── Test/
│   └── test files
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Technologies Used
- Python 3.12
- Pytest
- Git and GitHub
- GitHub Actions

## Run Tests Locally
Install dependencies:

```bash
pip install -r requirements.txt
```

Run all tests:

```bash
python -m pytest -v
```

## Continuous Integration
The GitHub Actions workflow (`.github/workflows/ci.yml`) runs on pull requests targeting the `main` branch. It checks Python syntax, verifies test files exist, and runs pytest.

## Test Results
Local testing: **38 tests passed**.
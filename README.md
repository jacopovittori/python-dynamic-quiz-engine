# Python Dynamic Quiz Engine
A command-line quiz game built in Python as part of my first-year *ICT Fundamentals* coursework at the Open Institute of Technology (OPIT).

## What It Does
- **Multi-Quiz Sessions:** Lets users play through structured sets of questions directly in the terminal.
- **Randomized Answer Order:** Uses index mapping with Python's `random` library to shuffle multiple-choice options without modifying the original question data.
- **Clean Input Handling:** Uses `try/except` blocks and range checks to catch invalid entries without crashing the program.
- **Score & Progression Logic:** Tracks user performance, applies pass-mark thresholds, and displays color-coded ANSI terminal feedback.

## How to Run
Make sure you have Python 3 installed, then run:

```bash
python3 Quiz.py

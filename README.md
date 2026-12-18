# CodeAlpha_TaskAutomation
A Python automation script that extracts email addresses from a .txt file using regular expressions. It removes duplicates, normalizes to lowercase, ignores invalid entries, and saves the results to a new file. Works from any folder and supports custom input/output files. Built for the CodeAlpha Python Programming Internship (Task 3).

# CodeAlpha_TaskAutomation

Email extractor script built for the **CodeAlpha Python Programming Internship (Task 3)**.

## What it does
Reads a `.txt` file, finds every email address using a regular expression, removes duplicates, and saves them to another file.

## Concepts used
`re` (regex), file handling, `sys.argv`, sets, error handling

## How to run
```bash
python extract_emails.py                      # uses input.txt -> emails.txt
python extract_emails.py mytext.txt out.txt   # custom files
```

"""CodeAlpha Task 3: Task Automation - extract email addresses from a .txt file."""
import os
import re
import sys

EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def extract_emails(text):
    """Return a sorted list of unique email addresses found in text."""
    return sorted(set(e.lower() for e in re.findall(EMAIL_PATTERN, text)))


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE_DIR, "input.txt")
    output_file = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE_DIR, "emails.txt")

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found.")
        return

    emails = extract_emails(text)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(emails))

    print(f"Found {len(emails)} unique email address(es). Saved to '{output_file}'.")
    for e in emails:
        print(" -", e)


if __name__ == "__main__":
    main()
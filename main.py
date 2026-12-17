"""Self-Incriminating Bug Lines: one subject-line entry.

Chosen from 24 candidates against the judge brief, then revised once:
the draft repeated "Homework" up front and hid the scene behind a vague
"it"; this version drops the repeat, names "my homework" where the
picture forms, keeps the exact 23:59 deadline, and still lands the
reporter's blunder on the final word, "uploading". A gate guard refuses
to emit anything outside 1-200 characters.
"""

import os

ENTRY = "Marked late at 23:59: I uploaded a screenshot of my homework uploading."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)

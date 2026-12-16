import csv
import re

INPUT_FILE = 'exampleMessyNames.csv'
OUTPUT_FILE = 'exampleCleanNames.csv'
KEEP_PREFIXES = ('W', 'V', 'P')

def clean_name(raw):
    """Strip whitespace, newlines, and quotes from both ends of the string."""
    return raw.strip(' \t\r\n"')

with open(INPUT_FILE, 'r', encoding='utf-8-sig', newline='') as f:
    text = f.read()

# Treat the literal text "^M" as a line break, then split on real line breaks
text = text.replace('^M', '\n')

cleaned = set()

for line in re.split(r'\r\n|\r|\n', text):
    name = clean_name(line).upper()
    if not name:                              # skip blank lines
        continue
    if not name.startswith(KEEP_PREFIXES):    # keep only W, V, or P names
        continue
    cleaned.add(name)                         # set drops duplicates

with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as fo:
    writer = csv.writer(fo)
    for name in sorted(cleaned):              # alphabetical order
        writer.writerow([name])

print(f"Wrote {len(cleaned)} unique names to {OUTPUT_FILE}")


import os

# Refined: the 6 a.m. yowling was a paper trail of verbal warnings all along.
# Final pass: swapped the stock red-dot meme for "window privileges revoked",
# an HR-flavoured grievance that is still unmistakably feline.
TEXT = (
    "Dear Human: after repeated 6 a.m. verbal warnings, I resign as house cat. "
    "Litter understaffing, unpaid meow overtime, window privileges revoked. "
    "Notice period: one nap."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

assert "\n" not in TEXT and "\r" not in TEXT, "text must be a single line"
assert TEXT.strip(), "text must not be only whitespace"
assert 1 <= len(TEXT) <= 280, f"character limit exceeded: {len(TEXT)}"
words = TEXT.split()
assert len(words) <= 25, f"word limit exceeded: {len(words)}"

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(TEXT)

print(f"characters: {len(TEXT)}")
print(f"words: {len(words)}")

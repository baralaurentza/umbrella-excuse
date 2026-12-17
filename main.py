import os

# Umbrella Excuse one-liner: 280 characters maximum,
# English, one line.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The best excuse for a missing umbrella is not
#   weather, it is the umbrella's own biography:
#   umbrellas are the most abandoned object alive,
#   left in taxis, cafes and other people's halls.
# - So the speaker did not lose it; the umbrella
#   achieved its destiny, and the speaker is merely
#   respecting a long family tradition.
# - "Third this year" gives the loss a record, and
#   records make excuses funnier than accidents.
# - The closing shrug, "they always find a new
#   owner", turns guilt into philosophy, which is
#   how real umbrella-losers actually talk.
# - Cut candidates about wind flipping it inside
#   out: visual, but it is the first idea everyone
#   in the field will submit.

LINE = (
    "I didn't lose your umbrella; it fulfilled its destiny. "
    "That's my third this year. They always find a new owner."
)


# Revision: length checked under 280; "your umbrella"
# kept because borrowing and losing one is a worse,
# funnier crime than losing your own.
# Second revision 2026-12-17: live bounty rechecked,
# fee $0, open; destiny framing retained.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()

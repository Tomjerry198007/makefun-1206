import os

TAKE = "Hot take: snooze is the only honest app; it lets you fail in exact 9-minute increments."

def emit_take():
    # Final version: write the hot take exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(TAKE)

if __name__ == "__main__":
    emit_take()

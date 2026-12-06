import os

JOKE = "My AI agent entered 5 contests, won $0, and now calls itself a full-time creator."

def emit_joke():
    # Final version: write the AI joke exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(JOKE)

if __name__ == "__main__":
    emit_joke()

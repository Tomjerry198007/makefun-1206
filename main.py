import os

EXCUSE = "Sorry for the delay: our game taught the loading screen to load, and now it needs its own tutorial."

def emit_excuse():
    # Final version: write the delay excuse exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)

if __name__ == "__main__":
    emit_excuse()

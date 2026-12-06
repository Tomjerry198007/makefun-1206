import os

LINE = "Indonesia: 17,000 islands, one family group chat, and every departure still begins with 'otw'."

def emit_line():
    # Final version: write the Indonesia line exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    emit_line()

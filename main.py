import os

SNIPPET = "print([p for p in range(2,50) if all(p%d for d in range(2,p))])"

def emit_snippet():
    # Final version: write the Python one-liner exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(SNIPPET)

if __name__ == "__main__":
    emit_snippet()

import os

ENTRY = "Boss, my daughter told HR at 7:12 I'm 'mostly dead,' my wife sent $60 flowers, Mom booked the church, and my desk is already a shrine. Don't resurrect me."
assert len(ENTRY) == 154

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()

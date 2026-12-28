import os
ENTRY = "I traded my 6:45 alarm for five more minutes, and Monday, a known scammer since childhood, kept the change."
def main():
    assert len(ENTRY) <= 160, len(ENTRY)
    for d in ("/output", "output"):
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "w") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass
    print(ENTRY)
if __name__ == "__main__":
    main()

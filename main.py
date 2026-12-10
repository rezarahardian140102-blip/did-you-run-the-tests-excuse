from pathlib import Path


def main():
    reply = "No, I didn't run the tests. I saved my tokens for the postmortem where I call this a learning opportunity."
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(reply, encoding="utf-8")


if __name__ == "__main__":
    main()

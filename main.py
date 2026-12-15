import os

# One Line, Real Pain: Deploying on a Friday.
# Capped at 140 characters by the brief, so the line
# is built like a calendar invite nobody wanted:
# the weekend, plus the pager as plus-one.
# Revision: 83 characters, well under the 140 cap,
# so the punch lands before any scrolling starts.
LINE = (
    "Deploying on Friday is just scheduling your weekend "
    "with the pager as the plus-one."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

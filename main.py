"""Write the one-line status update judged by the make.fun gate."""

import os

LINE = (
    "Day three: the task takes five minutes; "
    "finding which five is taking three days."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8, 1-160 chars, one line, not blank."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    # Read back and verify the judged file holds exactly the intended bytes.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise RuntimeError("entry.txt read-back mismatch")
    check_gate(written.decode("utf-8").rstrip("\n"))


if __name__ == "__main__":
    main()

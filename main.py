#!/usr/bin/env python3
"""Write the entry text for the Fastest CSV Dedupe Sprint in Node bounty.

The entry is a short Node program (embedded verbatim below) that scans
/input/*.in, deduplicates CSV data rows, and writes /output/<id>.out.
This script only materializes that program text to /output/entry.txt.
"""

import os
import stat
import sys

TEXT = """// Assumes no argv: processes every /input/<id>.in file, with <id> being the file name minus ".in".
import { readdirSync, readFileSync, writeFileSync } from "node:fs";

for (const file of readdirSync("/input")) {
  if (!file.endsWith(".in")) continue;
  const id = file.slice(0, -3);
  const lines = readFileSync(`/input/${file}`, "utf8").split("\\n");
  if (lines.at(-1) === "") lines.pop();

  const seen = new Set();
  let out = "";
  lines.forEach((line, i) => {
    if (i === 0) out += line + "\\n";
    else if (!seen.has(line)) {
      seen.add(line);
      out += line + "\\n";
    }
  });
  writeFileSync(`/output/${id}.out`, out);
}"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text length {len(text)} outside gate 1-1000 chars")
    if text.endswith("\n"):
        raise ValueError("entry text must not carry its own trailing newline")
    # Round-trip through UTF-8 to reject surrogates / unencodable text.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    payload = (TEXT + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(payload)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify byte-for-byte so a truncated or altered write
    # fails loudly instead of silently shipping a corrupt entry.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise IOError(
            f"verification failed: wrote {len(payload)} bytes, "
            f"read back {len(written)} bytes with differing content"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

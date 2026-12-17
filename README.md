# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/xieerbtanm-ship-it/csv-dedupe-node-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/xieerbtanm-ship-it/csv-dedupe-node-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A text entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
`main.py` (Python standard library only) writes the exact entry text —
a short Node program, 639 characters — to `/output/entry.txt` as UTF-8
with a single trailing newline and mode `0644`, creating `/output` if
needed. The text length is validated against the 1–1000 character gate,
and the written file is read back and verified byte-for-byte.

## The embedded Node program

The entry text is a self-contained Node (ES module) program. It takes no
arguments and processes every `/input/<id>.in` file, writing the result
to `/output/<id>.out`:

- The header line is emitted once, unchanged.
- Exact duplicate data rows are removed, keeping the first occurrence
  and the original order (whole-line comparison via a `Set`).
- A single trailing empty line in the input is ignored.
- Every output line is newline-terminated.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

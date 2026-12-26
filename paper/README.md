# Programs of the paper

These are the programs of the paper, with the files they read and write. The Lean proofs are in the folder above and do not use them.

| Program | What it does | Named in | Time |
| --- | --- | --- | --- |
| `paper/compute.py` | Generate the paper's numerical evidence using exact integer arithmetic. | Section 4; Appendix B | 1 s |
| `paper/ouropen_emit.py` | Zero-dependency value emitter for standalone `compute.py` scripts. | not named in the text | used by `compute.py` |
| `paper/records/homology_check.py` | Compute the true homology of the order complex, in every dimension. | not named in the text | not run for this page |
| `paper/records/poset_check.py` | Build the actual posets of words and compare them with beta(T)(n - 1). | not named in the text | not run for this page |
| `paper/records/statement_a.py` | Test Statement A for every rank set T, by two exact routes. | not named in the text | not run for this page |
| `paper/records/statement_c.py` | Test Statement C's arithmetic, and compare constants with the records. | not named in the text | not run for this page |
| `paper/records/subword.py` | The objects of this page, built from their definitions, in exact arithmetic. | not named in the text | not run for this page; used by `records/homology_check.py`, `records/poset_check.py`, `records/statement_a.py`, `records/statement_c.py` |
| `paper/subword_math.py` | Exact integer model of the paper's objects, shared by compute.py and the figures. | Appendix B | used by `compute.py` |

## What rests on a program

The paper's list of its claims ties no statement to a program.

## How to run

Go to the folder of a program and start it there with `python3`. The programs with a time were run so, in a fresh copy without their recorded output. They ended without an error and gave the recorded text files here again byte for byte.
They need Python 3 and numpy.

A folder that the paper names is here inside `paper/`: `records/` is `paper/records/`.

The paper also names files that are not here. Not complete, or not here at all: `records/`.

## Copies with changes

Programs of which more than a comment is changed:

- `records/subword.py`: a copy; a working word in its opening note is put in plain words. SHA-256 of the original: `00b934a939f8bb2e423ebf07c1690341c6f245dcdcaa1d9f0a9ebb9fd3e6eaf0`; of this copy: `0161b74d663fb98886f9622e05a00098bf9d35533d1e21bbd08c389d64096a1e`.
- `records/statement_c.py`: a copy; its opening note names an earlier check in plain words. SHA-256 of the original: `33ad2bb5efced0db8fd6ababd1ad1ec53cbfa20693f9e566ee87b534882815b4`; of this copy: `35016046293d398c8b66f7e1e0a1dc779f8e6b58af1978ae76077aa2c2eef71b`.

## What was run again

On 25 December 2026, on a Mac, the four programs of `records/` ran in full from
this folder, `records/statement_a.py` as `python -B statement_a.py -b 11 -t 19`
and the other three without options. Each printed its record in `records/`
again; only the printed times differ.

These files belong to the edition 2026-12-13-v7 of the paper.

## Checksums

`SHA256SUMS` lists every file here; check with `shasum -a 256 -c SHA256SUMS`. These files are copies that differ from the originals the paper was built with:

- `numbers.json`: the name of the file format is neutral and notes of the build are left out. SHA-256 of the original: `01b1683024f0df36bb6aceef8cc171ddcc1d50446d04efcf7fab0fe986e7df8d`; of this copy: `f240418358a9185b4bb35f4579852e8c5d9c86a60a99ae122e477a629f5e0307`.
- `ouropen_emit.py`: internal names in comments and messages are neutral, and the output always goes beside the script. SHA-256 of the original: `5578a23615177f555320f150c94aa2c9e13c7e4a982bcbbb709a754b1b91abf1`; of this copy: `5ed4857b29129e76e61fdac0cadfffec920caf0bb12b533b98408cf656c1ee2f`.
- `trust-boundary.json`: internal keys are left out and files are named as they lie in this folder; the checksums inside it are those of the originals. SHA-256 of the original: `d13a22ec951cf0d7007b8b587783c3ad0da184e279d0b5b6fc9b30f3dfed8fd9`; of this copy: `44ee7d6c54682f2551b6c258fc27dd9235307a2d26b2eb0bf848ef55b43c54b0`.

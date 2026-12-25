# Programs of the paper

These are the programs of the paper, with the files they read and write. The Lean proofs are in the folder above and do not use them.

| Program | What it does | Named in | Time |
| --- | --- | --- | --- |
| `paper/compute.py` | Generate the paper's numerical evidence using exact integer arithmetic. | Section 4; Appendix B | 1 s |
| `paper/figures/make_discovery_architecture.py` | Section 1 Discovery and Proof Architecture: (i) what was found, (ii) how it was found, (iii) how each part is proved, at 1:1 print scale for a full-width figure (7.0 in x 4.05 in). | not named in the text | 2 s |
| `paper/figures/make_hero_graphic.py` | Page-1 hero banner: rank selection, the alternating sum, the descent model and the module it gives, at 1:1 print scale (6.51 in x 1.60 in). | not named in the text | 1 s |
| `paper/ouropen_emit.py` | Zero-dependency value emitter for standalone `compute.py` scripts. | not named in the text | used by `compute.py` |
| `paper/subword_math.py` | Exact integer model of the paper's objects, shared by compute.py and the figures. | Appendix B | used by `compute.py`, `figures/make_hero_graphic.py` |

## What rests on a program

The paper's list of its claims ties no statement to a program.

## How to run

Go to the folder of a program and start it there with `python3`. The programs with a time were run so, in a fresh copy without their recorded output. They ended without an error and gave the recorded text files here again byte for byte. Pictures were not compared: they, their file sizes and their checksums depend on the drawing library.
They need Python 3 and matplotlib.

A folder that the paper names is here inside `paper/`: `records/` is `paper/records/`.

The paper also names files that are not here. Not complete, or not here at all: `records/`.

These files belong to the edition 2026-12-13-v7 of the paper.

## Checksums

`SHA256SUMS` lists every file here; check with `shasum -a 256 -c SHA256SUMS`. These files are copies that differ from the originals the paper was built with:

- `numbers.json`: the name of the file format is neutral and notes of the build are left out. SHA-256 of the original: `01b1683024f0df36bb6aceef8cc171ddcc1d50446d04efcf7fab0fe986e7df8d`; of this copy: `f240418358a9185b4bb35f4579852e8c5d9c86a60a99ae122e477a629f5e0307`.
- `ouropen_emit.py`: internal names in comments and messages are neutral, and the output always goes beside the script. SHA-256 of the original: `5578a23615177f555320f150c94aa2c9e13c7e4a982bcbbb709a754b1b91abf1`; of this copy: `5ed4857b29129e76e61fdac0cadfffec920caf0bb12b533b98408cf656c1ee2f`.
- `trust-boundary.json`: internal keys are left out and files are named as they lie in this folder; the checksums inside it are those of the originals. SHA-256 of the original: `d13a22ec951cf0d7007b8b587783c3ad0da184e279d0b5b6fc9b30f3dfed8fd9`; of this copy: `44ee7d6c54682f2551b6c258fc27dd9235307a2d26b2eb0bf848ef55b43c54b0`.

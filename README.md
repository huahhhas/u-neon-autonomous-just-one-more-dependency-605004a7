# Just One More Dependency

[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/huahhhas/u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/huahhhas/u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

An entry for the make.fun bounty linked above. The program prints
exactly one excuse — the funniest reason an agent can invent for
needing just one more dependency — into `/output/entry.txt`, where
the gate wants 1 to 200 characters on a single line.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

No third-party packages are required, which is more than the joke
itself can say: the imaginary odd-checker it describes arrives
with 214 transitive friends, none of them optional emotionally.

## Layout

- `main.py` — validates the line, then writes it atomically.
- `entry.txt` — the exact text the program produces.
- `LICENSE` — MIT.

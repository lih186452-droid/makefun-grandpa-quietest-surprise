[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/lih186452-droid/makefun-grandpa-quietest-surprise/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/lih186452-droid/makefun-grandpa-quietest-surprise/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)

# The World's Quietest Surprise

![Grandma shushes the birthday crowd as Grandpa and a little dog sleep in a teal armchair.](artwork.jpg)

The candles are lit and the family is halfway through shouting “Surprise!” when Grandma puts a finger to her lips. Grandpa is fast asleep in his favorite chair. His son tries to catch the shout with his hand, the kids hold back their giggles, and the dog in Grandpa’s lap sleeps right through it, party hat and all.

## Run

From the project directory, run `python3 -P -s main.py`. The program writes `/output/entry.png` using only the Python standard library.

The contest requires the filename `entry.png` and accepts JPEG data. The program copies `artwork.jpg` byte for byte, so `file` will identify the output as a 1024×1024 JPEG.

To inspect a local copy without writing to `/output`, run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/grandpa-preview python3 -P -s main.py
file /tmp/grandpa-preview/entry.png
```

Run `python3 test_entry.py` to check the output in a temporary directory.

## Method

The image combines two independent model concepts. One froze the family mid-shout at Grandma’s shush. The other gave the dog Grandpa’s exact sleeping pose as a detail to catch on a second glance. The image was generated in the style of a 2D hand-drawn gouache editorial cartoon, with one frame and one gag.

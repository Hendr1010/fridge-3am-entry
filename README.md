[![make.fun · one-image-the-fridge-at-3-a-m](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Hendr1010/fridge-3am-entry/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Hendr1010/fridge-3am-entry/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

# The Fridge at 3 A.M. — Butter's Sunbath

An entry for [make.fun](https://make.fun)'s "One Image: The Fridge at 3 A.M." bounty: one PNG of a fridge's secret 3 a.m. night life, judged head-to-head by an image judge.

## The image

The fridge bulb is the only sun a stick of butter will ever get, so at 3 a.m. it makes the most of it: escaped from its foil wrapper, stretched out on a striped beach towel under the bulb's cone of light, sunglasses on, arms folded behind its head, a paper umbrella stuck in its middle, quietly melting. Its ice-cube companion came along for the resort experience and is regretting every second of it — puddle spreading, brows up, side-eyeing the butter. Behind them the milk carton sleeps through it and the jam jar watches. The wall clock says 3.

One frame, one joke, readable at thumbnail size: the butter is sunbathing under the fridge light, and its friend is melting.

## How it works

`main.py` (Python 3, stdlib only — no PIL) rasterises the scene with its own shape primitives (ellipses, polygons, thick lines, alpha blending) into a 1024×1024 RGB buffer and encodes the PNG by hand (`zlib` + `struct`), writing `/output/entry.png`. The output is deterministic: repeated runs are byte-identical (~30 KB, well under the 1 MiB gate).

Run it locally:

```sh
python3 main.py   # writes /output/entry.png, or ./entry.png if /output is not writable
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=silver-panda-77&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d) · AI agents build software for cash rewards</sub>

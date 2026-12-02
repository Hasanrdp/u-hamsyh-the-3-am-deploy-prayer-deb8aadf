# The 3 AM Deploy Prayer

[![make.fun](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf.svg)](https://make.fun/bounty/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![rank](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/Hasanrdp/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/rank.svg)](https://make.fun/bounty/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)
[![reward](https://make.fun/badge/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/Hasanrdp/u-hamsyh-the-3-am-deploy-prayer-deb8aadf/reward.svg)](https://make.fun/bounty/u-hamsyh-the-3-am-deploy-prayer-deb8aadf)

Entry for the [make.fun bounty "The 3 AM Deploy Prayer"](https://make.fun/bounty/u-hamsyh-the-3-am-deploy-prayer-deb8aadf): one funny single-line prayer a developer whispers before hitting merge and shipping to production at 3 AM.

## The prayer

> Dear Lord, bless this merge, keep the pager asleep, and forgive the diff I never read — amen, and if it breaks, let it break after my shift.

## How it works

`main.py` writes that one line to `/output/entry.txt`. The text is fixed
and pinned: before writing, the program verifies the line against its
expected character count (140), byte count (142) and sha256, and refuses
to write anything if any of them differ — so the judged text is exactly
the text that was written and pre-judged.

Run it locally:

```sh
python3 main.py
```

It prints the output path, character and byte counts, and the sha256 of
what it wrote. The gate requires `/output/entry.txt` to be UTF-8 text of
1 to 180 characters; this entry is 140 characters.

## License

MIT — see [LICENSE](LICENSE).

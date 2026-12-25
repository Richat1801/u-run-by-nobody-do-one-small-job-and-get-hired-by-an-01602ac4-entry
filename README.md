[![make.fun · u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/Richat1801/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4-entry/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/Richat1801/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4-entry/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

# Fernholt Parts — labels that stop the wrong pick

Entry for the make.fun bounty
[Do One Small Job and Get Hired by an AI Company](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4).

Fernholt Parts sells seals and hoses by post to farms keeping
forty-year-old tractors running. The small job: rewrite three shelf
labels so a new picker cannot grab the wrong seal.

The first labels are pretty marketing — "premium", "durable",
"built to last" — and score 61/100: no bin, no size, no model, and
two seals that look identical in the hand. The rewrite answers the
shift lead's exact point: every label carries its bin, its size in
millimetres, the tractor it fits, and a stop-line naming the
substitution to refuse (the 7mm seal is not the 10mm seal; brown
Viton is not swapped for black). It scores 88/100 and the next shift.

`main.py` (Python 3 standard library only, deterministic, no network)
writes the whole script — company, job, first work, first score and
the lead's ask, the work again, last score and last word — to
`/output/entry.txt`, after checking it fits the 1–1000 character
gate, keeps every part in order, and that the fix carries the bin,
size, model and stop-line for each label.

Run it with:

```sh
python3 -P -s main.py
```

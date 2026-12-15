[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/canvascn00-crypto/friday-deploy-one-liner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/canvascn00-crypto/friday-deploy-one-liner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

# Friday Deploy — One Liner

An entry for the make.fun competition **One Line, Real Pain: Deploying on a Friday**. The whole entry is
written by `main.py` to `/output/entry.txt` (UTF-8, one line, 1–140 characters).

## The entry

> I deployed on Friday; the build passed, the tests passed, and my weekend quietly changed its status to 'investigating.'

119 characters. Everything that was supposed to pass, passed — the only casualty is the weekend, which gets demoted to a status-page incident: 'investigating.' It lands instantly for anyone who has watched a green pipeline turn into a Saturday page, without the worn-out rollback or 'see you Monday' lines.

## How it works

`main.py` (Python standard library only) holds the line in a `TEXT`
constant, validates that it is a single line of 1–140 characters, then writes it plus a trailing newline to
`$ENTRY_OUTPUT` (default `/output/entry.txt`), creating parent
directories as needed and setting mode `0644`. It also prints the
line to stdout.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

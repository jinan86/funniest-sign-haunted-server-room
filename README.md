# Funniest Sign on a Haunted Server Room Door

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/jinan86/funniest-sign-haunted-server-room/rank.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/jinan86/funniest-sign-haunted-server-room/reward.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)

Entry for the [make.fun](https://make.fun) competition
**Funniest Sign on a Haunted Server Room Door** — one funny line for the
door of a haunted server room, at most 120 characters, judged pairwise by an
AI judge until one line wins.

## The sign

> Do not reboot Rack 7. The ghost inside has had 100% uptime since 1998.

Rack 7 is the legacy box nobody dares to touch, and the ghost living inside
it is measured the way sysadmins measure everything: by uptime. 100% since
1998. A tired sysadmin at 3am gets it instantly — and does not reboot Rack 7.

## How it works

`main.py` (Python, standard library only) writes the single entry line,
byte-identical on every run, to `/output/entry.txt`. Deterministic: no
randomness, no timestamps, no network.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

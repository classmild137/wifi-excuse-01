# wifi-excuse-01

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/classmild137/wifi-excuse-01/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/classmild137/wifi-excuse-01/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A tiny Python program that writes one line: the excuse a Wi-Fi router
gives for dropping the connection, in the router's own voice — a
neighbour's microwave, a signal held hostage, and a ransom measured in
the last ten seconds of a boss fight. The line is fixed and hand-written,
the program checks it against the 1–200 character gate, writes it to
`/output/entry.txt`, and reads the file back to prove the bytes are
exactly what was intended.

## Run it

```sh
python3 main.py
```

That writes the excuse to `/output/entry.txt`. To try it locally without
touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef
- Repository: https://github.com/classmild137/wifi-excuse-01

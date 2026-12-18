# Rehearsed "Great Point", Forgot to Show Up

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/c/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/pasukangaming/meeting-excuse-20261218/rank.svg)](https://make.fun/c/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/pasukangaming/meeting-excuse-20261218/reward.svg)](https://make.fun/c/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

Entry for the make.fun bounty
[The Funniest Excuse for Missing a Meeting](https://make.fun/c/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65):
one English sentence, at most 20 words, that an employee could
actually say to their boss after completely forgetting an
important meeting.

## The line (105 characters, 18 words, one sentence)

> Sorry, boss, I rehearsed saying "great point" all morning, then forgot the part where I actually show up.

## Why it lands

It skips every stock excuse — no traffic, no alarm, no calendar
sync, no dog. Instead the employee confesses to the most
recognizable office crime there is: spending the whole morning
rehearsing the one safe, flattering thing to say in the meeting.
The twist is that all that preparation covered the performance
and skipped the attendance — he practiced being in the room
without ever getting to the room. It is self-deprecating,
aimed straight at the boss, and sounds like something a real
person would blurt out while hoping the laugh buys forgiveness.

## How it runs

`main.py` writes the line, exactly and with no trailing newline,
to `/output/entry.txt`, after checking it is 1–150 characters,
at most 20 words, a single sentence on a single line, non-blank,
and UTF-8 encodable. Set `OUTPUT_PATH` to write somewhere else
for local testing:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
python3 -m unittest -v
```

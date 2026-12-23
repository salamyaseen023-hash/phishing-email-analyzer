# Phishing Email Analyzer

A beginner python checker program that checks if there is a phishing scam and gives a risk verdict

## What it checks

- **Pressure words**: for example words that include "urgent" and "act now" that pressure people
to act straight away without thinking
- **Unencrypted links**: links that start with `http` instead of `https` 
- **Number address links**: links that use an ip address instead of a website name
- **Fake sender**: an email that says it sent from microsoft but isnt actually sent from microsoft.com 

## How the score works

Each warning adds 1 to the score. Then after a verdict is given

|Score | Verdict |
|---|---|
| 0-1 | Low risk |
| 2-3 | Medium risk |
| 4+ | High risk |

## How to run it

1. Install Python 3 
2. Download this project
3. Open a terminal inside the project folder and run it

```
python analyzer.py
```

4. When asked, input an email file for example `samples/phishing1.txt`

## Sample Emails

- `samples/phishing1.txt`: a made up phishing email (should score High risk)
- `samples/safe1.txt`: a normal email (should score Low risk)

All sample emails are fake and are only used for testing

## Limitations

This is a beginner project, so it has limits. 

- It only checks for a few pressure words and they must match exactly
- The fake sender check only works for Microsoft
- It doesn't check attatchments
- It only reads plain text files , not real email files like `.eml`
- It's only been tested on 2 sample emails
- It follow simple rules, so it can ignore real phishing emails or it can flag normal emails

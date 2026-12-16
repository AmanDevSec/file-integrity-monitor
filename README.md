# File Integrity Monitor

Generate SHA-256 baselines of a local directory and detect added, modified or deleted files. Demonstrates hashing and basic endpoint integrity monitoring.

## Run locally

Requires Python 3.10 or newer; no third-party dependencies. From this repository directory:

```sh
python monitor.py baseline demo baseline.json
python monitor.py check demo baseline.json
python -m unittest discover -v
```

## Scope and limitations

Keep the baseline in a trusted location outside the monitored directory. This is an on-demand check, not real-time EDR, and it cannot defend against attackers who can alter the baseline. A change produces exit code 1.

## Learning notes

This is an AI-assisted educational starter project. Sample data is fictional. Review the source code, run the tests, and document your own improvements and observations before presenting it as portfolio work.

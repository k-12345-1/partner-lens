# Partner Lens

**[Open the working page](https://k-12345-1.github.io/partner-lens/)**

A partner sourcing tool for a medical billing automation company. It scores possible partners, tracks partner news, and turns the research into a weekly plan.

Built by Katie Robinson as an independent work sample for a Partnerships Growth Associate application at Candid Health. Not affiliated with or endorsed by Candid Health.

## What it does

- **Call list:** ranks organizations by customer match, reach, complement, way in, and timing. You can change the weights.
- **Signals:** shows dated partner news and trends by quarter since January 2025. Scores rise with new events and fade as news gets old.
- **Workspace:** daily tasks, a pipeline, partner materials, event checklists, and a scorecard.

## Files

| File | What it holds |
|---|---|
| `index.html` | The whole page: layout, styles, and code. No build step |
| `signals.json` | Dated events and organizations found by the scan |
| `tests/` | Browser tests, written with Playwright for Python |

## Run it

```
python3 -m http.server 8765
```

Then open http://127.0.0.1:8765. The page loads `signals.json`, so opening the file directly will not show the news. Export CSV appears only when the page runs as a Claude artifact.

The tests need Playwright and Google Chrome at `/usr/bin/google-chrome`. Start the server first, then run `python3 tests/signals_test.py`.

## About the data

- Facts come from public sources, and each record links to its source where one exists.
- Scores and ratings are the author's judgment, not Candid's criteria.
- Replies, meetings, materials, and anything marked Sample are invented. No organization has been contacted.
- Workspace changes save only in your own browser.

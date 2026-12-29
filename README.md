# Partner Lens

**[Open the working page](https://k-12345-1.github.io/partner-lens/)**

A pre-CRM commercial intelligence and decision-support tool for a medical billing automation company. It scores possible partners, tracks partner news, and turns the research into a weekly plan.

Built by Katie Robinson as an independent work sample for a Partnerships Growth Associate application at Candid Health. Not affiliated with or endorsed by Candid Health.

## What it does

- **Call list:** puts prospects in priority order. Each one has a contact, a partnership case, and five judgments, including competitive risk and confidence in the evidence.
- **Signals:** shows partner news from the sources it tracks. New events raise a prospect, and old news lowers it.
- **Briefs:** turns a finished case into a one-page partner brief. See the [MGMA example](briefs/Candid_x_MGMA_Benchmarking_Brief.pdf).
- **Workspace:** daily tasks, a pipeline, partner materials, event checklists, a scorecard, and team setup.

## Using it as a team

- Copy a link to any prospect and send it to a teammate.
- Add contacts, edit the partnership case, and set who owns what.
- Save the Workspace as a file so a teammate can load it. Live editing by several people would need a shared database or CRM.

## CRM-complementary intelligence workflow

The CRM is the system of record for actual contacts, emails, meetings and outcomes. This prototype sits upstream: the decision brief translates public market signals into recommended research actions, named contact hypotheses, risks and executive decisions. Open an account to review the case and attest duplicate, owner and risk checks against the real CRM. Reviewed CSV packets distinguish creating a new account from enriching an existing record. This is a vendor-neutral handoff for human review, not a direct integration. Hold blocks exports. Proposed monthly targets are illustrative hypotheses; actual performance belongs in the CRM. All workspace activity is local and simulated. The repo has no scheduled news scanner configured; the page reports the date of the available signal file.

## Files

| File | What it holds |
|---|---|
| `intelligence.js` | Additional sourced validation notes, risks, and proposed monthly targets |
| `index.html` | The whole page: layout, styles, and code. No build step |
| `signals.json` | Dated events and organizations found by the scan |
| `briefs/` | The MGMA brief as a PDF |
| `tests/` | Browser tests, written with Playwright for Python |

## Run it

```
python3 -m http.server 8765
```

Then open http://127.0.0.1:8765. The page loads `signals.json`, so opening the file directly will not show the news.

The tests need Playwright and Google Chrome at `/usr/bin/google-chrome`. Start the server first, then run `python3 tests/signals_test.py`.

## About the data

- Facts come from public sources, and each record links to its source where one exists.
- Scores and ratings are the author's judgment, not Candid's criteria.
- Contacts are business leaders named on public company, press, or conference pages. No private contact details are included.
- Briefs are concept drafts, not issued or approved by any company named in them.
- Replies, meetings, materials, and anything marked Sample are invented. No organization has been contacted.
- Workspace changes save only in your own browser.


New regression coverage: `CHROME_BIN=/path/to/chrome python3 tests/intelligence_test.py` exercises the decision memo, handoff gate, reviewed CSV, competitive-risk handling, existing brief and mobile layout.

# Partner Lens

**[Open the working page](https://k-12345-1.github.io/partner-lens/)**

A partner sourcing tool for a medical billing automation company. It scores possible partners, tracks partner news, and turns the research into a weekly plan.

Built by Katie Robinson as an independent work sample for a Partnerships Growth Associate application at Candid Health. Not affiliated with or endorsed by Candid Health.

## What it does

- **Call list:** puts prospects in priority order. Each one has a contact, a partnership case, and five judgments, including competitive risk and confidence in the facts.
- **Investors:** maps investors to the medical providers they back, with why now, what to offer, what to confirm first, a draft introduction request, and a status that carries into the Workspace.
- **Signals:** shows partner news from the sources it tracks. New events raise a prospect, and old news lowers it.
- **Briefs:** a one-page recommendation for the Head of Partnerships, plus a partner brief for each finished case. See the [MGMA example](briefs/Candid_x_MGMA_Benchmarking_Brief.pdf).
- **CRM check:** three checks must be done before a prospect moves to outreach or exports as reviewed.
- **Workspace:** daily tasks, a pipeline, partner materials, event checklists, a scorecard, and team setup.

## Using it as a team

- Copy a link to any prospect and send it to a teammate.
- Add contacts, edit the partnership case, and set who owns what.
- Save the Workspace as a file so a teammate can load it. Live editing by several people would need a shared database or CRM.

## Files

| File | What it holds |
|---|---|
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
- Check a source before acting on a record.
- Contacts are business leaders named on public company, press, or conference pages. No private contact details are included.
- Briefs are concept drafts, not issued or approved by any company named in them.
- Replies, meetings, materials, and anything marked Sample are invented. No organization has been contacted.
- Workspace changes save only in your own browser.

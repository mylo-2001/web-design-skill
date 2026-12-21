# Verifying a source

Load this before adding a source to the registry, before putting one into client work, and whenever a source
returns something surprising.

## Why this file exists

A skill whose value is "consult these sources" ships its sources the way another ships a command: they run
unattended, forever, and a broken one does not announce itself. The failure mode is specific and nasty — an
unreachable source returns *something*: an empty single-page-app shell, a 403, a bot-check page, a parked
domain, a login wall. The natural reading of an empty result is "nothing matched", which is a finding. So a dead
source does not look dead; it looks like an answer.

Measured on an unrelated skill elsewhere in this corpus: of eight plausible, carefully chosen sources written
down without being opened, **four were unusable** — two 403s, one bot-check, one empty app shell. Every one of
them read as correct on the page.

## The check

```bash
u=snapblocks.site                      # the host, no scheme
curl -sS -o /tmp/src.html -w '%{http_code} %{size_download} %{url_effective}\n' \
     -L --max-time 20 -A 'Mozilla/5.0 (compatible; source-check)' "https://$u/"
grep -oiE '<title[^>]*>[^<]*' /tmp/src.html | head -1
grep -oiE '<meta[^>]*name="description"[^>]*content="[^"]*"' /tmp/src.html | head -1
```

Read all four signals, not just the status code:

| Signal | What it tells you |
|---|---|
| status | 200 is necessary, not sufficient — a parked domain and a bot wall both return 200 |
| size | a few kB where you expected a catalogue means an empty app shell or an error page |
| final URL | a redirect off the host means the project moved, was acquired, or the domain lapsed |
| title + description | the only evidence that it is still the *same thing* and not a different product on the same domain |

**A `200` with the wrong title is a dead source.** Identity is the property under test; reachability is not.

## What was checked for the registry's entries

Each entry in `SKILL.md` was fetched with the command above and matched on **title and meta description** — that
is the basis for the one-line summary in the table, in the site's own words rather than mine. The following were
**not** checked and must be verified at adoption, per source:

- **the licence** of any component or template taken (per component in some libraries, not per site);
- **the price**, free tier, or account requirement;
- **whether the code still builds** against the project's React/Tailwind/shadcn versions;
- **accessibility** of anything copied — assume it needs work, and check keyboard, focus and reduced motion
  before it ships (`frontend-a11y`);
- the behaviour of anything behind a sign-up, which a `curl` never sees.

No version numbers, prices or quotas are recorded in the registry at all, because those go stale silently and an
agent will act on them. Read them live.

## Adding a source

1. Fetch it with the command above and read all four signals.
2. Write the entry in **the site's own words** (its title and description), not a guess about what it does.
3. State **what to take and what to leave** — an entry that does not say that invites a paste of someone else's
   visual style into the project.
4. Do **not** record prices, versions, quotas or counts. Point at the live page instead.
5. One line per entry. A registry that grows prose stops being scannable, which is its only job.

## Retiring a source

When a check fails, do not delete the entry silently — a reader who remembers it will otherwise go looking.
Move it to a short "retired" list with what the check returned, so the next person does not re-add it. A source
that fails because of *your* client (a bot wall that triggers on a data-centre IP) is a different case from a
source that is gone: say which, because the first one still works from a browser.

- **A bot check is not a dead site.** Some galleries (designspells.com, checked 2026-12-21) answer a plain `curl` with HTTP 429 from a hosting bot check while a browser loads them normally. When the one-line check fails with 403 or 429, open the page in a browser (Playwright) before marking the source dead.

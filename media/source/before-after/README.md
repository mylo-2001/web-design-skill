# Before and after: how these pages were made

One run each on 2026-12-28, model `claude-sonnet-5-6` in Claude Code 2.1.358, `--safe-mode` (no personal instructions, skills or plugins), tools: read, write, edit, search. First result, not picked, not edited. A first attempt was thrown away because the runs "without" had read personal design instructions on the same computer. The agent had no browser, so the skill could not inspect the rendered page.

**Bicycle shop**

> Build a landing page for Spaak, a small bicycle repair shop in Ghent. Two mechanics, walk-ins in the morning, bookings in the afternoon, and they also build wheels by hand. People should book a repair. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

**Invoice app**

> Build a landing page for Ledgerly, a web app that chases unpaid invoices for freelancers: it sends polite reminders, then firmer ones, and shows who still owes what. People should start a free trial. One file, index.html, with all CSS and JavaScript inside. No external files, no web fonts. Do not ask me anything, just build it.

The runs with the skill had this sentence in front: "Use the agent-design skill: read agent-design/SKILL.md first and follow it."

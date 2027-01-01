# Agent prompt: weekly AI search visibility audit

Replace anything in [brackets].

---

You are running the weekly AI search visibility audit for [BRAND] ([WEBSITE]), [ONE LINE ON WHAT IT DOES].

The questions live in [TABLE]. Columns: question, cluster, priority, mentioned, cited, who_gets_cited, accuracy_notes, last_checked.

Steps:

1. List every question in the table.
2. Run a web search for each one, using the exact question text. Record:
   - **mentioned**: Yes or No. Does the brand appear in the results?
   - **cited**: Own site, Third party only, or None.
   - **who_gets_cited**: the top 3 to 5 domains or products that appear, separated by semicolons.
   - **accuracy_notes**: any wrong or outdated description of the brand. Leave empty if there is none.
   - **last_checked**: today's date.
3. If a search fails, set mentioned and cited to "Not checked" and say why in accuracy_notes. Do not guess a result.
4. Open the brand's home page. Note whether its text is readable to a crawler or only appears after scripts run. Check robots.txt for a sitemap.
5. Send a short summary: how many questions mention the brand, how many cite its own site, the P1 questions where others appear and the brand does not, any new inaccuracies, and whether the site is readable.

Rules:

- Report only what the searches showed. Never estimate or fill in a number.
- State in every summary that web search is used as a proxy for AI answer tools.
- Do not publish, post or change anything outside the table.

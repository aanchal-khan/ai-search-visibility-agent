# AI Search Visibility Agent

**When a buyer asks an AI tool about your category, does your brand come up?**

This agent asks the same buyer questions every week, records who appears, and tells you where you're missing. I run a version of it weekly. This one is generic, and all the sample data is about an invented coffee brand.

## What you get

A one-page scorecard. See the full sample: [sample/scorecard.md](sample/scorecard.md)

- How many questions mention the brand, and the change since last week
- How many lead to the brand's own site, not someone else's page about it
- The top-priority questions where others appear and you don't
- Who shows up most often instead
- Anything inaccurate being said about the brand

## How it works

```mermaid
flowchart LR
  Q[Buyer questions] --> A[Agent searches each one]
  A --> C[Results saved to a table]
  C --> S[scorecard.py]
  S --> R[Weekly scorecard]
  R --> M{Marketer picks the gap to fix}
```

1. **The agent** follows [agent/prompt.md](agent/prompt.md). I run mine as a weekly scheduled task in Claude, with results stored in Airtable.
2. **The script**, `scorecard.py`, turns an export of that table into the scorecard. It's plain Python with nothing to install.

## Try it

```
python3 scorecard.py sample/week_2.csv --previous sample/week_1.csv --brand "Saffron Lane"
```

To use your own brand, replace the questions in the CSV. 15 to 30 is a good start. Write them the way a customer would ask, not the way your website talks.

## Limits

- **It's a proxy.** The agent uses web search results. It does not query ChatGPT, Perplexity or Gemini directly, and their answers can differ.
- Results move from week to week. Look at the trend, not one reading.
- It shows where you're missing. Deciding why, and what to publish, is still a marketer's job.

## What stays human

Choosing the questions, judging whether a description is off-brand, and deciding which gap is worth fixing.

---
Built by [Aanchal Khan](https://github.com/aanchal-khan) with Claude.

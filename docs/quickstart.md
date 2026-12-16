---
title: Outeredge Quickstart
description: Install Outeredge and start a session with /outeredge.
nav_order: 2
publish: true
---

# Quickstart

Find out what Outeredge covers, connect your client, and run your first session. The workflow skill is optional.

## What is Outeredge?

Outeredge connects your agents to market data, economic calendars, public finance data, and news and newsletter research through MCP.

Most market assistants fail in one of two ways: they either answer from stale prior knowledge, or they dump raw tool output without forming a view. Outeredge is designed around a different pattern: fetch the right layer of live data, interpret it in market structure terms, and decide what additional layer is worth pulling.

### The four data domains

All four are served by one MCP endpoint, `https://mcp.outeredge.sh/mcp`. Your account determines which tools you can use.

| Domain | What it covers |
|---|---|
| Market Data | Cross-asset futures snapshots, bundles, AMT, volatility, market texture, curve/STIR spreads, candles, futures options, correlations, and sandboxed cross-domain Python analysis. |
| Econ Data | Calendar events with actual/forecast/previous values, BLS/BEA history, economic-history catalog, and data-quality diagnostics. |
| Darth Feedor | Live squawks, rolling topic context, newsletter/media articles, article bullets, full article detail, article graph, progressive search, archive search, aggregation, and research docs. |
| PubFinance | Liquidity Composite Index, fiscal daily/weekly flows, Fed balance sheet/liquidity, reference rates, repo/RRP, Treasury operations, dealers, fails, TIC, debt, and freshness. |

### How Outeredge analysis should feel

A strong Outeredge answer is not a list of tool calls. It reads like a desk note:

1. **Headline** — what matters right now.
2. **Evidence** — the fresh tool outputs that support the claim.
3. **Structure** — whether price/auction/vol confirms or contradicts the headline.
4. **Liquidity and macro context** — whether the background impulse supports the move.
5. **Narrative** — whether live tape or newsletter research explains the catalyst.
6. **Next layer** — the one additional check that would improve confidence.

### Skill invocation

Load the Outeredge skill using your client’s skill picker or command. On clients that expose it as `/outeredge`, start a session with:

```text
/outeredge
```

Then ask your market question, or include the intent in the same command:

```text
/outeredge morning brief
/outeredge deep dive ZN
/outeredge what are newsletters saying about Treasury refunding?
```

### What Outeredge is not

- It is not a substitute for your own trading judgment.
- It is not guaranteed to have every data source updated at the same cadence.
- It should not treat newsletter archive results as current news without checking dates.
- It should not expose or print credentials or sign-in tokens.

### Next

Connect using the guide below, then try the first-session examples.

## Install

Follow [Connect a client](connect-a-client.md) for your client. The same guide is published in the [Outeredge docs](https://docs.outeredge.sh/docs/platform-clients). The workflow skill is optional.

## Run your first session

Start an Outeredge session by invoking the skill as a slash command. The slash command matters: write `/outeredge`, not a natural-language request to load the skill.

### Before you begin

- Outeredge is connected and its tools are visible in your client.
- You have signed in to Outeredge from your client.
- The `outeredge` skill is installed.

### Start prompt

```text
/outeredge
```

Your agent can use the Outeredge workflow skill to choose the next step.

You can also invoke the skill and task together:

```text
/outeredge give me a morning brief
/outeredge deep dive ZN
/outeredge what are newsletters saying about Treasury refunding?
```

### Recommended first workflows

| Goal | Prompt |
|---|---|
| Daily setup | `/outeredge morning brief` |
| Fast market read | `/outeredge what is moving across equities, rates, FX, and commodities?` |
| Single instrument | `/outeredge deep dive ZN` |
| Rates/Fed | `/outeredge what is the curve and STIR market pricing?` |
| Liquidity | `/outeredge what is liquidity doing today?` |
| Newsletters | `/outeredge what are newsletters saying about Treasury refunding?` |

### What good output looks like

Good Outeredge output is layered and selective. It should usually include:

- A one-paragraph desk summary.
- A short “evidence” section with fresh tool outputs.
- A “what changed” or “why it matters” section.
- A caveat if the result depends on stale, missing, or archive-ranked data.
- A suggested next layer only when it would materially improve the read.

It should not dump every returned field or open every article in full detail.

### If the first response is too generic

Ask it to pull the specific layer:

```text
Pull live market data first, then add liquidity context.
```

or:

```text
Use Darth Feedor article stubs first, then enrich only the top three IDs.
```

### Related

- [[workflows|Morning brief]]
- [[workflows|Instrument deep dive]]
- [[workflows|Newsletter and research workflow]]

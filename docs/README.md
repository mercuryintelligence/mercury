---
title: Outeredge Docs
description: Outeredge documentation landing page and navigation map.
nav_order: 1
publish: true
---

# Outeredge Docs

Outeredge connects your agents to market data, economic calendars, public finance data, and news and newsletter research through MCP.

These docs are intentionally compact: fewer pages, more substance per page. Start with setup, then use the workflow guide when you know the market question, the tool reference when you need exact tool names/parameters, and the concepts guide when you need to interpret returned market structure.

## Documentation map

| Page | Use it for |
|---|---|
| [Connect a client](connect-a-client.md) | Install or configure Outeredge for your client, and set up authentication. |
| [[quickstart|Quickstart]] | What Outeredge is, how to install it, and how to invoke `/outeredge`. |
| [[workflows|Workflows]] | Morning brief, market scan, instrument deep dive, rates/STIR, liquidity, newsletter research. |
| [[tool-reference|Tool reference]] | All MCP tools grouped by service, with source-backed descriptions, parameters, defaults, and guardrails. |
| [[concepts|Concepts]] | AMT, volatility regime, LCI/liquidity pillars, curve/STIR, newsletter retrieval model. |
| [[troubleshooting|Troubleshooting]] | MCP connection, sign-in, Desktop connector, stale/missing data. |

## Recommended first command

```text
/outeredge
```

You can include the task in the same invocation:

```text
/outeredge morning brief
/outeredge deep dive ZN
/outeredge what are newsletters saying about Treasury refunding?
```

## What Outeredge is best at

Outeredge is strongest when the answer needs more than one layer of market context:

1. **Regime** — what macro/market state are we in?
2. **Price** — what is actually moving?
3. **Structure** — is the auction accepting or rejecting the move?
4. **Volatility** — is the move orderly, compressed, or expanding?
5. **Liquidity** — are fiscal/Fed/plumbing conditions supportive or restrictive?
6. **Narrative** — does live news or newsletter research explain the move?


_Last verified against live MCP metadata: 2026-05-05._

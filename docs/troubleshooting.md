---
title: Outeredge Troubleshooting
description: Fix MCP connection, sign-in, Desktop connector, and stale-data issues.
nav_order: 6
publish: true
---

# Outeredge Troubleshooting

Use this page when Outeredge tools are missing, sign-in fails, the Claude Desktop connector does not connect, or data appears stale.

## MCP connection issues

Use this page when your client cannot see Outeredge tools or the server does not respond.

### Checks

1. Confirm one Outeredge server points at `https://mcp.outeredge.sh/mcp` (`claude mcp list` in Claude Code, `codex mcp list` in Codex, **Settings → Connectors** in Claude Desktop).
2. Restart the client after changing MCP config.
3. Confirm you are signed in: in Claude Code run `/mcp` and check the Outeredge server; in Claude Desktop the connector shows as connected.
4. If your account exposes a health check tool for that service, run it.

### Common causes

- Client was not restarted after install.
- Sign-in not completed, or the session expired.
- Project/user scope mismatch in Claude Code.

### Related

[[troubleshooting|Sign-in issues]]

## Sign-in issues

For a supported OAuth connection, your client opens the Outeredge sign-in in the browser. For other clients, follow the PAT example in [Connect a client](connect-a-client.md).

### Symptoms

- Tools are visible but calls fail with an authorization error.
- The client asks you to authenticate again.
- The browser sign-in completes but the client does not connect.

### Fixes

- Claude Code: run `/mcp`, select the Outeredge server, and choose **Authenticate** (or **Re-authenticate**).
- Codex: check that `codex mcp list` shows `outeredge`. For the documented PAT setup, make sure `OUTEREDGE_MCP_TOKEN` is available to the Codex process and the token has not expired or been revoked. Packaged OAuth is not yet qualified.
- Claude Code: if sign-in never returns to the terminal, close other apps that might hold local ports (for example a second sign-in in progress), then retry.
- Claude Code: if you added the server by hand and sign-in keeps failing, remove it and install the Outeredge plugin instead (`/plugin install outeredge@outeredge`).
- Claude Desktop: open **Settings → Connectors**, disconnect Outeredge, and connect again.
- Confirm your Outeredge account has access to Outeredge data.

> **Warning:** Never paste sign-in tokens into chat, docs, screenshots, or logs.

## Claude Desktop connector troubleshooting

Claude Desktop uses a remote custom connector. Outeredge’s hosted Claude connection is still being verified; the product’s connector menu alone does not establish access.

### Connector does not connect

- Confirm Claude Desktop is up to date.
- Check the address is exactly `https://mcp.outeredge.sh/mcp`.
- Remove the connector and add it again, then complete the browser sign-in.

### Tools do not appear

- Restart Claude Desktop.
- Confirm the connector is enabled for the chat (the tools menu in the message box).

The workflow skill is optional and does not grant access to data.

## Stale or missing data

Outeredge analysis should always be based on fresh tool calls. If data looks stale or unavailable, check freshness before interpreting the result.

### Checks

- Market data: run `health_check` and compare timestamps in tool output.
- PubFinance: run `get_data_freshness()`.
- Econ data: run `get_data_quality()`.
- Newsletters/articles: inspect `published_at`; archive search is relevance-ranked, not recency-ranked.

### Common pitfalls

- Treating earlier conversation data as live.
- Using newsletter archive hits as if they are current headlines.
- Ignoring holidays/weekends or source update schedules.

### Related

[[workflows|Newsletter and research workflow]]

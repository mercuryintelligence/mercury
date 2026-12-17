<!-- BEGIN: OUTEREDGE-CONNECTION-GUIDE -->

# Connect a client

Add Outeredge to your client at `https://mcp.outeredge.sh/mcp`. Your Outeredge account controls which services and tools you can use. Installing a plugin or skill does not grant access.

## Claude

For Claude Desktop, claude.ai, and Cowork, add a remote connector rather than editing Claude Desktop’s local MCP config file:

1. Open **Customize → Connectors → Add → Custom → Web** and enter `https://mcp.outeredge.sh/mcp`. Name the connector **Outeredge**.
2. Under **Sign-in method**, select **API key**, even if Claude detects OAuth. [Create a scoped Outeredge API key](#create-an-api-key).
3. Under **Send as**, select **Authorization: Bearer** and paste the key without the `Bearer` prefix. Click **Add**, then enable Outeredge under **Connectors** in your conversation.

A managed Claude workspace may require an administrator to add the connector first. The API key path does not require an OAuth client ID or secret. Hosted Claude OAuth is not a self-serve setup: the redirect URL alone does not register or authorize an OAuth client.

For an optional workflow skill, upload the Outeredge skill ZIP from [GitHub Releases](https://github.com/mercuryintelligence/mercury/releases) once it is published. You can connect without the skill.

[Claude’s connector guide](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) · [Claude’s skill guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Plugins

Plugins bundle the same Outeredge workflow skill for Claude Code and Codex. Both catalog and package IDs are `outeredge`.

## Claude Code

In Claude Code:

```text
/plugin install outeredge --marketplace mercuryintelligence/mercury
```

On earlier Claude Code versions, add the marketplace with `/plugin marketplace add mercuryintelligence/mercury`, then run `/plugin install outeredge@outeredge`.

Open `/mcp`, select **outeredge**, and authenticate with your approved Outeredge account. The plugin also installs the Outeredge workflow skill. To use MCP without the skill, use the manual connection example below instead of the plugin.

[Claude Code’s marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace) · [Claude Code’s MCP guide](https://code.claude.com/docs/en/mcp)

## Codex

From a terminal:

```sh
codex plugin marketplace add mercuryintelligence/mercury
codex plugin add outeredge@outeredge
```

The marketplace bundles the Outeredge workflow skill and points Codex at the Outeredge MCP endpoint. Packaged OAuth sign-in has not yet been qualified. For MCP without the plugin, [create a PAT](#create-an-api-key) instead: set `OUTEREDGE_MCP_TOKEN` in the Codex process environment and add this to your Codex `config.toml`:

```toml
[mcp_servers.outeredge]
url = "https://mcp.outeredge.sh/mcp"
bearer_token_env_var = "OUTEREDGE_MCP_TOKEN"
```

Use either the plugin or the manual connection, not both.

[Codex’s MCP guide](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

## ChatGPT

Outeredge’s hosted ChatGPT connection is being verified. Setup in Codex is separate and does not add Outeredge to a normal ChatGPT conversation. Use a client above for now.

[OpenAI’s custom MCP guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

## Other MCP clients

Use a client that supports **remote Streamable HTTP** and an `Authorization: Bearer` header.

### Create an API key

1. Open [API keys in your Outeredge account](https://accounts.outeredge.sh/account/api-keys). In **Products and API keys**, open **API keys** and select **Create key**.
2. Select only the products this client needs and choose an expiry. A key cannot grant access beyond your account’s entitlements.
3. Copy the personal access token (PAT) when it appears; it is shown only once. Store it in the client’s secret store or a supported environment variable. Never commit it to a config file.

Example `.mcp.json` for clients using this format:

```json
{
  "mcpServers": {
    "outeredge": {
      "type": "http",
      "url": "https://mcp.outeredge.sh/mcp",
      "headers": {
        "Authorization": "Bearer ${OUTEREDGE_MCP_TOKEN}"
      }
    }
  }
}
```

The filename, transport key, and variable syntax vary. See the [config examples in the demo repository](https://github.com/mercuryintelligence/mercury/tree/main/examples/mcp) and your client’s docs. OAuth is not interchangeable across clients: use it only where a client is registered and tested.

## Check the connection

If you have Market Data access, ask your client to use Outeredge to fetch three completed hourly candles for an active ZN futures contract, with the contract code and timestamps in UTC. Check that the client used an Outeredge tool. If the server connects but the tool is missing, check that the signed-in account or token has the required access.

[Troubleshooting](https://docs.outeredge.sh/docs/platform-troubleshooting)

<!-- END: OUTEREDGE-CONNECTION-GUIDE -->

## About this repository

The Outeredge plugin adds the remote server and a workflow skill for market data,
economic data, public finance, and Darth Feedor. The skill packages research
workflows and tool selection guidance; it carries no account credentials.

- `plugins/outeredge/`: Claude Code and Codex manifests and the canonical skill.
- `skills/outeredge.zip`: optional uploadable skill archive, rebuilt with `scripts/build-skill.sh`.
- `examples/mcp/`: configuration samples for other MCP clients.
- `docs/connect-a-client.md`: source for the connection guide above. Run
  `python3 scripts/sync-connection-guide.py` after editing it.
- [Release process](RELEASING.md) · [Changelog](CHANGELOG.md) · [Report a bug](https://github.com/mercuryintelligence/mercury/issues/new)

# Outeredge MCP examples

These are configuration examples based on each client's documented transport.
Merge the relevant entry into the client configuration rather than replacing
the entire file. No sample contains a credential. Never commit your PAT.

- [Claude Code](https://code.claude.com/docs/en/mcp) and [Pi](https://docs.pi.dev/latest/mcp): use `remote-http.mcp.json` as a reference. Pi uses `~/.pi/agent/mcp.json` or `.pi/mcp.json`.
- [Hermes](https://hermesagent.com/docs/user-guide/features/mcp): use the `hermes mcp add outeredge --url https://mcp.outeredge.sh/mcp` wizard or merge `hermes.yaml` into `~/.hermes/config.yaml`; store the token in the Hermes environment.
- [OpenClaw](https://docs.openclaw.ai/gateway/config-extensions): merge `openclaw.json` and set the token in the gateway environment. This example uses a shared gateway identity; use it only in personal deployments, not for multi-user access.
- [Antigravity](https://antigravity.google/docs/mcp/): merge `antigravity.json` into the native MCP config and set the header privately as documented by Antigravity. Do not copy the placeholder literally.
- [Gemini CLI](https://geminicli.com/docs/tools/mcp-server/): merge `gemini-cli.json` into Gemini's `settings.json`; `httpUrl` is the Streamable HTTP key.
- [Conductor](https://www.conductor.build/docs/guides/configure-mcp-servers): use **Settings → MCP** and add a remote HTTP server with the endpoint and a private Authorization header, or inherit the config from your existing Claude Code or Codex setup. Do not add both.
- [Grok Build](https://docs.grok.com/build/features/mcp-servers): use the [Terminal UI TOML](grok-build.toml) or [Agents Window JSON](grok-build.json) template and set `OUTEREDGE_MCP_TOKEN` in the client environment.
- [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration/): merge `vscode.mcp.json` into `.vscode/mcp.json`. VS Code prompts for the token.

An example is not a certification of a specific Outeredge client release.

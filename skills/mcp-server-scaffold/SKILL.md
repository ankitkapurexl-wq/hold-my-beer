---
name: mcp-server-scaffold
description: Generates an MCP server skeleton from a tool spec, with typed and validated tools, confirmation for writes and unit tests. Use when an agent needs safe access to a customer system or API through MCP.
license: MIT
argument-hint: "[path to tools spec]"
---

# MCP server scaffold

The Model Context Protocol (MCP) lets any compatible agent call a customer's systems through one well-defined server. The risky part is not the protocol; it is tools with vague inputs, too much access and no tests. This skill starts every server from a spec that forces those decisions.

## Inputs

The tool list from `engagement/agent-spec.md`, system details from `engagement/integrations.md`, and the trust boundaries from `engagement/threat-model.md`. Read `references/mcp-tool-design.md`.

## Steps

1. **Write the tool spec** as JSON, following `assets/tools-spec-example.json`. For each tool: name, description written for the model, `kind` (`read` or `write`), and parameters with type, description, and bounds (`max_length`, `enum`, `pattern` with an `example`, `minimum`, `maximum`, `required`).
2. **Generate the skeleton:**
   ```bash
   python3 scripts/scaffold_mcp.py engagement/tools-spec.json --out mcp-servers/<name>
   ```
   It writes:
   - `tools.py` – one function per tool with input validation and a clear place to call the customer's API
   - `server.py` – registers the tools with the official MCP Python SDK
   - `test_tools.py` – unit tests for the validation of every tool, runnable without the SDK
   - `README.md` and `pyproject.toml`
   Write tools get a required `confirm` parameter and refuse to run without `confirm=true`, so the agent host can show the person what will happen first.
3. **Fill in the API calls** in `tools.py` using the customer's approved HTTP client and authentication. Read credentials from environment variables or the customer's secret store; never put them in code or in the spec.
4. **Keep outputs small:** return IDs and the fields the model needs, paginate lists, and cap result sizes.
5. **Run the tests,** then add tests for the real API calls against a sandbox:
   ```bash
   cd mcp-servers/<name> && python3 -m unittest
   ```
6. **Register the server** with the agent host using the host's own configuration, scoped to the users and environments that need it.
7. Record the server, its tools and its owner in `engagement/integrations.md`.

## Rules

- One server per system or trust boundary. Do not mix read access to one system with write access to another in the same server.
- The server acts with the end user's permissions wherever the system supports it.
- Treat every string a tool returns as untrusted by the model host; do not return raw HTML or instructions from the source system.
- The generated code is a starting point; review it like any other code before it touches customer data.

## Done when

- [ ] The tool spec is written and reviewed with the system owner
- [ ] The skeleton is generated and its tests pass
- [ ] API calls are implemented with credentials from a secret store
- [ ] Write tools require confirmation and are covered by tests
- [ ] The server is registered only where it is needed

## Next

`red-team-run` against the tools; `observability-setup` to trace tool calls.

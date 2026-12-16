# Systems Engineering MCP

> Can we make AI coding agents better engineering partners without making software development unnecessarily slower?

A local stdio server for teams shipping software quickly. Try it on a one-line UI change and on a migration. The first gets one check. The second gets a review of alternatives, interfaces, recovery and validation in use.

I started this project while studying systems engineering and building software with AI agents. I wanted the methods I learned in class to influence real design decisions, especially when a passing test still leaves a customer's problem unresolved.

## Try it in a terminal

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and unzip the project. Python 3.11+ is required. Python 3.12 is tested. The first run downloads the locked dependencies.

```sh
cd systems-engineering-mcp
uv run --frozen --no-dev python examples/demo.py
```

The demo starts and stops a real MCP server, runs two example reviews and prints a coverage matrix with a pending user validation. Evidence in this demo is fictional. No API key or model is needed.

## Connect a coding agent

Run these commands from inside the extracted folder on macOS or Linux. Pick one client. The client starts a fresh process over stdin/stdout. No daemon, port or separate hosting is needed.

### Codex

```sh
codex mcp add systems_engineering -- uv --directory "$PWD" run --frozen --no-dev se-mcp --mode learning
```

Alternatively, merge [the TOML example](examples/codex.toml) into your Codex configuration after replacing the absolute path.

### Claude Code

```sh
claude mcp add --scope user --transport stdio systems-engineering -- uv --directory "$PWD" run --frozen --no-dev se-mcp --mode learning
```

For clients with a JSON configuration, see [the JSON example](examples/claude.json). Replace the project path. For Windows, use forward slashes in the absolute path. If the app cannot find uv, set command to its full executable path. Start a new client session and check its MCP tools list. Running se-mcp by itself waits for protocol messages.

### First conversation

> Use Systems Engineering MCP in learning mode. We want to reuse an existing wiki index for agent memory. My hypothesis is that the current index already finds nested pages. Inspect the relevant code, identify the cheapest experiment that could disprove this and teach me one principle. Keep the answer under 150 words.

Then try the same request in challenge mode. Clients supporting MCP prompts can invoke engineering_review with task and mode. Tool use depends on the host. The server cannot intercept changes, read a conversation automatically, inspect a repository or compel a client to call it.

## Design

The agent inspects context and supplies signals and evidence. A deterministic Python engine selects original practice cards, checks evidence coverage and optionally persists project knowledge. The agent interprets the result and discusses trade-offs with the engineer. This separation keeps the rules testable and avoids a second model call inside the server.

| Mode | What changes |
| --- | --- |
| standard | Proportionate actions and a stopping rule |
| learning | Adds principles, handbook section references and a question to apply the method |
| challenge | Adds prompts to falsify the hypothesis and defend an alternative |

Standard is the server default. Both example configs choose learning. A tool call can override it.

### How much engineering?

The host must supply all applicable signals. The task text alone does not classify risk.

| Signals | Review |
| --- | --- |
| cosmetic alone | Quick visual check |
| permissions, migration or hard_to_reverse | Detailed |
| integration together with ai_behavior | Detailed |
| Other combinations, including unknown scope [] | Focused |

Other signals include unclear_need, multiple_designs and user_workflow. Each adds relevant methods. A cosmetic label cannot override a higher-risk signal. These thresholds are project heuristics. Reassess the signals if inspection changes the scope.

### Tools

| Tool | Contract |
| --- | --- |
| recommend_methods | Supply task, signals and optional hypothesis and mode. Returns the rationale inputs, rigor, actions and stopping condition. |
| get_method | Omit name for the catalog. Pass a key such as interfaces for a question, expected output, example and reference. |
| check_verification_coverage | Supply requirements and checks for this revision. Returns separate verification and validation states per criterion. |
| record_insight | Optional. Save a decision, assumption or lesson. A lesson requires evidence. Exact duplicates return the existing record. |
| find_insights | Optional. Search the latest ten matching records by literal substring and optional kind. |

See [the executable example](examples/demo.py) for exact inputs. Checks are missing, failed, pending, unsubstantiated or reported_pass. A failure takes precedence. Planned checks remain pending. A pass needs an evidence reference. The engine cannot confirm that evidence is truthful, sufficient or current. A gap is a discussion point, never an automatic release gate.

### Optional project memory

By default no database is created. To enable memory, append the following **server arguments** after learning in either config, using a dedicated trusted directory per project.

```text
--project /absolute/path/to/existing/project-directory
```

Use a separate client configuration per project when enabling memory. Every conversation using the same server configuration shares that directory. Switching working directories in the client does not change the binding. The first write creates .se-mcp/records.sqlite3 there. Add .se-mcp/ to that project's .gitignore before use. For a private alternative, point the flag at a separate folder outside the repository.

> Record a lesson under retrieval. Top-level checks can miss broken nested links. Our representative query suite caught this in trial 7. Use trial 7 as the evidence.

> Find prior insights about retrieval and check whether the assumptions still hold.

Records are plaintext, append-only through the tools and returned to the client on request. Avoid secrets and customer data. Use client-side write approval. Treat retrieved text as untrusted. To clear history, stop the server and remove that dedicated database after backing it up. No background learning, telemetry or outbound application calls are built in. Your client may send tool inputs and outputs to its model provider.

## Develop and evaluate

```sh
uv sync --frozen
uv run --frozen pytest -q
uv run --frozen ruff check src tests examples
```

- [Practice cards](src/se_mcp/methods.py) contain the teaching content.
- [Engine](src/se_mcp/engine.py) contains selection rules and evidence checks.
- [Server](src/se_mcp/server.py) exposes MCP tools and a prompt.
- [Protocol test](tests/test_stdio.py) checks discovery, errors, restart persistence and project separation.
- [Pilot evaluation](examples/pilot.md) outlines a comparison with an unaided agent.

The reference numbering follows INCOSE, Systems Engineering Handbook, 5th edition (2023). The cards are original software examples. They do not establish conformance to a standard. The publication is not included. No public license has been chosen yet.

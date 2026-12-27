#### Teams and enterprises

# Logging and audit

Grok Bot keeps two records: the audit log shows what people change, and
**Action Recording** shows what Bots do. This page lists the events in each,
what they leave out, and the alerts worth setting up.

## Audit log and action recording

| Aspect | Audit log | Action Recording |
| --- | --- | --- |
| What it records | Changes people make: settings, access, Bots, routines, connectors, and computers | What Bots do: tool calls, approvals, commands, page visits, and messages sent |
| How to turn it on | Always on, for every team | Off by default. On Enterprise plans, turn on **Action Recording** on the Grok Bot page |
| Where to read it | Enterprise only: the Audit Log page in the dashboard, a CSV export, or your SIEM | Enterprise only: your own collector, through **OpenTelemetry Export** |
| What it leaves out | Prompts, Bot output, and credentials | Tool arguments and results, file paths, message bodies, and credentials |

## Audit log

The audit log is available on Enterprise plans. Each event records the time. It
also names the actor, the client IP, and the application, when the request
carried them. Filter **Application** to **Grok Bot** to see only Grok Bot rows.
When a Bot acts during its owner's turn, the actor shows as `Bot:` followed by
the owner's email. When no actor was identified, Grok Bot events show `System`.
To stream the log to your SIEM, contact `hi@cursor.com`.

The tables below list the Grok Bot events. For each event's fields, see
[Compliance and monitoring](/build/agents-window/enterprise/compliance-and-monitoring).

### Access and settings

| Event | When it fires |
| --- | --- |
| `sand_onboarding` | Grok Bot is turned on or off for the team |
| `grok_bot_access_changed` | Group access switches between all members and chosen groups, or the group list changes |
| `team_settings` | A team setting changes. [**Network Controls**](/grok-bot/security/network-and-connectivity#network-access) changes use the setting names `sand_network_egress_mode`, `sand_network_allowlist`, `sand_network_locked`, and `sand_network_apply_allowlist_to_mcp`. Other Grok Bot settings, such as **Enforce Auto-review**, **Allow Sudo**, and **Action Recording**, are recorded under `team_admin_settings` with the values before and after |
| `grok_bot_group_settings` | A group's Grok Bot settings change, including **Don't enforce** for this group |
| `grok_bot_group_resource` | A **Group Rule** is created, updated, or deleted, or a **Group Setup Script** is saved or deleted |
| `grok_bot_team_setup_manifest` | [**Team Setup Scripts**](/grok-bot/security/bot-computers#team-setup-scripts) are saved or deleted |
| `sand_trusted_ca_certificates` | The extra [trusted certificate authorities](/grok-bot/security/bot-computers#trusted-ca-certificates) for Bot computers change |
| `grok_bot_user_settings` | A member changes their own Auto-review mode or rules, links or unlinks a phone, or turns **Route traffic through this computer** on or off. The desktop app reports that last change, so it's marked `client` |

### Connectors and accounts

| Event | When it fires |
| --- | --- |
| `team_marketplace` | An admin changes the Team Marketplace, which holds your connector policy |
| `mcp_server_config` | A member or admin adds, changes, or removes an MCP server |
| `mcp_authentication` | A member signs in to a connector, disconnects from it, or removes an account |
| `slack_account_link` | A member links or relinks their Slack account |
| `grok_bot_delegated_credential` | A Manager shares their own connector login on a Team Bot, so people without a login can use it through the Bot, or the login is removed |

### Bots and routines

| Event | When it fires |
| --- | --- |
| `grok_bot_created` | A Bot is created |
| `grok_bot_lifecycle` | A Bot's profile, visibility, or primary status changes, it is published to or unpublished from the team, or it is deleted |
| `grok_bot_skill` | A skill is added to, updated on, or removed from a Bot on the team (both Team Bots and members' personal Bots) |
| `grok_bot_resource` | A Bot template, room, or setup file (`setup_file`) is created, published, or deleted, or its visibility or membership changes. Also a Bot's secret saved or deleted (its name, never its value), and a file uploaded to a Bot |
| `grok_bot_sharing` | A Team Bot's access list changes, or the Slack channels and workspaces it's shared in change |
| `grok_bot_app` | A Bot's own Slack or Microsoft Teams app is installed, updated, removed, or waits for an admin's approval |
| `grok_bot_routine` | A routine is created, updated, turned on or off, or deleted. Rows include the routine's schedules before and after |
| `grok_bot_transfer` | A Team Bot moves to another team in the organization. Both teams get a row |
| `grok_bot_bulk_transfer` | A request that moved several Team Bots completes |
| `grok_bot_off_team_owner_action` | A Team Bot's owner who isn't on the Bot's team deletes it or moves it to another team |

### Computers

| Event | When it fires |
| --- | --- |
| `grok_bot_vm` | A member's computer is reset, recreated, upgraded, or stopped. When an admin acted, the row names the member |
| `grok_bot_vm_bulk` | A bulk recreate, terminate, delete, or **Delete All Grok Bot Data** operation completes |
| `grok_bot_machine` | A member registers, renames, or removes a local computer for local execution |

### Inference hooks

| Event | When it fires |
| --- | --- |
| `inference_hooks_config_updated` | An admin changes inference hook settings, or the circuit breaker resets |
| `inference_hooks_signing_secret_generated` | The signing secret is created or rotated |
| `inference_hooks_request_denied` | Your server denied a model request, including in **Shadow mode** |
| `inference_hooks_request_failed_open` | A request went ahead without a verdict |
| `inference_hooks_request_failed_closed` | A check failed in **Block mode**, so the request was blocked |
| `inference_hooks_circuit_breaker_tripped` | Repeated failures tripped the circuit breaker, so SpaceXSI stopped sending checks |

Learn more about [inference hooks](/grok-bot/inference-hooks).

### Voice calls and retention

| Event | When it fires |
| --- | --- |
| `grok_bot_voice_call` | A voice call gets a credential, starts, or ends |
| `retention_policy_changed` | An admin turns a [retention period](/grok-bot/security/data-and-privacy#retention) for Bots, computers, or messages on or off, or changes it |
| `retention_notice_sent` | A Bot's owner is warned that retention will delete it |
| `retention_deleted` | Retention deletes a Bot, a computer, or messages |

## Action recording

On Enterprise plans, an admin turns on **Action Recording** from the Grok Bot
page. It is off by default, and **Privacy Mode (Legacy)** forces it off. Events
don't appear on the Audit Log page.

To receive them, set up **OpenTelemetry Export** under **Team Settings**. Each
event arrives in your collector as a log in the `grok_bot_agent_actions`
family, tagged `cursor.surface=grok_bot`. SpaceXSI also keeps the events in an
internal store for 90 days.

| Event | What it records |
| --- | --- |
| `cursor.grok_bot.tool_result` | Every built-in tool call and how it ended |
| `cursor.grok_bot.tool_decision` | Who allowed or refused a tool call: the member, Auto-review, a hook, or no check |
| `cursor.grok_bot.mcp_tool_call` | A connector call: the server, the tool, the result, and the duration |
| `cursor.grok_bot.shell_command` | A shell command, with secrets scrubbed, its exit code, and duration |
| `cursor.grok_bot.browser_navigation` | A page the Bot's browser opened |
| `cursor.grok_bot.browser_download` | A file downloaded in the Bot's browser |
| `cursor.grok_bot.computer_use_session` | A computer use session: action and screenshot counts, and duration |
| `cursor.grok_bot.file_transfer` | A file moved between the Bot's computer and a member's machine or cloud account |
| `cursor.grok_bot.message_delivery` | A message a Bot sent, the kind of destination, and whether it arrived |
| `cursor.grok_bot.routine_run` | A finished routine run: trigger, outcome, and duration |
| `cursor.grok_bot.guardrail` | A loop detected, a site blocking the Bot, an approval ask and its wait, or an inference hook refusing a turn |
| `cursor.grok_bot.delegation` | Work a Bot handed to a subagent or Cloud Agent, and the result |
| `cursor.grok_bot.voice_call` | A voice call started, ended, or asked the Bot for a tool |
| `cursor.skill.activated` | A skill the Bot read |

Action Recording events carry metadata, not content. Tool arguments and
results, file paths and names, message bodies and recipients, and credentials
are never on them; to send content, see
[Conversation content](#conversation-content). Shell command text is included,
secret-scrubbed and capped at 8 KiB.

Browser URLs keep the scheme, host, and path, plus the page title. They drop
query strings, fragments, and credentials, and a token in the path is redacted.
Some site actions record only the hostname.

### How much to trust each event

Each event says where it came from in `cursor.grok_bot.provenance`:

* **server:** SpaceXSI servers observed it, so a Bot can't leave it out.
  Connector calls that SpaceXSI servers run, routine runs, and voice calls are
  server events.
* **client:** The Grok Bot runtime reported it. Treat these as best effort,
  since a tampered computer could leave events out or add false ones.

### Joining events

* **The Bot:** `cursor.conversation.id`
* **One turn, including its model requests:** `cursor.grok_bot.turn.id`
* **Every row one tool call produced:** `cursor.grok_bot.tool_call.id`
* **An approval ask, the wait, and the answer:** `cursor.grok_bot.decision.id`

Sort a turn's events by `cursor.grok_bot.event.sequence`, not by timestamp.
Learn more about joining events in
[OpenTelemetry Export](/build/agents-window/enterprise/opentelemetry-export).

## Conversation content

On Enterprise plans, **OpenTelemetry Export** can also send what members and
Bots said. It is off by default, and a team on **Privacy Mode (Legacy)** can't
turn it on. To turn it on, opt in for the team, then turn on **Conversation
content** on the destination. **Tool I/O** is a third toggle. On Grok Bot, it
covers hosted MCP calls only, not MCP servers on the computer or built-in
tools.

| Event | What it records |
| --- | --- |
| `cursor.conversation.user_message` | A member's message, secret-scrubbed, up to 32 KiB |
| `cursor.conversation.assistant_message` | A Bot reply, secret-scrubbed, up to 32 KiB |
| `cursor.conversation.tool_io` | The arguments or the result of a connector call, secret-scrubbed, up to 8 KiB per side |

Turning these on writes `customer_telemetry_content_opt_in` and
`customer_telemetry_destination` events to the audit log.

## Suggested alerts

Set these up in your SIEM or collector:

* **Network Controls loosened:** `team_settings` where
  `sand_network_egress_mode` or `sand_network_locked` changes.
* **Grok Bot settings changed:** `team_settings` where the setting is
  `team_admin_settings`. Compare the values before and after for changes such
  as Allow Sudo turned on or Action Recording turned off.
* **Enforcement lifted for a group:** `grok_bot_group_settings`.
* **Access widened:** `grok_bot_access_changed` where the new mode is all
  members.
* **Team Bot shared more widely:** `grok_bot_sharing` where a change adds an
  `other_team`, `organization`, or `slack_workspace` principal.
* **Inference hooks not checking:** `inference_hooks_request_failed_open` and
  `inference_hooks_circuit_breaker_tripped`.
* **Content blocked:** `inference_hooks_request_denied`, or
  `cursor.grok_bot.guardrail` with the kind `inference_hook`.
* **Team Bots leaving the team:** `grok_bot_off_team_owner_action` and
  `grok_bot_transfer`.
* **Bulk deletion:** `grok_bot_vm_bulk`.
* **Repeated refusals:** A spike in `cursor.grok_bot.tool_decision` rows with
  the outcome `denied`.

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Approvals and auto-review](/grok-bot/security/approvals-and-auto-review) for
  how approvals and Auto-review decide.
* [Recommended configuration](/grok-bot/security/recommended-configuration) for
  turning on monitoring before rollout.
* [Compliance and monitoring](/build/agents-window/enterprise/compliance-and-monitoring)
  for audit log fields and streaming.
* [OpenTelemetry Export](/build/agents-window/enterprise/opentelemetry-export)
  for collector setup, and the
  [Wire Reference](/build/agents-window/enterprise/opentelemetry-export/wire)
  for every attribute.
* [Inference hooks](/grok-bot/inference-hooks) for hook setup, modes, and audit
  events.

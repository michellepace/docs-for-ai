#### Teams and enterprises

# Security overview

This page explains how Grok Bot is built and secured. It is for security teams
and admins deciding how to roll Grok Bot out. It covers the risks of an agent
that acts on people's behalf, how Grok Bot is designed around them, and what
you control.

## The security model in brief

* **Isolation:** Every member gets a separate cloud computer in its own
  isolated virtual machine.
* **Inherited access:** A Bot has no accounts of its own except an email
  address. It works through the connectors and logins its user grants; the
  model never sees passwords or tokens.
* **Limits that don't depend on the LLM:** Because an AI model can be misled,
  the platform enforces isolation,
  [network rules](/grok-bot/security/network-and-connectivity#network-access),
  [connector policies](/grok-bot/security/network-and-connectivity#connector-policy),
  and [inference hooks](/grok-bot/inference-hooks) directly.
  [Auto-review](/grok-bot/security/approvals-and-auto-review#auto-review) and
  [approvals](/grok-bot/security/approvals-and-auto-review#approvals) add
  review and human judgment on top.
* **Admin control:** Admins decide which connectors Bots can reach and which
  actions need approval on all plans, and who uses Grok Bot and which network
  destinations Bots can reach on Enterprise plans.
* **Recorded activity:** On Enterprise plans, the
  [audit log](/grok-bot/security/logging-and-audit#audit-log) records admin
  changes, and
  [**Action Recording**](/grok-bot/security/logging-and-audit#action-recording)
  can send Bot actions to your collector.
* **Data in the US:** Bot computers run in the US. With
  [US-only data residency](/grok-bot/security/data-and-privacy#data-residency),
  inference, processing, and storage stay in the US. Data isn't used for
  training with
  [**Privacy Mode**](/grok-bot/security/data-and-privacy#training-and-privacy-mode)
  on.

## How Grok Bot works

Grok Bot gives each member AI agents, called Bots, for everyday work in the
SpaceXSI cloud across four trust boundaries:

* **The user's device:** Where users chat with Bots and approve actions. Admins
  can disable
  [local files, apps, and shell execution](/grok-bot/security/approvals-and-auto-review#local-execution).
* **SpaceXSI servers:** Run the agent, call connectors, and store
  conversations, uploaded files, memories, routines, and connector tokens.
* **The Bot's computer:** A dedicated microVM per user for browser use, shell
  commands, and files.
  [**Network Controls**](/grok-bot/security/network-and-connectivity#network-access)
  govern its egress.
* **Outside services:** Model providers under zero data retention, allowed
  connector MCP servers, and websites under your network policy.

[Routines](/grok-bot/skills-routines-and-automations#create-a-routine) run from
SpaceXSI servers on a schedule or event with no device involved. Idle computers
hibernate and wake on the next tool call.

## Isolation

Each member gets their own cloud computer, and the agent harness runs outside
that computer.

* **One computer per user:** Each member gets a dedicated Firecracker microVM
  with durable storage for browser use, shell commands, and files. One member
  can't reach another's computer. [Team Bots](/grok-bot/team-bots) in Slack
  channels and group chats run on one shared computer.
* **Separate agent harness:** The agent harness runs on SpaceXSI servers with a
  separate store for conversations, memories, routines, and uploaded files.
* **SpaceXSI-hosted, in the US:** The agent harness and Bot computers run in
  the United States. Enterprise admins can install security tools on every
  computer with
  [**Team Setup Scripts**](/grok-bot/security/bot-computers#team-setup-scripts).
  On-premises deployment and custom images aren't supported.

See [Bot computers](/grok-bot/security/bot-computers) for customization details.

## Identity and access

A Bot inherits the user's permissions when working in applications. Everything
it does runs through an account a member connected, under the sign-in and
connector policies you manage. A personal Bot can't reach anything its owner
can't.

* **Sign-in:** Members sign in with their Cursor account, so your
  [SSO](/grok-bot/identity-and-access) applies, and Enterprise teams can
  provision users with [SCIM](/grok-bot/identity-and-access). On Enterprise
  plans, Grok Bot is off until an admin turns it on for the whole team or for
  chosen groups. On the Teams plan, every user has access to Grok Bot by
  default and you can't disable it.
* **Connectors:** Bots work in apps such as Gmail and GitHub through
  connectors, which are [MCP servers](/grok-bot/mcp). Members can add only the
  [connectors your team allows](/grok-bot/security/network-and-connectivity#connector-policy),
  and you can limit each one to read-only tools. Bots call them from SpaceXSI
  servers, and the OAuth tokens never reach the Bot or its computer.
* **Credentials:** When a Bot needs to sign in, Grok Bot fills in a login from
  [Vault](/grok-bot/vault),
  [1Password](/grok-bot/computer-and-apps#connect-1password), or a
  [Secure Form](/grok-bot/vault#secure-forms) by reference. The model sees
  which logins are saved, never the values. API keys and tokens go in
  [secret cards](/grok-bot/vault#api-keys-and-other-secrets), which keep the
  value out of the conversation. Single sign-on and passkeys go back to the
  member.

[Team Bots](/grok-bot/team-bots) are the exception: they can be shared with
teammates. What a Team Bot can access depends on where it is used:

* **In a teammate's own chat:** The teammate's own accounts (with their
  permission), plus connectors and secrets the owner or a Manager added.
* **In Slack channels and group chats:** Only the connectors and secrets the
  owner or a Manager added, running on one shared computer.

[Vault](/grok-bot/vault) isn't available on Team Bots. A Team Bot can give
teammates access to connectors they couldn't use on their own, so admins
control who can use each connector.

## Actions and approvals

Bots can make tool calls via MCP servers, run shell commands, and browse the
web. **Auto-review**, a separate model, checks risky actions before they run,
and some need a person to approve them. Members can turn **Auto-review** off
unless an Enterprise admin enforces it.

* **Auto-review:** A second model checks risky actions before they run,
  including shell commands, connector calls, computer use, routine changes, and
  starting Cloud Agents. It lets an action through, asks the user, or blocks
  it.
* **Approvals:** When an action needs human approval, the user sees what the
  Bot wants to do and with which inputs, and allows or denies it.
* **Rules:** **Ask first** and **Allow automatically** rules guide where
  **Auto-review** stops for human approval. On Enterprise plans, admins can set
  team rules and enforce **Auto-review**.
* **Unattended work:**
  [Routines](/grok-bot/skills-routines-and-automations#create-a-routine) can
  trigger Bots with no one present. Enforcing **Auto-review** keeps their
  actions checked. Email a Bot writes on its own waits as a draft for the user
  to send.
* **Members' own machines:** By default, a Bot asks before each command it runs
  on a user's laptop, and admins can turn
  [local execution](/grok-bot/security/approvals-and-auto-review#local-execution)
  off for the team.

Learn more in [Approvals and auto-review](/grok-bot/security/approvals-and-auto-review).

## Network and data exfiltration

Data can leave a Bot's computer in more ways than the browser: connectors,
email, shared [Pages](/grok-bot/pages), and Cloud Agents a Bot starts. Each
path has its own setting, so you can close the ones your team doesn't need.

* **Internet access:** Computers can reach any destination by default. On
  Enterprise plans,
  [**Network Controls**](/grok-bot/security/network-and-connectivity#network-access)
  restrict them to an allowlist admins set.
* **Connectors:** Bots call MCP servers through connectors from SpaceXSI
  servers, not from the user's local computer.
* **Egress addresses:** Bot computers and connectors use static IP ranges.
  Dedicated IP addresses are available on request through your account team.
* **Model requests:** With **Privacy Mode** on, providers retain no prompts or
  outputs, except content flagged by abuse checks. With **Enforce Verdicts** on
  (Enterprise), [inference hooks](/grok-bot/inference-hooks) send each covered
  Grok Bot request to your security server. In **Allow** or **Block** mode,
  your server can block it before the model sees it; **Shadow** mode only
  records the verdict.
* **Private systems:** Grok Bot doesn't open a path into your network. On
  Enterprise plans, to reach
  [internal services](/grok-bot/private-networks), install your own networking
  client, such as Tailscale, on every computer with
  [**Team Setup Scripts**](/grok-bot/security/bot-computers#team-setup-scripts).

Learn more about each path in
[Network and connectivity](/grok-bot/security/network-and-connectivity).

## Data and privacy

* **Storage:** Conversations, memory, Bots, and routines are stored on SpaceXSI
  servers in the US. Each member's files and browser sessions live on their
  computer's encrypted disk. Bot computers run in the US. With
  [US-only data residency](/grok-bot/security/data-and-privacy#data-residency),
  which your account team turns on, inference, processing, and storage stay in
  the US too.
* **Model providers:** Requests go to first-party SpaceXSI models or a provider
  on the [sub-processor list](https://trust.cursor.com/subprocessors), under
  zero data retention agreements. Your team's model allowlist doesn't apply to
  Grok Bot.
* **Training:** With
  [**Privacy Mode**](/grok-bot/security/data-and-privacy#training-and-privacy-mode)
  on, Grok Bot data isn't used for training.
* **Encryption:** Data is encrypted in transit and at rest. On Enterprise
  plans, customer-managed keys are available through your account team.
* **Retention and deletion:** On Enterprise plans, admins can set
  [retention periods](/grok-bot/security/data-and-privacy#retention) for Bots,
  computers, and messages, and delete a member's Grok Bot data from the
  dashboard. Each retention period stays off until an admin turns it on. Where
  organization cleanup is on, removing a member from the organization deletes
  their Grok Bot data 48 hours later, unless they are on legal hold.

Learn more about what is stored, where it goes, and how retention and deletion
work in [Data and privacy](/grok-bot/security/data-and-privacy).

## Visibility and audit

Security teams need two records: what admins changed, and what Bots did.

* **Audit logs:** On Enterprise plans, the audit log records admin, security,
  and Grok Bot events, such as Bot creation, access changes, and routine
  changes. Contact `hi@cursor.com` to stream it to your SIEM.
* **Action Recording:** On Enterprise plans, record Bot tool calls, shell
  commands, page visits, and approval decisions, and send them to your
  collector via
  [**OpenTelemetry Export**](/build/agents-window/enterprise/opentelemetry-export).
  Shell commands are secret-scrubbed, URLs drop query strings and credentials,
  and tool arguments are omitted. Off by default; **Privacy Mode (Legacy)**
  forces it off.
* **Conversations and MCP tool calls:** On Enterprise plans, **OpenTelemetry
  Export** can also send messages, Bot replies, and hosted MCP tool I/O to your
  collector. Off by default; unavailable on **Privacy Mode (Legacy)**.

See [Logging and audit](/grok-bot/security/logging-and-audit) for event details.

## Shared responsibility

Grok Bot security is shared between SpaceXSI, your admins, and your members.

* **SpaceXSI:** Runs the computers and keeps them isolated, runs the agent and
  Auto-review, stores tokens and secrets, holds the model provider agreements,
  and enforces your settings.
* **Your admins:** Decide who uses Grok Bot (on Enterprise plans), which
  connectors and sites Bots can reach, which actions need approval, and what
  gets monitored.
* **Your users:** Decide what they connect, what they approve, and which
  routines they run.

## Compliance

The [Trust Center](https://trust.cursor.com) is the source of truth for Grok
Bot compliance. Grok Bot has a SOC 2 Type 1 report and is in the scope of
ISO/IEC 27001 and ISO/IEC 42001. The Trust Center has current certifications
and audit reports, the sub-processor list, and the DPA.

## Recommended configuration

For security-sensitive deployments,
[Recommended configuration](/grok-bot/security/recommended-configuration) walks
through the rollout settings in order: access, connectors, network, approvals,
and monitoring.

## FAQ

### Can a Bot access more than its user can?

A personal Bot can't. A [Team Bot](/grok-bot/team-bots) can use connectors its
owner added, so a teammate using it can reach more than they could on their
own.

### If we block a connector, can a Bot still reach that service in the browser?

Yes. Blocking a connector doesn't block the service's website. Restrict the
website with
[**Network Controls**](/grok-bot/security/network-and-connectivity#network-access).

### Can we restrict which models Grok Bot uses?

No. Your model allowlist doesn't apply to Grok Bot. If your contract restricts
sub-processors, contact your account team.

### Can we run Grok Bot on-premises or on our own image?

No. Grok Bot runs only on SpaceXSI-hosted computers.

### Can our own security tools check what Grok Bot sends to models?

Yes, on Enterprise plans. [Inference hooks](/grok-bot/inference-hooks) send
each model request to your security server, which can allow or block it before
the model sees it.

### How does Grok Bot handle prompt injection?

It assumes some content a Bot reads will try to steer it, so the hard limits
(isolation, network rules, connector policies, and inference hooks) don't
depend on the model, and Auto-review checks risky actions on top. These steps
reduce the risk; they don't remove it. Learn more about the steps that limit
prompt injection in
[Recommended configuration](/grok-bot/security/recommended-configuration#how-these-steps-limit-prompt-injection).

### How is data deleted?

Members can delete their Bots in the app. On Enterprise plans, admins can
delete a member's computer or all of their Grok Bot data, and set retention
periods for Bots, computers, and messages (off by default). Removing a member
removes access without deleting data unless organization cleanup is on, in
which case data is deleted 48 hours after organization removal (except for
members on legal hold). See [Data and privacy](/grok-bot/security/data-and-privacy#deletion).

## Related pages

* [Network and connectivity](/grok-bot/security/network-and-connectivity)
* [Bot computers](/grok-bot/security/bot-computers)
* [Data and privacy](/grok-bot/security/data-and-privacy)
* [Approvals and auto-review](/grok-bot/security/approvals-and-auto-review)
* [Logging and audit](/grok-bot/security/logging-and-audit)
* [Recommended configuration](/grok-bot/security/recommended-configuration)
* [Inference hooks](/grok-bot/inference-hooks)
* [Private networks](/grok-bot/private-networks)
* [TLS-inspecting proxies](/grok-bot/proxies)
* [Okta Verify and FastPass](/grok-bot/okta-fastpass)
* [Trust Center](https://trust.cursor.com)

This summary aids understanding and doesn't override the MSA, DPA, or other
binding contractual terms.

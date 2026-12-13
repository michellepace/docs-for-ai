#### Teams and enterprises

# Recommended configuration

This page walks through the settings to change before you roll Grok Bot out to
a security-sensitive team, in the order to change them. Most settings are on
the Grok Bot page of the admin dashboard. For why each one matters, see
[Security overview](/grok-bot/security).

## 1. Prepare your network and sign-in

Do this before anyone installs the app. Members need to reach Grok Bot from
your network, and sign in the way the rest of your tools do.

* **Corporate gateways and proxies:** If your network inspects TLS (for
  example, with Zscaler), allow `*.cursor.sh`, `*.cursorvm.com`, and
  `*.*.cursorvm.com` and exempt them from inspection on every profile; see
  [Configure TLS-inspecting proxies](/grok-bot/proxies).
* **Privacy Mode:** In **Team Settings**, move off **Privacy Mode (Legacy)**.
  It blocks Grok Bot entirely. See
  [Training and privacy mode](/grok-bot/security/data-and-privacy#training-and-privacy-mode).
* **SSO:** Require [SSO](/grok-bot/identity-and-access) for all members, so
  password login is blocked.
* **Managed devices:** Add a device-aware sign-in policy in your identity
  provider. Grok Bot sign-in uses your SSO, so the policy applies to it.
* **Company apps on the Bot computer:** Members sign in to company apps from
  the computer's browser, which runs on Linux. Allow that browser in your
  [identity provider's sign-in rules](/grok-bot/identity-and-access#allow-sign-in-to-idp-apps-from-the-computer),
  or install Okta Verify with
  [Okta Verify and FastPass](/grok-bot/okta-fastpass).
* **SCIM:** Provision members with [SCIM](/grok-bot/identity-and-access), so
  removing someone in your identity provider removes their Cursor access. It
  doesn't delete their Grok Bot data unless your organization has automatic
  cleanup turned on, which deletes their data 48 hours after removal from the
  organization (except for members on legal hold). See
  [Deletion](/grok-bot/security/data-and-privacy#deletion).

## 2. Start with a small group

On Enterprise plans, Grok Bot stays off until an admin turns it on. Turn it on,
open **Manage Group Access**, and pick the pilot groups. On the Teams plan,
Grok Bot is on for every member and can't be turned off, except teams on
**Privacy Mode (Legacy)** or a legacy request-based plan.

## 3. Decide which connectors Bots can use

Connectors are how Bots work in apps such as Gmail and GitHub, and each one is
an [MCP server](/grok-bot/mcp). Your
[connector policy](/grok-bot/security/network-and-connectivity#connector-policy)
decides which connectors members can add at all. Every connector you allow is
available to all of a member's Bots, so review it before members start
connecting accounts.

* Open **Plugins & MCPs** in the dashboard and allow only the connectors you
  have reviewed. Anything else shows as **Disabled by team admin**.
* Add an MCP allowlist for the remote MCP servers you trust.
* Set connectors that Bots only need to look things up in, such as a CRM or a
  ticketing tool, to read-only.

## 4. Limit where Bots can send data

By default, a Bot's computer can reach any network destination. An allowlist is
the strongest single control against data leaving, because it doesn't depend on
a model's judgment.

* On Enterprise plans, under **Network**, set **Grok Bot Network Access** to
  **Team Allowlist Only**, or **Defaults + Team Allowlist** if Bots browse
  widely. See
  [Network access](/grok-bot/security/network-and-connectivity#network-access).
* Add the domains and IP ranges Bots need, including your own services and your
  [networking client's endpoints](/grok-bot/private-networks#work-with-the-network-policy).
* Add the hosts for each connector you allow, listed in
  [Network and connectivity](/grok-bot/security/network-and-connectivity#connectors-and-the-allowlist),
  then turn on **Apply to MCP servers**.
* Turn on **Lock for all groups** so a group can't loosen the policy.
* If your services allowlist by IP, ask your account team for dedicated egress
  IP addresses.
* Check from a non-admin account: a site that isn't on the list should fail.

## 5. Make auto-review mandatory

[**Auto-review**](/grok-bot/security/approvals-and-auto-review#auto-review)
checks risky actions before they run. Members can turn it off unless you
enforce it (only available on Enterprise). Enforcement also covers
[Team Bots](/grok-bot/team-bots) in chats where nobody can answer an approval.

Rules guide the reviewer; they aren't a hard block. For anything that must
never happen without a person, also use a limit that doesn't depend on the
model, such as read-only connector tools or
[**Network Controls**](/grok-bot/security/network-and-connectivity#network-access).

* On Enterprise plans, turn on **Enforce Auto-review**.
* Under **Configure Rules**, add **Ask first** rules for actions that should
  always wait for a person:
  * Sending email outside the company
  * Sharing or permission changes through a connector
  * Deploying or changing production systems
  * Accepting terms of service or contracts
  * Deleting records through a connector
* Keep **Allow automatically** rules narrow and tied to a known action, such as
  running `git status` in a specific folder. When rules conflict, **Ask first**
  wins.
* Use **Don't enforce for this group** only for groups with a written reason,
  and alert on `grok_bot_group_settings`.
* Check:
  * In a live chat, ask a Bot to email someone outside the company and confirm
    an approval card appears.
  * Then confirm a member can't turn Auto-review off.

## 6. Disable local computer execution

[Local execution](/grok-bot/security/approvals-and-auto-review#local-execution)
lets a Bot run commands and move files on a member's own laptop. Most teams
don't need it.

* Set **Execution on Local Computer** to **Never allow**. If some members need
  it, use **Ask every time**.
* On Enterprise plans, set
  [**Local Egress Routing**](/grok-bot/security/network-and-connectivity#where-traffic-comes-from)
  to **Always off** unless members need sites to see their company IP address.
* **Check:** Ask a Bot to run a command on your laptop and confirm it can't.

## 7. Turn off what you don't use

Every capability you turn off is one less thing to monitor.

* [**Allow Sudo on Bot Computers**](/grok-bot/security/bot-computers#root-access):
  On Enterprise plans, turn it off unless Bots need root access. The change
  reaches each computer only after it is recreated. Select **Restart all VMs**
  on the Grok Bot page.
* **Cloud Agents:** Turn it off unless Bots need to start coding tasks.
* **Agent Email:** Keep it off unless Bots need their own email address.
* **Template sharing:** Set to **Team only** or **Off** instead of **Public**.
* **Page sharing:** Use **Specific teammates** for
  [Pages](/grok-bot/pages). For groups that handle sensitive data, turn it off.
* **Check:** In the audit log, confirm each change appears under
  `team_admin_settings`.

## 8. Review team Bots

A [Team Bot](/grok-bot/team-bots) can use connectors and secrets its owner
added, so a teammate using it may reach more than they could on their own.

* In your connector policy, limit who can use each connector, so a Team Bot
  can't open one up to everyone.
* Open **Manage Shared Bots** and check the **Access** column for each one.
  Limit each Bot to the people who need it.
* Check the **Auto-add** column, so Bots only appear in sidebars where they
  belong.
* Ask each owner which connectors and secrets they have added, and remove what
  the Bot doesn't need.

## 9. Turn on monitoring

On Enterprise plans, Grok Bot keeps two records: the
[audit log](/grok-bot/security/logging-and-audit#audit-log), which shows admin
and security changes, and
[**Action Recording**](/grok-bot/security/logging-and-audit#action-recording),
which shows what Bots do. Neither records every action.

* **Stream the audit log to your SIEM.** Contact `hi@cursor.com` to set it up.
  The log covers admin and security changes, not what a Bot did.
* **Turn on Action Recording** on the Grok Bot page, then send it to your
  collector under **Team Settings > OpenTelemetry Export**; see
  [OpenTelemetry Export](/build/agents-window/enterprise/opentelemetry-export).
  It is off by default, and **Privacy Mode (Legacy)** forces it off.
* **Decide whether to export conversation content.** It is a separate export,
  off by default, that can include members' messages, Bot replies, and hosted
  MCP tool input and output. It needs the team opt-in, then toggles on the
  destination. A team on **Privacy Mode (Legacy)** can't turn it on. Exported
  content is sensitive, so protect your collector accordingly.
* **Check model requests with your own security server.** Set up
  [inference hooks](/grok-bot/inference-hooks) in **Shadow mode**, review the
  results, then switch to **Allow** or **Block mode**.
* **Set up the suggested alerts** in
  [Logging and audit](/grok-bot/security/logging-and-audit#suggested-alerts).
* **Check:** Have a Bot run a shell command and confirm the event reaches your
  collector.

## 10. Set data retention

[Retention](/grok-bot/security/data-and-privacy#retention) is Enterprise-only
and off until you turn it on. Find it under **Data Retention** on the Grok Bot
page. For Bots and computers, the period restarts whenever the member or a
teammate sends a message. Work a Bot starts on its own, such as a routine,
doesn't restart it. Deleted data can't be recovered, and deletions are recorded
in the audit log.

* **Retention Period for Bots, 60 to 365 days.** Deletes a Bot no one has
  messaged, with its conversations, memories, skills, and routines. The owner
  gets an email 30 days before, and a message in that window keeps the Bot.
* **Retention Period for Computers, 30 to 365 days.** Deletes the computer and
  its durable disk, including files and logins, once the period passes and the
  computer is asleep. Bots and conversations stay. Nobody is warned. A member's
  computer follows the shortest period set by any of their Enterprise teams.
* **Retention Period for Messages, 30 to 365 days.** Deletes messages and
  attachments older than the period. Memories stay.

Idle computers hibernate on their own and keep their disks. Computer retention
is the only automatic cleanup, and it deletes the disk.

## How these steps limit prompt injection

Anything a Bot reads can contain hostile instructions. To steal data, an attack
needs all three of these: access to private data, content the attacker
controls, and a way to send data out. A useful Bot has the first two, so most
of these steps close off the third. They reduce the risk; they don't remove it.

### Limits that don't depend on the model

* **Fewer ways out:** The network allowlist with **Apply to MCP servers**
  (step 4), capabilities you don't use turned off such as sudo and local
  execution (steps 6 and 7), and computer retention (step 10).
* **Less reach:** A reviewed connector policy (step 3), and Team Bots limited
  to the people who need them (step 8).
* **Deterministic request gating:**
  [Inference hooks](/grok-bot/inference-hooks) send each covered model request
  (and, when enabled, tool calls before they run) to your own security server,
  enforcing its `allow` or `deny` verdict outside the model (step 9).
* **Built in:** Passwords and secret values in [Vault](/grok-bot/vault) and
  [secret cards](/grok-bot/vault#api-keys-and-other-secrets) are filled in by
  reference, so the model never sees them, and web pages, connector results,
  and command output reach the model marked as untrusted.

### Review before risky actions

* **Model-assisted review:** Enforced **Auto-review** with **Ask first** rules
  (step 5). Auto-review uses a model's judgment, so **Ask first** is a hint to
  the reviewer, not a hard block.

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Network and connectivity](/grok-bot/security/network-and-connectivity) for
  network access modes and connector allowlist hosts.
* [Bot computers](/grok-bot/security/bot-computers) for Team Setup Scripts,
  Team Secrets, and root access.
* [Data and privacy](/grok-bot/security/data-and-privacy) for storage,
  residency, retention, and deletion.
* [Approvals and auto-review](/grok-bot/security/approvals-and-auto-review) for
  Auto-review, rules, and local execution.
* [Logging and audit](/grok-bot/security/logging-and-audit) for audit log
  events, Action Recording, and suggested alerts.

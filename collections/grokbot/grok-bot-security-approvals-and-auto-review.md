#### Teams and enterprises

# Approvals and auto-review

Bots act on their own: they call tools via [MCP servers](/grok-bot/mcp), run
shell commands, send messages, and browse the internet. As an admin, you decide
which actions require human approval. This page explains how Grok Bot draws
that line and the settings that control the Bots' actions.

## How Grok Bot decides when to ask

Several layers work together:

1. Your settings decide what Bots can do at all, such as whether they can send
   email or run commands on members' laptops.
2. **Auto-review** checks each risky action and lets it through, asks the
   member, or blocks it.
3. Rules adjust where **Auto-review** applies.
4. The member decides on anything that needs approval.

Auto-review is a model's judgment, so pair it with settings that don't depend
on a model: your
[network policy](/grok-bot/security/network-and-connectivity#network-access),
your
[connector policy](/grok-bot/security/network-and-connectivity#connector-policy),
[inference hooks](/grok-bot/inference-hooks), and the capability settings at
the end of this page.

## Auto-review

**Auto-review** is a second model that checks a Bot's risky actions before they
run: shell commands, connector calls, computer use, changes to routines, and
starting Cloud Agents or subagents.

It is on by default, and members can turn it off. On Enterprise plans, turn on
**Enforce Auto-review** on the Grok Bot page to always keep it on for everyone.

Auto-review doesn't look at memory writes or most settings changes; those are
covered by other settings on this page. Shell commands on a member's own
machine are checked by Auto-review alongside local execution permissions.

## Approvals

An approval puts the member in charge of one specific action. The member sees
what the Bot wants to do and with which inputs, in the app or on their phone.

* **Allow once** lets that one action run.
* **Always allow** saves a rule that a model applies to similar actions later.
* **Deny** stops the action. The Bot won't try it again until the member sends
  another message.

An approval covers the proposed action, not work the Bot already finished.

## Rules

Rules move the line between what runs on its own and what waits.

* **Ask first** rules tell the reviewer to stop a matching action for
  approval. They guide the reviewer; they aren't a hard block.
* **Allow automatically** rules let a matching action run, unless the reviewer
  finds another reason to stop it.

When rules conflict, **Ask first** wins.

### Team rules

On Enterprise plans, admins add team rules with **Configure Rules** on the Grok
Bot settings page. Team rules apply to every member, and members can't edit
them. Team rules apply only while **Enforce Auto-review** is on.

### Personal rules

Members add their own rules under **Settings > General > Auto-review**.
Personal rules apply only to that member's Bots and can't override team rules
while **Enforce Auto-review** is on.

### Write effective rules

A model decides whether an action matches a rule, so write narrow rules about
specific actions. For example:

* "Ask first before sending email outside the company"
* "Ask first before deleting records through a connector"

## Team Bots

[Team Bots](/grok-bot/team-bots) raise two questions: whose accounts they use,
and who approves their actions when several people are in the conversation. The
answer depends on where the conversation happens.

| Where | Computer | Accounts | Who approves |
| --- | --- | --- | --- |
| A teammate's own chat, or a Slack DM | The member's computer | The member's, after asking, plus connectors the Owner or a Manager added | The member |
| A Slack channel, thread, or group chat | One shared computer for the Bot | Connectors the Owner or a Manager added | Nobody can |

In Slack channels and group chats, nobody can answer an approval, so a Team Bot
runs without Auto-review there unless you turn on **Enforce Auto-review**.

Admins choose who can use each Team Bot, and which groups see it automatically,
from **Manage Shared Bots** on the Grok Bot page. Deleting a Team Bot there
removes it, and its Slack app, for the whole team.

## Routines

[Routines](/grok-bot/skills-routines-and-automations#create-a-routine) run with
nobody watching, so their checks have to work without a person. They start a
Bot on a schedule or when something happens: a Slack message, a GitHub, Linear,
Sentry, or PagerDuty event, a webhook, or an incoming email.

* Auto-review checks their risky actions. Enforce it so members can't turn it
  off.
* Members pause or delete their own routines. There is no team-wide list of
  routines.

## Local execution

A member's own laptop sits outside the SpaceXSI cloud, so Grok Bot asks before
working there. Through the desktop app, a Bot can run commands, read files, and
move files between its computer and the member's machine. By default it asks
before every command and shows the exact command. Members choose **Ask every
time**, **Always allow**, or **Never allow** under **Settings > Computer**.

Admins cap this for the team with **Execution on Local Computer** on the Grok
Bot page. Its default, **Always allow**, leaves the choice to each member. Pick
**Never allow** unless Bots need to work on members' machines. A member's own
setting still applies when it is stricter.

## Bot capabilities

The simplest control is turning off what your team doesn't use. These team
settings on the Grok Bot page turn whole capabilities on or off.

| Setting | What it controls | Default |
| --- | --- | --- |
| **Cloud Agents** | Whether Bots can start Cloud Agents for coding tasks | On |
| [**Allow Sudo on Bot Computers**](/grok-bot/security/bot-computers#root-access) | Whether Bots can run commands as root on their computer (Enterprise) | On |
| **Agent Email** | Whether members can give Bots a `mail.grokbot.com` address to send and receive email | Off |
| **Page sharing** | Who members can share [Pages](/grok-bot/pages) with inside the team | Anyone on the team |
| **Template sharing** | Controls whether members can publish Bot templates (**Public**, **Team only**, or **Off**) | **Team only** or **Off** on Enterprise; **Public** on Teams |
| **Team Rules** | Instructions every member's Bots follow | None |

On Enterprise plans, a
[group's Grok Bot tab](/grok-bot/teams-and-enterprises#group-settings) can
override **Cloud Agents**, **Agent Email**, **Execution on Local Computer**,
[**Local Egress Routing**](/grok-bot/security/network-and-connectivity#where-traffic-comes-from),
**Enforce Auto-review**, **Network**, group rules, and group setup scripts.
**Allow Sudo on Bot Computers**, **Page sharing**, and **Template sharing**
apply team-wide and aren't set per group. **Enforce Auto-review** and
**Network** on a group tab can tighten or widen the team policy; the other
group capability overrides only widen the team default.

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Network and connectivity](/grok-bot/security/network-and-connectivity) for
  network access and the other paths data can take.
* [Logging and audit](/grok-bot/security/logging-and-audit) for the record of
  who approved what.

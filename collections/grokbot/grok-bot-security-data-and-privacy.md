#### Teams and enterprises

# Data and privacy

This page explains what Grok Bot stores, where data goes, how it is protected,
how long it is kept, and how it is deleted. For the security model, see
[Security overview](/grok-bot/security).

## What Grok Bot stores

| Data | Where it lives | How long it is kept |
| --- | --- | --- |
| Conversations (messages and attachments) | SpaceXSI's servers, outside the computer | Until deleted, until the Bot is deleted, or until retention for messages or Bots removes them |
| Memory | With the Bot, on SpaceXSI's servers | Until that Bot is deleted, or Bot retention removes it |
| Bots and [routines](/grok-bot/skills-routines-and-automations#create-a-routine) (profile, skills, schedules, triggers) | SpaceXSI's servers | Until the Bot is deleted, or Bot retention removes it |
| Computer disk (files, browser sessions, saved browser data) | The hosted computer, in the US | Until deleted, or until computer retention removes the computer and its files. Bots and chats stay |
| Secrets and tokens | Split. [Vault](/grok-bot/vault) is on the account, connector tokens stay on SpaceXSI's backend, [Team Secrets](/grok-bot/security/bot-computers#team-secrets) are on the dashboard, and a Bot's own [secrets](/grok-bot/vault#api-keys-and-other-secrets) stay with that Bot | Until that item is deleted. Bot retention doesn't clear Vault, connector tokens, or Team Secrets |
| [Action Recording](/grok-bot/security/logging-and-audit#action-recording) (Enterprise, off until turned on) | Your collector, once [OpenTelemetry Export](/build/agents-window/enterprise/opentelemetry-export) is on, and an internal SpaceXSI store | 90 days in the internal store. Managed in your collector |

Connector tokens are never stored on the computer, so a Bot can't read them.
For more on what is on the computer, see
[Bot computers](/grok-bot/security/bot-computers).

## Where data goes

Grok Bot sends data outside SpaceXSI along four paths:

* **Model providers:** Each request goes to a first-party model or a provider
  on the [sub-processor list](https://trust.cursor.com/subprocessors). Zero
  data retention follows the existing provider agreements: providers don't keep
  prompts or outputs, and they don't train on them. They may run abuse checks
  and keep flagged content for investigation. The team's model allowlist
  doesn't apply to Grok Bot.
* **Connectors:** Bots send data to the services a member connects, under those
  services' own terms.
* **Websites:** The Bot's browser sends what a task needs.
  [**Network Controls**](/grok-bot/security/network-and-connectivity#network-access)
  are Enterprise-only. With no policy, the computer can reach the public
  internet.
* **Systems you run:** On Enterprise,
  [inference hooks](/grok-bot/inference-hooks),
  [**OpenTelemetry Export**](/build/agents-window/enterprise/opentelemetry-export),
  and [audit log](/grok-bot/security/logging-and-audit#audit-log) streaming
  send data to systems you run, and only after you set them up.

For each path and its setting, see
[Network and connectivity](/grok-bot/security/network-and-connectivity).

## Training and privacy mode

With **Privacy Mode** on, Grok Bot data isn't used for training. For a member,
the team's setting applies, and the member can't change it. If the setting
can't be verified, Grok Bot doesn't train. Grok Bot can't be used while
**Privacy Mode (Legacy)** is on.

## Encryption

* **In transit and at rest:** Data is encrypted in transit with TLS 1.2 or
  later, and at rest with AES-256.
* **Customer-managed keys (Enterprise):** An organization key in your own AWS
  KMS account encrypts Bot names and descriptions, conversation content, and
  stored files. Ask your account team to set it up.

## Data residency

Grok Bot computers run in the US. With US-only data residency, Grok Bot
inference, processing, and storage also stay in the US. It is available on
Enterprise plans, and your account team turns it on for each team.

Even with US-only data residency, some data can leave the US:

* **Sign-in:** Authentication goes through SpaceXSI's identity provider,
  whatever the region.
* **Connectors and websites:** These are separate services, each running in its
  own region.
* **Shared links:** A link shared outside a US-only team isn't covered for the
  person who receives it.

Learn more about
[data residency](/build/agents-window/enterprise/privacy-and-data-governance).

## Retention

Retention policies can be set under **Data Retention** on the Grok Bot settings
page in the dashboard. Each is turned off by default until an admin turns it
on. For Bots and computers, the period restarts when the member or a teammate
messages a Bot. A routine the Bot starts doesn't restart it. Every change and
deletion is recorded in the audit log.

* **Retention Period for Bots (Enterprise, 60 to 365 days):** Bots that haven't
  received a human message for the period are permanently deleted, with their
  conversations, memories, skills, and routines. The Bot's owner gets an email
  30 days before deletion, and a new message restarts the clock.
* **Retention Period for Computers (Enterprise, 30 to 365 days):** When a
  member sends no human messages for the period, their computer is deleted,
  including its durable storage.
* **Retention Period for Messages (Enterprise, 30 to 365 days):** Bot messages
  and attachments older than the period are deleted. Bot memories are kept.

The production control plane is also backed up daily, encrypted, to a separate
recovery facility.

## Deletion

Hibernating a computer isn't deletion. The deletions below can't be undone, and
admin deletions are recorded in the audit log.

Removing a member from the team, including through
[SCIM](/grok-bot/identity-and-access), removes access right away. It doesn't
delete their Grok Bot data unless your organization has automatic cleanup
turned on through your account team; in that case, removing the member from the
organization deletes their Grok Bot data 48 hours later. Data for members on
legal hold isn't deleted when they are removed. Otherwise, delete the data from
[Manage Member Computers and Data](/grok-bot/computers).

Automatic computer cleanup is controlled by **Retention Period for Computers**
(30 to 365 idle days), which deletes both the computer and its durable disk.
When the contract ends, data is deleted or returned within 30 days of written
direction, under the DPA.

| Action | What it deletes | What stays |
| --- | --- | --- |
| A member resets their computer | Recent changes that couldn't be saved. | Saved files and data. This isn't a recreate. |
| An admin recreates a computer (Enterprise) | Apps and packages the member installed. Sign-in sessions can drop. | The durable disk, with synced Bots, files, and logins. Team Setup Scripts reinstall their tools. |
| An admin terminates a computer (Enterprise) | The computer, running work, and apps the member installed. | The durable disk. The member's next message starts a fresh computer with their Bots, files, and logins. Access isn't affected. |
| A member deletes a Bot | That Bot's profile, conversations, memory, routines, and attachments. A Team Bot is removed for everyone who uses it. | Files and sign-ins on the member's computer, which all their Bots share. |
| An admin deletes the computer and its data (Enterprise) | The computer and its durable disk, including files, logins, and installed apps. | Bots, conversations, and chat attachments. Files that lived only on the computer are gone. |
| An admin runs **Delete All Grok Bot Data** (Enterprise) | That member's Bots, conversations, memory, routines, computer, files, connected apps, and inboxes, on every team, including Team Bots they own that teammates use. | The member's Cursor account and team membership. |
| An admin removes a member from the organization, including through SCIM | Access right away. If organization cleanup is on, all of their Grok Bot data 48 hours later, including Team Bots they own. | If organization cleanup is off, all Grok Bot data until an admin deletes it. Data for members on legal hold is never deleted on removal. |

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Bot computers](/grok-bot/security/bot-computers) for what is stored on a
  computer.
* [Logging and audit](/grok-bot/security/logging-and-audit) for the retention
  and deletion events in the audit log.
* [Recommended configuration](/grok-bot/security/recommended-configuration) for
  retention and rollout steps.
* [Privacy and data governance](/build/agents-window/enterprise/privacy-and-data-governance)
  for Privacy Mode, encryption, and data residency across your organization.
* [Trust Center](https://trust.cursor.com) for the sub-processor list, the DPA,
  and reports.

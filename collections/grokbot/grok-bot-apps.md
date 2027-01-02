#### Work with your Bot

# Apps

Grok Bot can build and host a working web app for you, such as a dashboard,
portal, or microsite. Apps in Grok Bot are built by Cloud Agents in Grok Build:
you describe what you want in chat, your Bot delegates the build to a Grok Build
Cloud Agent, and Grok Build handles the hosting, database, auth, and secrets.

## Getting started

Be explicit that you want your Bot to build an app. Your Bot hands the work to a
Cloud Agent in Grok Build, which can start from scratch in a new Origin
repository or deploy an app from an existing GitHub repository.

Sample prompts:

* "Build an app that shows our weekly signups as a dashboard, with a chart and a
  table I can filter by plan."
* "Build an internal app where my team can submit bug reports and track their
  status."
* "Build a microsite for our product launch with a sign-up form that collects
  emails."
* "Deploy this repo as an app."

When the Cloud Agent has prepared the app, you get a tray where you can preview
the app and publish it. When you publish, you pick the app's URL (which you can
change later) and Grok Build runs deterministic and agentic security checks. If
all checks pass, you get a live link. If not, it lists what needs to be fixed
before the app can deploy. Ask for the issues to be fixed, then publish again.
Nothing goes live before you choose to publish.

## How it works

Because Grok Bot delegates app builds to Cloud Agents in Grok Build, every app
runs on Grok Build's hosting and security infrastructure:

* Hosting runs in a dedicated account Grok Build creates for your team, or for
  you on an individual plan. Each hosting account is isolated from every other
  team's and user's.
* Database provisioning is automatic. If the app needs a database, Grok Build
  provisions a Postgres database for it.
* Auth protects private and team apps behind Grok Build sign-in, so only the
  people you share with can open them. Users on individual plans can share apps
  publicly without sign-in.
* Secrets let your app use your own resources or connect to other systems, like
  a data warehouse. You are prompted for the secrets the app needs, and the
  agent never sees the values. In most cases a team admin creates team secrets
  in the [Apps dashboard](https://grok.com/dashboard/shared-resources/apps/security/secrets).
  If you have access to create personal secrets, you can add your own.

You can bring your own resources and integrations. Configure secrets and keys
for them while building your app or in the
[Apps dashboard](https://grok.com/dashboard/shared-resources/apps/security/secrets).

To give a published app one of your saved secrets, open the app's **Secrets**
section in the Apps dashboard and click **Add secret**. A new deployment with
the secret starts right away. If the secret is limited to other apps, **Widen
and add** also gives this app access to it.

## Sharing

| Visibility | Who can open it |
| :--------- | :-------------- |
| People you invite | Only you or specific team members and groups signed in to Grok Build |
| Team | You and your entire team, signed in to Grok Build |
| Public | Anyone with the link |

Public sharing is on by default for Teams and off by default for Enterprise. A
team admin can turn it on or off in the
[Apps dashboard](https://grok.com/dashboard/shared-resources/apps).

To change who can open an app, use the **Access** section on the app's page in
the Apps dashboard. Pick a visibility under **Who can access**, then click **Add
people or groups** and give each person or group a role:

| Role | What they can do |
| :--- | :--------------- |
| Viewer | Open the app while it's private |
| Editor | Open the app and republish it from their agents |

Editors can change the app's code, including code that uses your secrets and API
keys, and publish it to the app's address. Only add people you trust with those
keys. Only the owner can change the app's settings. An Editor sees the app's
dashboard page read-only, with a "Shared with you" banner and without the app's
actions, secrets, or access settings.

## API keys for Grok Bot and scripts

Private and team apps sit behind sign-in, which automated tools can't get
through. A Grok Build API key lets Grok Bot, scripts, CI jobs, and other tools
use an app the way a signed-in user would.

### How it works

* Personal API keys open the apps their owner can open.
* Team API keys open only the team apps they've been given access to.
* Public apps open for either key, as they would for a normal visitor.

A key that isn't allowed in is treated like a user with no access, so the caller
gets the sign-in redirect.

### Using it with an HTTP header

Send the key in the `x-cursor-app-token` header on every request:

```bash
curl -H "x-cursor-app-token: $CURSOR_API_KEY" https://<your-app-url>
```

The key only works as a header. There's no query parameter and no cookie, so
your tool has to set the header on each request.

Requests made with a key are marked as automated and identify the key, never a
person. See all the API keys tied to apps in the
[Apps dashboard](https://grok.com/dashboard/shared-resources/apps/security/api-keys).

## Security and controls

The [Apps dashboard](https://grok.com/dashboard/shared-resources/apps) lists the
apps you created and the apps shared with you. Team admins can see every app and
secret on the team, and can unpublish any app.

Four checks run before every publish. They're always on, even when the security
review is off:

* Secrets written in app files are blocked. The publish stops if a file contains
  an API key or access token.
* Credential files are blocked. The publish stops if it includes private keys,
  service-account keys, or files with auth tokens.
* `.env` files are never published and are left out of what ships.
* Source maps are never published, so visitors can't read the original source
  code.

On top of these, an AI security review reads the app's files and blocks serious
issues before the app goes live. Team admins can add their own instructions to
the review prompt in the [Apps dashboard](https://grok.com/dashboard/shared-resources/apps).
Custom instructions can add rules, but they can't remove the built-in checks.

Team admins can also:

* Turn Apps on or off for the team. See
  [Turn off app publishing](/build/agents-window/cloud-agent/apps#turn-off-app-publishing).
* Allow or disallow public apps. Disallowing them moves existing public apps
  back to team visibility.
* Allow or disallow API keys opening apps.
* Approve publishes the review blocked, except for malicious code, hardcoded
  secrets, or exposed credentials.
* Set an app retention period of 60 to 365 days under **Data retention** on
  Enterprise plans. Apps with no activity for that long are unpublished, and the
  owner is emailed 30 days before. An unpublished app's secrets and database
  can't be recovered.

Changes to these settings are recorded in the team's audit log.

## Availability

Apps is available on all paid plans with access to Cloud Agents in Grok Build.
Team admins control whether Bots can delegate to Cloud Agents in
[Teams and enterprises](/grok-bot/teams-and-enterprises).

SpaceXSI only provides technology and tools for you to use, does not provide any
reps or warranties, and is not responsible for your apps, including your prompts
and any outputs. Publication of an app does not constitute endorsement by
SpaceXSI. A subdomain, associated account, or published app may be revoked,
terminated, removed, or suspended if they violate these terms, the terms that
govern your account, or the [Acceptable Use Policy](https://cursor.com/acceptable-use-policy),
or for business, financial, or legal reasons. You also agree that hosting is
separate from, and is not part of, SpaceXSI's services, and is provided "as is"
and "as available."

## Best practices

* Ask for an app when you need a live web tool with its own URL, database, or
  custom backend. Use a [page](/grok-bot/pages) for a report, dashboard, or
  tracker that lives in your Bot's Library.
* Store credentials in the Apps dashboard rather than pasting them into chat or
  app files.
* Share with the smallest group that needs the app, and only grant the Editor
  role to people you trust with the app's secrets.

## Related pages

* [Pages](/grok-bot/pages) — Reports, dashboards, and trackers a Bot builds and keeps current in its Library.

* [Teams and enterprises](/grok-bot/teams-and-enterprises) — Admin controls for Grok Bot, including Cloud Agent delegation.

* [Security](/grok-bot/security) — How Grok Bot protects your data, computers, and connected tools.

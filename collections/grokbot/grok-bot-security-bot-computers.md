#### Teams and enterprises

# Bot computers

Each member's Bots do their work on one computer deployed to SpaceXSI's cloud.
SpaceXSI builds and runs these computers, and you can add your own tools,
files, and certificates to them. This page covers what runs on a computer, what
you can change, and how changes roll out. For how isolation fits the overall
security model, see [Security overview](/grok-bot/security).

## What runs on a computer

* **One computer per member:** A Firecracker microVM running Debian-based
  Linux, in the US. All of a member's Bots share it, including browser sessions
  and files.
* **SpaceXSI's image:** SpaceXSI builds and maintains the image. You can't
  bring your own image or run computers in your own environment.
* **Security updates:** SpaceXSI rebuilds the computer's system image with
  current operating system security updates and publishes it up to once a day.
  Every image is scanned before release, and a release is blocked if it
  contains a vulnerability known to be exploited in the wild. An idle computer
  is moved to the newest image automatically, and you can also update from
  settings at any time. Files in your workspace and home folder and your
  browser logins are kept; installed apps and packages are removed.
* **A durable disk:** Files, browser sessions, and saved logins persist on an
  encrypted disk. When a computer is recreated or terminated, apps members
  installed themselves are removed, and anything your scripts install comes
  back.
* **Not a managed device:** Computers aren't enrolled in MDM and don't run
  device-trust agents by default, so sign-in rules that require a managed
  device fail in the computer's browser. On Enterprise plans, you can install
  Okta Verify with a Team Setup Script; see
  [Set up Okta Verify and FastPass](/grok-bot/okta-fastpass). For other Okta
  and Entra ID settings, see
  [Configure identity and access](/grok-bot/identity-and-access).
* **No built-in EDR feed:** SpaceXSI monitors computers for health and abuse,
  and that monitoring leaves out customer data. On Enterprise plans, admins can
  install their own tooling with
  [**Team Setup Scripts**](#team-setup-scripts).

## What you can change

These settings are found on the Grok Bot settings page in the dashboard.
Members can't change these.

| Setting | What it does |
| --- | --- |
| [**Team Setup Scripts**](#team-setup-scripts) | Run your install scripts on every member's computer (Enterprise) |
| [**Team Secrets**](#team-secrets) | Store values your scripts read, such as license keys (Enterprise) |
| [**Setup files**](#setup-files) | Store installers and archives your scripts download (Enterprise) |
| [**Trusted CA certificates**](#trusted-ca-certificates) | Make computers trust your internal services (Enterprise) |
| [**Allow Sudo on Bot Computers**](#root-access) | Decide whether Bots and members can run commands as root (Enterprise) |

## Team setup scripts

**Team Setup Scripts** install the same tooling on every member's computer,
such as a security agent, a networking client, or a password manager.

* Setup Scripts and Check Scripts run on Debian 13-based Linux as the non-root
  computer user with passwordless `sudo` when **Allow Sudo on Bot Computers**
  is on (the default), and directly as `root` when it is off.
* They run when a computer starts, then on a refresh about once a day.
* A check script can skip the install on computers that already have it.
* Each script has a 30-minute timeout. A failed script doesn't block the
  computer and runs again on the next refresh.

SpaceXSI doesn't operate or monitor what your scripts install, and the
dashboard doesn't show fleet-wide production run output (only throwaway test
output when **Test setup scripts** is enabled). Test on 1 or 2 computers
before you roll out. Anything a script leaves on the computer is reachable by
every Bot that member runs.

## Team secrets

**Team Secrets** hold values your scripts need, such as a license key, an auth
key, or a service token, so the value stays out of the script. Scripts read
them as environment variables.

* Values are stored encrypted, and the dashboard never shows them again after
  you save.
* A value exists only in the script's environment while it runs. If a script
  writes it to disk, every Bot that member runs can reach it.
* Script output is checked for secret values before it is logged, and matches
  are redacted.
* A computer gets secrets only when its setup comes from one team. A member
  whose computer applies setup from several teams gets none.
* Each team can store up to 100 secrets, up to 32 KB per value and 96 KB in
  total.

**Team Secrets** never reach Bots directly, and they are separate from the
secrets members add to a Bot.

## Setup files

Setup files hold the installers and archives your scripts need, so scripts
don't have to fetch them from the internet. Upload up to 20 files per team, up
to 256 MB each. Each upload is a new version, and files are encrypted at rest.

A script reads `SETUP_FILE_<NAME>_URL`, a download link that lasts an hour, and
`SETUP_FILE_<NAME>_SHA256` to check the file before it installs it.

## Trusted CA certificates

If Bots use internal services signed by your own certificate authority, add
your CA certificates in PEM format. New computers trust them, and existing
computers pick up a change after they restart.

## Root access

**Allow Sudo on Bot Computers** decides whether Bots, and members using the
computer, can run commands as root. It is on by default. When it is on, Bots,
members, and **Team Setup Scripts** run as the non-root computer user with
passwordless `sudo`. Turning it off removes `sudo` for Bots and members while
**Team Setup Scripts** (and Check Scripts) run directly as `root`, so you can
install your own tools while Bots can't change system settings. Turn it off
unless Bots need root. Computers pick up the change after they restart.

## Roll out changes

New computers run your scripts when they start, and running computers pick up
script changes on the daily refresh. To apply a change right away, recreate
computers from **Manage Member Computers and Data** on the Grok Bot page.
Recreating keeps each member's Bots, files, and logins, but sign-ins inside the
computer may need to happen again. Learn more about
[managing Grok Bot computers](/grok-bot/computers).

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Network and connectivity](/grok-bot/security/network-and-connectivity) and
  [Connect to private networks](/grok-bot/private-networks) for reaching
  private systems with a networking client.
* [Set up Okta Verify and FastPass](/grok-bot/okta-fastpass) for installing
  Okta Verify through a Team Setup Script.
* [Logging and audit](/grok-bot/security/logging-and-audit) for the audit
  events that setup changes write.
* [Recommended configuration](/grok-bot/security/recommended-configuration) for
  the settings to change before you roll out.

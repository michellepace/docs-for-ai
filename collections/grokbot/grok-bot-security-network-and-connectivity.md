#### Teams and enterprises

# Network and connectivity

Network settings decide what a Bot's computer can reach, where its traffic
comes from, and how it connects to your private systems. This page explains
each setting, its default, and who can change it. For how they fit the overall
security model, see [Security overview](/grok-bot/security).

## Network access

> **Plan availability:** Network access modes, **Apply to MCP servers**,
> **Local Egress Routing**, and private-system access are available on
> Enterprise plans. On the Teams plan, computers use **Allow All Network
> Access** and these settings can't be changed.

By default, a Bot's computer can reach any site, so research and browsing the
web work out of the box. A computer's internet connection is the most direct
way data can leave it. If your team handles sensitive data, we recommend
enabling the network allowlist.

### Choose a mode

On Enterprise plans, set a policy under **Network** on the Grok Bot page of the
Cursor dashboard.

| Mode | What the computer can reach |
| --- | --- |
| **Allow All Network Access** | Any destination (default) |
| **Allow All Sites Except These** | All destinations except hostnames on your blocked list |
| **Defaults + Team Allowlist** | The default destinations plus your list |
| **Team Allowlist Only** | Your list, plus the destinations a computer needs to work |

In allowlist modes, add domains or IP ranges with ports. Host and CIDR entries
have no cap; URL-path allowlist entries are capped at 64.

### Blocked sites

**Allow All Sites Except These** lets team computers reach every destination
except the hostnames you list under **Blocked Sites**. A group can pick **Team
Policy, Except These Sites** to block additional sites on top of the team
policy. A team or group uses either an allowlist or blocked sites, not both.

* **Hostnames only:** Enter one site per line, such as `example.com`, with no
  scheme, port, or path. IP addresses aren't accepted. Each entry also blocks
  its subdomains.
* **Up to 50 sites:** The 50-site cap counts the team's list and every group's
  list together. Sites Grok Bot needs to run stay open.
* **What it covers:** Shell commands and the browser on the computer,
  WebFetch, and connected apps (MCP servers), including when a member routes
  traffic through their desktop.
* **Limits:** Matching is best effort by hostname, not a security boundary.
  Bare IP addresses can get through, WebSearch results aren't filtered, and
  while any site is blocked, WebFetch reads pages as plain HTML without
  running JavaScript.

### Set policies for groups

A directory group can have its own policy, which replaces the team policy for
its members. If a member is in several groups, the strictest policy applies.

To apply the team policy to everyone, turn on the lock. The lock overrides all
group policies.

### When changes take effect

Sleeping computers pick up a network policy change when they wake. Running
computers keep the previous settings until they restart; select **Restart all
VMs** on the Grok Bot page to apply changes to running computers right away.

### Cloud Agents

This policy is separate from your Cloud Agent network settings. Cloud Agents a
Bot starts follow the Cloud Agent settings.

## Connectors and the allowlist

Connectors are [MCP servers](/grok-bot/mcp). Bots call them from SpaceXSI
servers, not through the computer's network, so the computer's allowlist
doesn't cover them by default. On Enterprise plans, turn on **Apply to MCP
servers** to hold connectors to the same list. It is off by default and appears
only in an allowlist mode.

When it is on, every host a connector sends requests to, including the built-in
ones, must be on your allowlist. If a connector doesn't match, it is refused,
and the member sees which destination to request.

Before you turn it on, add these hosts:

| Connector | Hosts to allow |
| --- | --- |
| GitHub | `api.github.com` |
| X | `api.x.com` |
| Origin | `api.origin.cursor.com` |
| Gmail | `gmail.googleapis.com`, plus `gmailmcp.googleapis.com` if added at Google's hosted address |
| Google Calendar | `www.googleapis.com`, plus `calendarmcp.googleapis.com` if added at Google's hosted address |
| Google Drive | `www.googleapis.com`, `sheets.googleapis.com`, plus `drivemcp.googleapis.com` if added at Google's hosted address |
| Google Docs | `docs.googleapis.com`, `docsmcp.googleapis.com` |
| Google Sheets | `sheets.googleapis.com`, `sheetsmcp.googleapis.com` |
| Google Slides | `slides.googleapis.com`, `slidesmcp.googleapis.com` |
| Google Ads | `googleads.googleapis.com` |
| Outlook, Outlook Calendar, OneDrive, Microsoft Teams | `graph.microsoft.com` |
| Stripe Link | `api.link.com` |
| Tailscale | `api.tailscale.com`, `login.tailscale.com` |
| QuickBooks Online | `ah-api.merge.dev`, `quickbooks.api.intuit.com`, `oauth.platform.intuit.com`, `developer.api.intuit.com` |
| Workday | `ah-api.merge.dev`, plus your Workday tenant's sign-in and API hosts |
| WhatsApp Business | `ah-api.merge.dev`, `graph.facebook.com` |
| Zoho | `ah-api.merge.dev`, plus your Zoho data center's hosts |

Other connectors are checked by the host in their server address, shown on the
**Plugins & MCPs** page. Groups inherit the setting and can't turn it off.
Command servers that run on the computer already follow the network policy.

## Connector policy

Your connector policy decides which connectors members can add. It applies
before any network rules. Grok Bot uses your team's Cursor connector policy, so
there is no separate list to maintain.

### Choose connectors

Select connectors in your Team Marketplace, on **Plugins & MCPs**. Enterprise
teams can also use an MCP allowlist.

For each connector, you can allow:

* All of its tools
* Read-only tools only
* Specific tools

A blocked connector shows as **Disabled by team admin**.

### How connectors reach members

* Every connector a member adds is available to all of their Bots.
* You can't push connectors on members' behalf. Each member adds their own.
* Blocking a connector doesn't block that service's website. To block the site,
  use **Network Controls** (Enterprise).

## Where traffic comes from

Bot computers and connectors reach the internet from static IP ranges. Some
services flag datacenter IP addresses; contact your account team for the shared
static ranges to allowlist on your own services, or to request dedicated egress
IP addresses on Enterprise plans.

When a site needs to see a member's own IP address, such as a site that
allowlists company IPs, the member can
[route Bot web traffic through their desktop](/grok-bot/settings-and-notifications#route-traffic-through-your-desktop).
In the desktop app, they open **Settings > Computer** and turn on **Route
traffic through this computer**. The route stops when they turn it off. Sites
that resolve to a private or VPN address stay blocked unless your organization
allowed them.

On Enterprise plans, set **Local Egress Routing** under **Bot Computers** on
the Grok Bot page. By default, it is set to **Members decide**, so each member
chooses whether to route Bot web traffic through their desktop. **Always on**
requires routing, and members can't turn it off. **Always off** stops routing
for new connections, even if a member's desktop setting is still on. When the
team is set to **Always off**, a group can still allow routing for its members.

For member devices reaching SpaceXSI through a corporate gateway such as
Zscaler, see [Configure TLS-inspecting proxies](/grok-bot/proxies).

## Reach private systems

Bots sometimes need systems that aren't on the public internet. Grok Bot
doesn't open a path into your network on its own. On Enterprise plans, to reach
private services, connect your company tailnet or bring your own networking
client. See [Connect to private networks](/grok-bot/private-networks) for full
setup steps, including
[Connect Tailscale](/grok-bot/private-networks#connect-tailscale).

### Set it up

1. Install your own networking client on every computer with
   [**Team Setup Scripts**](/grok-bot/security/bot-computers#team-setup-scripts).
2. If the client uses an auth key, store its auth key as a
   [**Team Secret**](/grok-bot/security/bot-computers#team-secrets).

You choose and run the client; SpaceXSI doesn't operate or monitor it. Your
network policy still applies.

### Choose a client

* **Tailscale:** Use an exit node inside your network, which is the tested
  setup. Each computer authenticates in its browser, where your identity
  provider's policies apply, or with a tagged auth key stored as a
  [**Team Secret**](/grok-bot/security/bot-computers#team-secrets).
* **Cloudflare Tunnel:** Uses the same setup steps. It publishes specific
  services behind Cloudflare Access. Test it on a pilot computer first.

### Using an allowlist with a networking client

Add the destinations your client needs, such as coordination servers and
relays, from your vendor's documentation. Other traffic still leaves from Grok
Bot's egress IP addresses.

Learn more about how scripts and Team Secrets work, and how to roll out
changes, in [Bot computers](/grok-bot/security/bot-computers).

## Other ways data can leave

**Network Controls** cover the computer's internet connection. A Bot can also
send data through connectors, through a member's laptop when
[local execution](/grok-bot/security/approvals-and-auto-review#local-execution)
is allowed, and through a Cloud Agent, which follows the Cloud Agent network
settings. Turn off the paths your team doesn't need.

| Path | Default | Setting |
| --- | --- | --- |
| Connectors | Any connector your connector policy allows | [Connector policy](#connector-policy), **Apply to MCP servers** (Enterprise) |
| Email from the Bot's own address | Off | **Agent Email** |
| [Pages](/grok-bot/pages) shared inside the team | Anyone on the team | **Page sharing** |
| Bot templates published outside the team | **Team only** or **Off** on Enterprise; **Public** on Teams | **Template sharing** (**Public**, **Team only**, or **Off**) |
| The member's own machine | Asks before each command | [**Execution on Local Computer**](/grok-bot/security/approvals-and-auto-review#local-execution) |
| Traffic routed through a member's desktop | Each member chooses | [**Local Egress Routing**](#where-traffic-comes-from) (Enterprise) |
| Cloud Agents a Bot starts | On | **Cloud Agents** |
| Model requests | Sent to model providers under zero data retention | [Inference hooks](/grok-bot/inference-hooks) (Enterprise) |

## Related pages

* [Security overview](/grok-bot/security) for the overall security model.
* [Connect to private networks](/grok-bot/private-networks) for Tailscale,
  desktop routing, and networking-client setup manifests.
* [Configure TLS-inspecting proxies](/grok-bot/proxies) for Zscaler and
  corporate gateways on member devices.
* [Approvals and auto-review](/grok-bot/security/approvals-and-auto-review) for
  which actions wait for a person.
* [Bot computers](/grok-bot/security/bot-computers) for Team Setup Scripts and
  what else you can install on computers.
* [Recommended configuration](/grok-bot/security/recommended-configuration) for
  the network settings to change before you roll out.

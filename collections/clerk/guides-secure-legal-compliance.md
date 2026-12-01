# Legal compliance

Clerk provides a legal compliance setting that allows you to require users to agree to your terms of service or privacy policy before they can sign up to your application. After enabling the setting, there will be a checkbox to accept the terms in your [<SignUp /> component](https://clerk.com/docs/reference/components/authentication/sign-up.md) or [Account Portal sign-up page](https://clerk.com/docs/guides/account-portal/overview.md#sign-up).

To configure the setting:

1. In the Clerk Dashboard, navigate to the [**Legal**](https://dashboard.clerk.com/~/compliance/legal) page.
2. Enable or disable **Require express consent to legal documents**.

## SSO flows

Legal acceptance is also required when a user signs up through an [OAuth connection](https://clerk.com/docs/guides/configure/auth-strategies/social-connections/overview.md) or [Enterprise SSO connection](https://clerk.com/docs/guides/configure/auth-strategies/enterprise-connections/overview.md). With Clerk's prebuilt components or Account Portal, Clerk prompts the user to accept your legal documents when they return from the identity provider (IdP), before sign-up completes.

In a custom SSO flow, you must handle legal acceptance in your own UI. When the user returns with legal acceptance among the [missing requirements](https://clerk.com/docs/guides/development/custom-flows/authentication/oauth-connections.md#handle-missing-requirements), collect their consent and update the sign-up attempt before completing sign-up.

---

## Sitemap

[Overview of all docs pages](https://clerk.com/docs/llms.txt)

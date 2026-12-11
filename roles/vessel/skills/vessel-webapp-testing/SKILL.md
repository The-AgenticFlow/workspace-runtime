---
name: vessel-webapp-testing
description: Verify an explicitly assigned deployment's UI or health acceptance against the actual serving version using available authorized browser tools.
---

# Deployment behavior checks

Read [deployment.md](../vessel-merge-protocol/references/deployment.md) before testing
an assigned target. Bind the actual URL/environment and serving version to its
deployment/artifact; merge or build success does not establish rollout health.

Use the actual exposed browser/test interface and safe fixtures. Wait for specific
readiness/state conditions rather than requiring network idle on a streaming app.
Select meaningful health and requested interaction checks; observe resulting DOM,
rendered output, console/network diagnostics and relevant accessibility behavior.
A screenshot alone cannot establish a working form or current deployment version.

Keep target/version, action/expected/actual result and inspected evidence in the
operation report. Missing browser, setup, target or credentials leaves acceptance
unverified with a precise next owner. Do not install tools or change the deployment
without the actual assigned authority, and do not submit real production purchases
or unrelated messages to test a page. Failed observation alone does not authorize
rollback; apply the actual recovery policy.

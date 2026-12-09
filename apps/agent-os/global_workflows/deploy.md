---
title: "Deployment and release"
description: "Prepare and verify an authorized web, mobile, desktop, or package release."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Deployment and release

Identify the requested platform, project, version, environment, and authorized release destination. Use the repository's current release scripts, CI workflow, credentials, and provider configuration.

| Target | Preflight and evidence |
| --- | --- |
| Web | Run the project build and checks. Verify deployment target, configuration, and environment variables. |
| Mobile | Validate package ID, signing, build profile, version, and expected APK or bundle. |
| Desktop | Confirm operating system, architecture, signing, artifact names, and installation check. |
| Package | Inspect the final archive's files and metadata. Test installation from that archive in a clean environment. |

Before an authorized release, verify the target and list any destructive, irreversible, or user-visible effects. Report the version, public artifacts or destination, smoke checks, and any rollback details when the release is complete. Keep credentials and private local files out of artifacts and logs.

---
title: "Domain routing"
description: "Plan and verify path-based routing between independently deployed applications."
date: "2026-12-08"
category: guide
status: approved
tags: [workflow, agent-os, project]
author: "Agent OS"
---

# Domain routing

Map the source domain, destination deployment, and requested path prefix. For a marketing site with a separate dashboard, a routing table might look like this.

| Incoming path | Destination |
| --- | --- |
| `example.com/` | Marketing deployment |
| `example.com/app` and `example.com/app/*` | Dashboard deployment |

Use the gateway or hosting provider's documented path-rewrite configuration. Verify whether the upstream needs the prefix retained or stripped. Check nested routes, static assets, API paths, authentication redirects, callbacks, cookies, and direct navigation before changing DNS or production routing. Test both applications on the final domain and document how to restore the previous configuration.

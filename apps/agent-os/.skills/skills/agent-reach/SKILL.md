---
name: agent-reach
description: Use an existing Agent Reach CLI to search or read public pages and retrieve available captions through its anonymous backend.
---

# Agent Reach

Use the user's normal search and page-reading tools first. Use Agent Reach for a public source when the installed CLI can retrieve the requested content with its anonymous `public-web` backend.

## Check the installed CLI

Run `agent-reach channels` to see available channels and actions. Check the selected command's help for the anonymous backend before using it. If the command is unavailable on the machine, tell the user that the tool is required and continue with their available sources.

```sh
agent-reach channels
agent-reach web read https://example.org/ --backend public-web
```

Keep requests limited to the public content the user asked to read. If the anonymous backend cannot access it, report that limitation. Cite the original page and distinguish metadata or a preview from the complete source.

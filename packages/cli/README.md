# Agent OS CLI

Create a per-user workspace by running `agent-os install` from an installed CLI. The workspace lives under `~/.agent-os`. The command exits if that path already exists.

In the source repository, run `pnpm pack:cli` to stage the reviewed workspace files from `apps/agent-os/` and create a tarball in `dist/`.

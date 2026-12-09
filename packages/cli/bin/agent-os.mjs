#!/usr/bin/env node

import {
  constants,
  copyFileSync,
  lstatSync,
  mkdirSync,
  readFileSync,
  realpathSync,
  rmSync,
} from "node:fs";
import { homedir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = realpathSync(fileURLToPath(new URL("..", import.meta.url)));
const manifest = JSON.parse(readFileSync(join(root, "package.json"), "utf8"));
const usage = "Usage: agent-os install\n\nCreate an Agent OS workspace at ~/.agent-os.";

function install() {
  const target = join(homedir(), ".agent-os");
  const payload = join(root, "workspace");
  const paths = JSON.parse(readFileSync(join(root, "workspace-files.json"), "utf8"));
  const files = paths.map((path) => {
    const source = join(payload, path);
    if (!lstatSync(source).isFile() || realpathSync(source) !== source) {
      throw new Error(`Expected a regular release file: ${path}`);
    }
    const destination = join(target, path === "mcp.example.json" ? "mcp.json" : path);
    return { source, destination };
  });

  try {
    mkdirSync(target, { mode: 0o700 });
  } catch (error) {
    if (error.code === "EEXIST") {
      throw new Error(`A file or directory already exists at ${target}.`);
    }
    throw error;
  }

  try {
    for (const { source, destination } of files) {
      mkdirSync(dirname(destination), { recursive: true });
      copyFileSync(source, destination, constants.COPYFILE_EXCL);
    }
  } catch (error) {
    rmSync(target, { recursive: true, force: true });
    throw error;
  }

  console.log(`Agent OS workspace created at ${target}`);
}

const args = process.argv.slice(2);
try {
  if (args.length === 0 || (args.length === 1 && args[0] === "--help")) {
    console.log(usage);
  } else if (args.length === 1 && args[0] === "--version") {
    console.log(manifest.version);
  } else if (args.length === 1 && args[0] === "install") {
    install();
  } else {
    throw new Error(usage);
  }
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}

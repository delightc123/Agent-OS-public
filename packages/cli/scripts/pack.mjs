import { spawnSync } from "node:child_process";
import {
  constants,
  copyFileSync,
  lstatSync,
  mkdirSync,
  mkdtempSync,
  readFileSync,
  realpathSync,
  rmSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, posix, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const cliRoot = realpathSync(fileURLToPath(new URL("..", import.meta.url)));
const workspace = realpathSync(fileURLToPath(new URL("../../../apps/agent-os", import.meta.url)));
const workspaceFiles = JSON.parse(readFileSync(join(cliRoot, "workspace-files.json"), "utf8"));
const manifest = JSON.parse(readFileSync(join(cliRoot, "package.json"), "utf8"));
const archiveName = `${manifest.name.slice(1).replace("/", "-")}-${manifest.version}.tgz`;
const pnpmPath = process.env.npm_execpath;

function stageFile(root, entry, destination) {
  if (
    typeof entry !== "string" ||
    !entry ||
    entry.includes("\\") ||
    entry.includes(":") ||
    entry.split("/").some((part) => part === ".." || part === "." || !part) ||
    posix.isAbsolute(entry)
  ) {
    throw new Error(`Invalid package file path: ${entry}`);
  }

  const source = join(root, entry);
  if (!lstatSync(source).isFile() || realpathSync(source) !== source) {
    throw new Error(`Expected a regular package file: ${entry}`);
  }
  const target = join(destination, entry);
  mkdirSync(dirname(target), { recursive: true });
  copyFileSync(source, target, constants.COPYFILE_EXCL);
}

function pack(output) {
  const stage = mkdtempSync(join(tmpdir(), "agent-os-package-"));
  try {
    const packageDir = join(stage, "package");
    for (const file of ["bin/agent-os.mjs", "package.json", "workspace-files.json", "README.md"]) {
      stageFile(cliRoot, file, packageDir);
    }
    stageFile(realpathSync(join(cliRoot, "../..")), "LICENSE", packageDir);
    for (const file of workspaceFiles) {
      stageFile(workspace, file, join(packageDir, "workspace"));
    }

    const packArgs = ["pack", "--pack-destination", stage];
    const pnpmIsScript = /\.(?:c|m)?js$/i.test(pnpmPath);
    const result = pnpmIsScript
      ? spawnSync(process.execPath, [pnpmPath, ...packArgs], { cwd: packageDir, stdio: "inherit" })
      : spawnSync(pnpmPath, packArgs, { cwd: packageDir, stdio: "inherit" });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error("pnpm could not create the CLI package.");

    mkdirSync(output, { recursive: true });
    const archive = join(output, archiveName);
    copyFileSync(join(stage, archiveName), archive, constants.COPYFILE_EXCL);
    console.log(archive);
  } finally {
    rmSync(stage, { force: true, recursive: true });
  }
}

try {
  if (!pnpmPath || process.argv.length > 3) {
    throw new Error("Usage: pnpm pack:cli [output-directory]");
  }
  pack(resolve(process.argv[2] ?? "dist"));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}

// Added by mylo-2001 (2026-12-17): importing a package runs it, and the project may be untrusted. So Playwright is taken from
// this skill's folder or the global install; the project's own copy only with --project-playwright.
import { execSync } from "node:child_process";
import { realpathSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join, sep } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// Windows would otherwise run a program of the same name from the current folder.
process.env.NoDefaultCurrentDirectoryInExePath = "1";

export async function browserKit() {
  const skill = dirname(dirname(fileURLToPath(import.meta.url)));
  const inProject = process.argv.includes("--project-playwright");
  const bases = [join(inProject ? process.cwd() : skill, "noop.js")];
  if (!inProject) {
    try {
      bases.push(join(execSync("npm root -g", { cwd: dirname(process.execPath), encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim(), "noop.js"));
    } catch {}
  }
  for (const base of bases) {
    for (const name of ["playwright", "playwright-core"]) {
      try {
        const found = createRequire(base).resolve(name);
        // Node also looks in the folders above the skill, and those may be the project's.
        if (!inProject && base === bases[0] && !realpathSync(found).startsWith(realpathSync(skill) + sep)) continue;
        const kit = await import(pathToFileURL(found).href);
        const chromium = kit.chromium ?? kit.default?.chromium;
        if (chromium) return { chromium };
      } catch {}
    }
  }
  console.error("Playwright was not found. Run `npm install -g playwright` and `npx playwright install chromium`, or, if you trust this project, add --project-playwright to use its own copy.");
  process.exit(1);
}

// Playwright starts Chromium without its sandbox unless told otherwise. The flag is only for a container or root.
export const SANDBOX = { chromiumSandbox: !process.argv.includes("--allow-no-sandbox") };

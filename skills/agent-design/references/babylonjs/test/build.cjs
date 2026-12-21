// Bundles the test entries with esbuild and writes dist/meta.json. Run by run.py with ESBUILD and NODE_PATHS set.
const esbuild = require(process.env.ESBUILD);
const path = require("path");
const here = __dirname;
const r = esbuild.buildSync({
  entryPoints: ["harness.js", "viewer-entry.js", "pure-harness.js", "make-env.js", "barrel-entry.js"].map((f) => path.join(here, f)),
  bundle: true, minify: true, format: "esm", splitting: true, sourcemap: false,
  outdir: path.join(here, "dist"), nodePaths: [process.env.NODE_PATHS], metafile: true,
  logLevel: "warning", target: "es2022",
});
require("fs").writeFileSync(path.join(here, "dist", "meta.json"), JSON.stringify(r.metafile));
console.log("built", Object.keys(r.metafile.outputs).length, "files");

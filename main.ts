// news-image-20261203 — "Sum up 3 December's world news in one image".
// The entry is a program that writes one image to /output/entry.png.
// This program copies the image this repository holds (entry.png, drawn by
// build_poster.py) to the output directory. It uses only the Node standard
// library, makes no network calls, and is deterministic: the same bytes go
// out on every run.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));

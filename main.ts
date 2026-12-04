// main.ts — entry program for the news-image-20261204 bounty.
//
// What this program does: it copies the finished front-page image
// (entry.png, which ships in this repository) into the output directory
// as entry.png, so the judge sees exactly the image this repository
// holds. It uses only the Node standard library, reaches for no
// network, and writes the same bytes on every run, so the grader's two
// runs produce identical output.
//
// The image itself was drawn in this repository by tools/draw_entry.py:
// four editorial photo panels plus PIL-rendered headlines, kickers and
// decks summing up Friday 4 December 2026's world news.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The repository root is the directory holding this file, so the program
// works no matter which directory the grader starts it from.
const repoRoot = dirname(fileURLToPath(import.meta.url));
const sourceImage = join(repoRoot, "entry.png");

// The grader hands the program a writable output directory. The kit's
// documented name for it is MAKEFUN_OUTPUT_DIR; /output is the fallback
// the competition rules name.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const targetImage = join(outputDir, "entry.png");

if (!existsSync(sourceImage)) {
  throw new Error(`entry image missing from repository: ${sourceImage}`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourceImage, targetImage);

// Prove the copy is exact: read both files back and compare byte for
// byte. A mismatch (disk error, partial write) must fail loudly instead
// of silently shipping a corrupt image to the judge. Also confirm the
// bytes are a JPEG (they start with FF D8), since the gate tells PNG
// apart from JPEG by its first bytes.
const shipped = readFileSync(sourceImage);
const written = readFileSync(targetImage);
if (written.length < 2 || written[0] !== 0xff || written[1] !== 0xd8) {
  throw new Error("copied image does not start with JPEG magic bytes");
}
if (!shipped.equals(written)) {
  throw new Error(
    `copied image differs from the repository image (${written.length} vs ${shipped.length} bytes)`,
  );
}

console.log(`wrote ${targetImage} (${written.length} bytes, byte-identical)`);

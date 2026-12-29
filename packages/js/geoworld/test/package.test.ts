import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { test } from "node:test";

import { REPO } from "./helpers.js";

type Conditions = { require: { types: string } };

/**
 * TypeScript's legacy `node10` resolution ignores `exports`, so a subpath
 * such as `geoworld/node` finds its types only through `typesVersions`.
 */
test("every subpath export has a typesVersions entry for legacy resolution", async () => {
  const file = join(REPO, "packages", "js", "geoworld", "package.json");
  const pkg = JSON.parse(await readFile(file, "utf8")) as {
    exports: Record<string, Conditions | string>;
    typesVersions: { "*": Record<string, string[]> };
  };
  const subpaths = Object.entries(pkg.exports).filter(
    (entry): entry is [string, Conditions] => entry[0] !== "." && typeof entry[1] !== "string",
  );
  assert.deepEqual(
    subpaths.map(([path]) => path),
    ["./node"],
  );
  for (const [path, conditions] of subpaths) {
    assert.deepEqual(pkg.typesVersions["*"][path.slice(2)], [conditions.require.types]);
  }
});

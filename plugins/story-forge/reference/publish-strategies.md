# Publishing strategies: browser bridge and Chrome upload

Read by `sf-publish` only when the chosen strategy is `browser-bridge` or `browser-extension`. Paths are relative to the plugin root.

## Bridge from the design tool (`browser-bridge`)

Use it when the images are still in the design tool. Shipped adapter: Figma → Jira Cloud (`skills/sf-design-reader/scripts/browser_export_helpers.js` on the design side, `skills/sf-publish/scripts/tracker_bridge_jira.js` on the tracker side). Every helper returns `ok`; a step with `ok: false` is not done.

1. Open the ticket in Chrome on the tracker's site and inject `tracker_bridge_jira.js`. Run `__bridgeButton("<section link>")` and press the returned coordinates with a **real click** (Chrome blocks `window.open` without a user gesture). The design opens in a window that keeps the link back to the ticket tab.
2. In the design tab: inject `browser_export_helpers.js`, export with `__batch(list)` and poll `__progress()` until `ok: true` (finished, no errors, every export format restored).
3. `__bridge("<origin of the ticket tab>")`, then `await __sendAll()`; continue only with `ok: true`. Keys in `errors` (for example a ZIP instead of a PNG) are retried or go through `__fetch` and `decode_captures.py`.
4. In the ticket tab: `__received()` to check names, sizes and hashes; `await __upload("<KEY>", [names])` uploads only those and never repeats a name the ticket already has.
5. Write the description (see "Safety around the write") and close: `__verify` with `ok: true`, `__bridgeRemove()`, close the design window.

The bridge accepts messages only from the design tool's origin, only `NN-description.png` names and only real PNG files. To add another pair (another design tool or tracker), copy the tracker script, change the origin and the API calls, and open a pull request.

## Uploading with Claude in Chrome (`browser-extension`)

Why this route exists: the images live on disk, and the tracker needs them inside a web page (or through an API). Claude's app browser cannot put a file into a page, the connector may not upload attachments, and the network may not reach the tracker's API. Claude in Chrome's `file_upload` tool closes that gap without the user picking files.

1. Check the extension with `tabs_context_mcp`. If it is not connected, skip to the next strategy and tell the user that connecting it removes the manual step.
2. Open the ticket in Chrome on the tracker's own site and check the session from the page (Jira: `fetch('/rest/api/3/myself')` returns 200). If the site redirects to its sign-in page, ask the user to sign in in that tab and wait. Never type passwords.
3. Make the images readable by the session. `file_upload` accepts files in the session's workspace, not paths in the user's folders: use the PNGs the image step left in the workspace, or copy them first (for example with `device_stage_files`).
4. Inject a file input in the page (`<input type="file" multiple accept="image/png" id="sf-upload">`), find it with `find`, and call `file_upload` with its `ref`, the page `origin` and the workspace paths. Call it on its own, not inside `browser_batch`; it takes at most 3.8 MB per call, so split larger sets.
5. Before uploading, read `input.files` in the page and compare name, size and SHA-256 of each file with the originals. Stop if anything is missing or different.
6. From the same tab, upload each file with the tracker's attachments API and write the description with each image under its criterion (see the tracker notes). Verify, then remove the injected input.


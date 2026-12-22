# Security and privacy notes

## Review before installing

Review all actions in the imported shortcuts, including any network requests, shell commands, file actions, permissions, external services and destinations. The shared iCloud pages identify the shortcuts; this repository has not audited their internal actions.

## Original iPhone helper

- The supplied Python file is archived unchanged. Its source contains no hardcoded credentials or API keys identified during review.
- The helper recursively deletes **everything** inside its staging directory (`~/Documents/dl_out`) before downloading and for the `clean` command. Never store original files or valuable media there. Check the output location and move your saved media promptly.
- The URL and format arguments are passed to an external command without explicit input validation. Use only trusted HTTP(S) media links from the intended workflow and known menu-selected modes, never arbitrary command-like input or untrusted automation data.
- The `update` command modifies the executing Python environment by running pip. Use it only intentionally in a compatible environment; review upstream package releases.
- The error log may contain excerpts of subprocess errors and may reveal URL or local-path details. Inspect and redact it before sharing.
- The format menu, origin and audio modes use fallbacks. A requested extension or format is not guaranteed.
- Avoid simultaneous runs because the helper shares a single staging directory.

## Potential future hardening

Use strict URL validation, option-boundary separation for subprocess arguments, a per-run temporary directory with bounded cleanup, structured downloader output rather than text parsing, and explicit format guarantees. These changes need testing before replacing the working iPhone integration.

## Reporting

Report an issue with a sanitized error description, device/OS version and shortcut edition. Do not include private media links, credentials, cookies, access tokens, downloaded files or personal information. For a sensitive flaw, use a private contact method rather than posting details publicly.

Use only permitted media. Do not bypass DRM or access controls.

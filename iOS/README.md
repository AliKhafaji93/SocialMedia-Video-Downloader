# Download ALi Pro — iPhone

[Import Download ALi Pro from iCloud](https://www.icloud.com/shortcuts/c396344b028d474593064ae54f2851f1)

## Setup

1. Open the link on the iPhone in Safari and review the shortcut before adding it to Apple Shortcuts.
2. The provided helper is [`dl_ios.py`](dl_ios.py). Place it where the Python-running action in your installed shortcut expects it. The exact execution app and path are device-dependent; inspect the imported shortcut's actions rather than guessing or overwriting existing files.
3. The helper needs a compatible Python environment with a callable `yt-dlp` command on its PATH. Check the [upstream dependency documentation](https://github.com/yt-dlp/yt-dlp#dependencies). FFmpeg and FFprobe may be needed for cases with separate audio and video streams. Compatibility of these tools with a particular iOS execution app must be confirmed on-device.
4. Review any network and filesystem permissions. Start with a link that you own or are authorized to download.
5. Check the resulting file and move it out of temporary staging before another run.

## Helper protocol

| Arguments after script name | Behavior |
| --- | --- |
| A trusted media URL (or URL followed by `formats`) | List available menu options |
| URL followed by `original` | Prefer a combined original file; may merge streams |
| URL followed by `audio_m4a` | Prefer M4A audio; fallback may be another format |
| URL followed by a menu format ID | Request that format with fallbacks |
| `clean` | Clear all contents from the staging folder |
| `update` | Run pip to update yt-dlp in the executing Python environment |

The menu lines are delimited as `mode|label`. Successful downloads print `OK:<filename>`; failures print `ERR:<message>` and may write the error log.

## Local files

- Temporary staging: `~/Documents/dl_out` (under the executing Python environment's home).
- Latest logged error: `~/Documents/dl_err.txt`.

**Do not keep irreplaceable files in the staging folder.** It is cleared recursively at the beginning of the normal download path and by the cleanup command. The original helper is retained without changes to preserve the author's known integration. See [security notes](../SECURITY.md).

The author reports successful use on their own iPhone. The repository tests are synthetic and do not prove that arbitrary services or devices work.

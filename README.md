# Download ALi

**Apple Shortcuts for iPhone and Mac · Created by Ali Hussein Sahib Khafaji**

A pair of media-saving workflows for personal, authorized downloads, plus the original Python helper used by the iPhone edition.

[العربية](docs/README.ar.md) · [iPhone setup](iOS/README.md) · [Mac setup](macOS/README.md) · [Security notes](SECURITY.md)

## Install the shortcuts

| Edition | Platform | Import from iCloud |
| --- | --- | --- |
| **Download ALi Pro** | iPhone (iOS) | [Add Shortcut](https://www.icloud.com/shortcuts/c396344b028d474593064ae54f2851f1) |
| **Download ALi** | Mac (macOS) | [Add Shortcut](https://www.icloud.com/shortcuts/04b99bbd90d042b89565fae2f6952678) |

The iPhone edition uses the accompanying Python helper, [`dl_ios.py`](iOS/dl_ios.py). The Mac edition is distributed as the author's shared shortcut; no separate programming file was supplied or added.

Open the appropriate iCloud link in Safari on your Apple device, review the shortcut's actions and permissions, and add it to the Shortcuts app. Follow the platform-specific setup guide. Importing a shortcut may not install its external dependencies.

## iPhone helper features

- Format discovery through yt-dlp, with site and resolution labels where available.
- Original-file, audio-preferred and selected-format download modes.
- Single-item requests rather than playlists.
- Local output and error reporting for shortcut integration.
- A manually requested yt-dlp update command.

The available formats and supported services depend on the installed tool, website behavior and media permissions. The helper recognizes YouTube, Instagram, TikTok, Facebook and X labels; recognition does not guarantee a successful download.

> [!WARNING]
> The original iPhone helper clears **all files and subdirectories** within its own `~/Documents/dl_out` folder before a download and when the cleanup command is invoked. This is a temporary staging folder: move any files you wish to keep elsewhere first. Use only trusted HTTP(S) media URLs and menu-selected modes. Review [security notes](SECURITY.md) before running.

## Repository contents

| Path | Purpose |
| --- | --- |
| `iOS/dl_ios.py` | Original author-supplied Python helper, unchanged |
| `iOS/README.md` | iPhone setup and helper interface |
| `macOS/README.md` | Mac shortcut import instructions |
| `docs/README.ar.md` | Arabic-language guide |
| `tests/test_ios.py` | Isolated tests with a synthetic yt-dlp substitute |
| `SECURITY.md` | Privacy and safety notes |
| `CHANGELOG.md` | Repository publication history |

## Verification

The author reports the original shortcuts working on their own devices. The Python source was parsed successfully and the format-listing, download-response, cleanup, and error-log paths were exercised using a temporary home directory and a mock downloader. No real media was downloaded by these tests.

Run the offline smoke tests on a POSIX development machine with Python 3:

```bash
python3 -m unittest discover -s tests -v
```

The test suite does not establish real service compatibility or verify the contents of the shared iCloud workflows. The shortcuts must be reviewed and tested on actual iPhone and Mac devices.

## Responsible use

Only download content you own, have permission to save, or may otherwise lawfully download under the applicable terms. Do not use this project to bypass access controls, DRM, or restrictions on copyrighted content. Do not share login credentials, cookies, private URLs, or downloaded media in issues.

## References and credits

- [Apple Shortcuts User Guide (iPhone)](https://support.apple.com/guide/shortcuts/share-shortcuts-apdf01f8c054/ios)
- [Apple Shortcuts User Guide (Mac)](https://support.apple.com/guide/shortcuts-mac/share-shortcuts-apdf01f8c054/mac)
- [yt-dlp project and dependency documentation](https://github.com/yt-dlp/yt-dlp)
- [Developer profile](https://github.com/AliKhafaji93)

Download ALi is an independent project, not affiliated with Apple or the listed social platforms. No redistribution license for the author's files has been selected; third-party dependencies retain their own licenses.

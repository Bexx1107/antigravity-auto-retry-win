# Antigravity Auto-Retry

Automatically clicks the **Retry** button when Antigravity's agent crashes. No more babysitting your sessions.

![How it works](https://img.shields.io/badge/how-JS%20injection%20into%20Electron%20app-blue)

## How It Works

Two small JavaScript files get injected into Antigravity's Electron app. They scan the DOM every 500ms for buttons containing "Retry" or "Try Again" and auto-click them. That's it.

Based on [mewmewwow/auto_retry_antigravity](https://github.com/mewmewwow/auto_retry_antigravity) (macOS) — this repo adds **Windows support**.

## Quick Start (Windows)

### Install

1. **Close Antigravity**
2. Run the install script:
   ```
   python install.py
   ```
   Or double-click `install.bat`
3. **Restart Antigravity**
4. You'll see an "installation modified" warning — that's normal, dismiss it

### Uninstall

1. Close Antigravity
2. Run:
   ```
   python install.py --uninstall
   ```
   Or double-click `uninstall.bat`
3. Restart Antigravity

### After Antigravity Updates

Updates overwrite the injected files. Just re-run `install.bat` after updating.

## What Gets Modified

The install script:
- **Backs up** `workbench.html` and `cascade-panel.html` (as `.bak` files)
- **Copies** `auto-retry.js` and `auto-retry-panel.js` into the app directories
- **Injects** a `<script>` tag into both HTML files

Files modified:
```
%LOCALAPPDATA%\Programs\Antigravity\resources\app\out\vs\code\electron-browser\workbench\workbench.html
%LOCALAPPDATA%\Programs\Antigravity\resources\app\extensions\antigravity\cascade-panel.html
```

## How to Verify It's Working

1. Open DevTools in Antigravity: `Ctrl+Shift+I`
2. Check the Console tab — you should see:
   ```
   [Auto-Retry] Workbench watcher active
   ```
3. When an agent error occurs, you'll see:
   ```
   [Auto-Retry] Clicked: retry
   ```

## Files

| File | Purpose |
|------|---------|
| `auto-retry.js` | Injected into workbench — scans DOM + shadow DOMs + iframes |
| `auto-retry-panel.js` | Injected into agent panel iframe |
| `install.py` | Install/uninstall script (backs up originals) |
| `install.bat` | One-click install |
| `uninstall.bat` | One-click uninstall |

## macOS

For macOS, check the original: [mewmewwow/auto_retry_antigravity](https://github.com/mewmewwow/auto_retry_antigravity)

## ⚠️ Notes

- Modifying the app bundle triggers Antigravity's "installation modified" warning
- Antigravity updates will overwrite the injected files — re-run the install script
- Failed retries still consume token quota — the agent may keep failing for the same reason

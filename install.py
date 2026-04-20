"""
Install Auto-Retry into Antigravity (Windows)
==============================================
Injects auto-retry scripts into Antigravity's workbench and panel HTML.
Based on: https://github.com/mewmewwow/auto_retry_antigravity

Usage: python install.py
       python install.py --uninstall
"""

import shutil
import sys
from pathlib import Path

# --- Paths ---

APPDATA = Path.home() / "AppData" / "Local" / "Programs" / "Antigravity"
WB_DIR = APPDATA / "resources" / "app" / "out" / "vs" / "code" / "electron-browser" / "workbench"
PANEL_DIR = APPDATA / "resources" / "app" / "extensions" / "antigravity"

WB_HTML = WB_DIR / "workbench.html"
PANEL_HTML = PANEL_DIR / "cascade-panel.html"

SRC_DIR = Path(__file__).parent
SRC_WB_JS = SRC_DIR / "auto-retry.js"
SRC_PANEL_JS = SRC_DIR / "auto-retry-panel.js"

SCRIPT_TAG_WB = '<script src="auto-retry.js"></script>'
SCRIPT_TAG_PANEL = '<script src="auto-retry-panel.js"></script>'

# --- Install ---

def install():
    print()
    print("  === Installing Auto-Retry into Antigravity ===")
    print()

    if not APPDATA.exists():
        print(f"  [X] Antigravity not found at: {APPDATA}")
        return False

    for f, name in [(WB_HTML, "workbench.html"), (PANEL_HTML, "cascade-panel.html"),
                     (SRC_WB_JS, "auto-retry.js"), (SRC_PANEL_JS, "auto-retry-panel.js")]:
        if not f.exists():
            print(f"  [X] Not found: {f}")
            return False

    # 1. Backup originals
    for html, name in [(WB_HTML, "workbench.html"), (PANEL_HTML, "cascade-panel.html")]:
        bak = html.with_suffix(".html.bak")
        if not bak.exists():
            shutil.copy2(html, bak)
            print(f"  [BACKUP] {name} -> {name}.bak")
        else:
            print(f"  [BACKUP] {name}.bak already exists")

    # 2. Copy JS files to Antigravity dirs
    shutil.copy2(SRC_WB_JS, WB_DIR / "auto-retry.js")
    print(f"  [COPY] auto-retry.js -> workbench/")

    shutil.copy2(SRC_PANEL_JS, PANEL_DIR / "auto-retry-panel.js")
    print(f"  [COPY] auto-retry-panel.js -> antigravity/")

    # 3. Inject <script> tags
    wb = WB_HTML.read_text(encoding="utf-8")
    if "auto-retry.js" not in wb:
        wb = wb.replace("</html>", f'{SCRIPT_TAG_WB}\n</html>')
        WB_HTML.write_text(wb, encoding="utf-8")
        print(f"  [INJECT] Added script tag to workbench.html")
    else:
        print(f"  [OK] workbench.html already patched")

    panel = PANEL_HTML.read_text(encoding="utf-8")
    if "auto-retry-panel.js" not in panel:
        panel = panel.replace("</body>", f'  {SCRIPT_TAG_PANEL}\n  </body>')
        PANEL_HTML.write_text(panel, encoding="utf-8")
        print(f"  [INJECT] Added script tag to cascade-panel.html")
    else:
        print(f"  [OK] cascade-panel.html already patched")

    print()
    print("  DONE! Restart Antigravity now.")
    print()
    print("  NOTE: You may see an 'installation modified' warning - that's expected.")
    print("  NOTE: Re-run this script after Antigravity updates.")
    print()
    return True


# --- Uninstall ---

def uninstall():
    print()
    print("  === Uninstalling Auto-Retry from Antigravity ===")
    print()

    for html, name in [(WB_HTML, "workbench.html"), (PANEL_HTML, "cascade-panel.html")]:
        bak = html.with_suffix(".html.bak")
        if bak.exists():
            shutil.copy2(bak, html)
            print(f"  [RESTORE] {name} from backup")
        else:
            print(f"  [WARN] No backup for {name}")

    for d, f in [(WB_DIR, "auto-retry.js"), (PANEL_DIR, "auto-retry-panel.js")]:
        p = d / f
        if p.exists():
            p.unlink()
            print(f"  [DELETE] {f}")

    print()
    print("  DONE! Restart Antigravity.")
    print()


# --- CLI ---

if __name__ == "__main__":
    if "--uninstall" in sys.argv:
        uninstall()
    else:
        install()

---
name: fix-offscreen-window
description: Finds and resets saved window geometry so a Windows app opens on the primary display again. Use when the user says an app opens off-screen, on the wrong monitor, or can't be found on screen.
---

# Fix an off-screen window

Windows only.
Many desktop apps save their last window position in a JSON file.
When a monitor is unplugged, that saved position can point at a screen that no longer exists.

## Check that the app is closed first

Most GUI apps rewrite their config on exit, so an edit made while the app is open is lost.

1. Run `Get-Process | Where-Object { $_.Name -like "*<appname>*" }`.
2. If it is running, stop and ask the user to close it.
3. Continue only when no process is found.

## Find the file

Try the app name in its exact case, in lowercase, and with and without spaces.

```powershell
$app = "<AppName>"
$locations = "$env:APPDATA\$app", "$env:LOCALAPPDATA\$app", "$env:USERPROFILE\.$($app.ToLower())"
$locations | Where-Object { Test-Path $_ } | ForEach-Object {
    Get-ChildItem -Path $_ -Recurse -Filter *.json -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
}
```

Check these names first: `window-state.json`, `window-1.json`, `preferences.json`, `settings.json`, `config.json`, `app-state.json`, `state.json`.
Skip `package.json`, `manifest.json`, `node_modules`, and cache or binary files.

Look for these keys: `x`, `y`, `width`, `height`, `bounds`, `windowBounds`, `displayBounds`, `windowState`, `isMaximized`.

Signs of an off-screen position:
- `y` is a large negative number: the missing monitor was above.
- `x` is a large negative number: the missing monitor was to the left.
- `x` or `y` is larger than the current desktop: the missing monitor was to the right or below.

## Fix it

1. Show the user the file path and the matching JSON before changing anything, and wait for a yes.
2. Back up the file: `Copy-Item "<file>.json" "<file>.json.bak"`.
3. Set `x` and `y` to `0`, or to `null` if the app uses null for "place automatically".
4. Leave size, maximized state and every unrelated key alone.
5. Ask the user to open the app again.

```json
// before
"windowBounds": { "x": 705, "y": -987, "width": 1467, "height": 772 }
// after
"windowBounds": { "x": 0, "y": 0, "width": 1467, "height": 772 }
```

## If nothing is found

Say so, and do not guess.
The app may use the registry, a database file, or a folder with a different brand name.
Never edit the registry for this.

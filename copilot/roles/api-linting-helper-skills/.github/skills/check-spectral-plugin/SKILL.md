---
name: check-spectral-plugin
description: detects which IDE or editor the user is currently working in, checks if the Stoplight Spectral plugin is installed, and reports the result clearly
---
# SKILL: checkSpectralPlugIn

## Purpose
This skill detects the current IDE or editor and checks whether the **Stoplight Spectral** plugin (`stoplight.spectral`) is installed and available. It reports the result including IDE-specific availability notes.

## Trigger
Use this skill when the user asks questions like:
- "Is the Spectral plugin available?"
- "Is Stoplight Spectral installed?"
- "Check for SpectralPlugIn"
- "Do I have the Spectral linter extension installed?"
- or when plugin-specific advice needs to be tailored to the user's environment.

## Instructions for Copilot

When this skill is invoked, perform the following checks **in order**:

---

### Step 1: Detect the IDE via environment context clues

Use the available context signals to identify the IDE:

| Signal | IDE |
|---|---|
| `vscode` in process name or environment variable `TERM_PROGRAM=vscode` | Visual Studio Code |
| `VSCODE_PID` or `VSCODE_IPC_HOOK` environment variable present | Visual Studio Code |
| `cursor` in process name or `CURSOR_*` env vars present | Cursor |
| `JETBRAINS_IDE` env var or process names like `idea`, `webstorm`, `pycharm`, `rider`, `goland`, `clion`, `phpstorm`, `rubymine`, `datagrip`, `appcode` | JetBrains IDE (specify which one) |
| `ECLIPSE_HOME` env var or process name `eclipse` | Eclipse |
| Process name `code-insiders` | Visual Studio Code Insiders |
| Process name `windsurf` | Windsurf |
| `NEOVIM` env var or process name `nvim` | Neovim |
| Process name `vim` | Vim |
| Process name `emacs` | Emacs |
| Process name `sublime_text` | Sublime Text |
| `VisualStudio` in process name or `VSAPPIDNAME` env var | Visual Studio (Microsoft) |
| Process name `zed` | Zed |

---

### Step 2: Check OS-specific process list

Depending on the OS, run the appropriate command to list running processes and identify the editor:

**Windows (PowerShell):**
```powershell
Get-Process | Where-Object { $_.Name -match "code|cursor|idea|webstorm|pycharm|rider|goland|clion|eclipse|sublime|nvim|vim|emacs|windsurf|zed|devenv" } | Select-Object Name, Id | Format-Table -AutoSize
```

**macOS / Linux (bash/zsh):**
```bash
ps aux | grep -iE "code|cursor|idea|webstorm|pycharm|rider|goland|clion|eclipse|sublime|nvim|vim|emacs|windsurf|zed|devenv" | grep -v grep
```

---

### Step 3: Check environment variables

```powershell
# Windows
Get-ChildItem Env: | Where-Object { $_.Name -match "VSCODE|CURSOR|JETBRAINS|ECLIPSE|TERM_PROGRAM|VSAPPIDNAME" }
```

```bash
# macOS / Linux
env | grep -iE "VSCODE|CURSOR|JETBRAINS|ECLIPSE|TERM_PROGRAM|VSAPPIDNAME"
```

---

### Step 4: Check for the Stoplight Spectral plugin — IDE-specific logic

#### If the detected IDE is **Visual Studio Code** (or VS Code Insiders or Cursor):

Check whether the Stoplight Spectral extension (`stoplight.spectral`) is installed by running:

**Windows (PowerShell):**
```powershell
code --list-extensions | Select-String -Pattern "stoplight.spectral"
```

**macOS / Linux (bash/zsh):**
```bash
code --list-extensions | grep -i "stoplight.spectral"
```

For VS Code Insiders, replace `code` with `code-insiders`.

- If the command returns `stoplight.spectral`, the plugin **is installed**.
- If the output is empty, the plugin **is NOT installed**.
  - Provide the following installation hint:
    > Install via VS Code Marketplace: [Stoplight Spectral](https://marketplace.visualstudio.com/items?itemName=stoplight.spectral)  
    > Or run in terminal: `code --install-extension stoplight.spectral`

#### If the detected IDE is **IntelliJ IDEA** or any other **JetBrains IDE**:

> **No Stoplight Spectral plugin is available for JetBrains / IntelliJ IDEs.**  
> The Stoplight Spectral linter is only natively supported as a VS Code extension.  
> As an alternative, Spectral can be run from the command line via the Spectral CLI:  
> `npm install -g @stoplight/spectral-cli`  
> `spectral lint your-api.yaml --ruleset your-ruleset.yaml`

#### If the detected IDE is any **other editor** (Eclipse, Vim, Neovim, Emacs, Sublime Text, Zed, Windsurf, etc.):

> **No official Stoplight Spectral plugin is available for `<IDE Name>`.**  
> Use the Spectral CLI as an alternative:  
> `npm install -g @stoplight/spectral-cli`  
> `spectral lint your-api.yaml --ruleset your-ruleset.yaml`

---

### Step 5: Report the combined result

After gathering the information, answer in the following format:

> **Detected IDE:** `<IDE Name>`  
> **Version (if available):** `<version>`  
> **OS:** `<operating system>`  
> **Confidence:** High / Medium / Low  
> **How detected:** `<brief explanation of which signal was used>`
>
> **Stoplight Spectral Plugin:**  
> - **Available for this IDE:** Yes / No  
> - **Installed:** Yes / No / Not applicable  
> - **Extension ID:** `stoplight.spectral` *(VS Code only)*  
> - **Note:** `<any relevant install hint or alternative>`

---

If no IDE can be determined, report:

> **Detected IDE:** Unknown  
> **Reason:** No matching process or environment variable found.  
> **Suggestion:** Please share the output of the process-list command above so I can help identify your editor.

---

## Example Output — VS Code, plugin installed

> **Detected IDE:** Visual Studio Code  
> **Version (if available):** 1.97.2  
> **OS:** Windows 11  
> **Confidence:** High  
> **How detected:** Environment variable `VSCODE_PID` is present and process `code.exe` is running.
>
> **Stoplight Spectral Plugin:**  
> - **Available for this IDE:** Yes  
> - **Installed:** Yes  
> - **Extension ID:** `stoplight.spectral`  
> - **Note:** Plugin is active and ready to lint OpenAPI specifications.

## Example Output — IntelliJ IDEA

> **Detected IDE:** IntelliJ IDEA  
> **Version (if available):** 2024.3  
> **OS:** Windows 11  
> **Confidence:** High  
> **How detected:** Process `idea64.exe` is running.
>
> **Stoplight Spectral Plugin:**  
> - **Available for this IDE:** No  
> - **Installed:** Not applicable  
> - **Extension ID:** N/A  
> - **Note:** No Stoplight Spectral plugin exists for JetBrains IDEs. Use the Spectral CLI instead: `npm install -g @stoplight/spectral-cli`

---

## Notes
- This skill works best when Copilot has access to terminal output or environment context.
- On systems where process inspection is restricted, confidence may be lower.
- If multiple IDEs are detected (e.g., VS Code + Cursor running simultaneously), list all of them and check the Spectral plugin for each VS Code-based IDE separately.
- The Stoplight Spectral extension ID is `stoplight.spectral` and is published on the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=stoplight.spectral).

---
name: check-ide
description: detects which IDE or editor the user is currently working in and reports it clearly
---
# SKILL: checkIDE

## Purpose
This skill detects which IDE or editor the user is currently working in and reports it clearly.

## Trigger
Use this skill when the user asks questions like:
- "Which IDE am I using?"
- "What editor is this?"
- "Check my IDE"
- or when IDE-specific advice needs to be tailored to the user's environment.

## Instructions for Copilot

When this skill is invoked, perform the following checks **in order** and report the first match:

### 1. Check environment context clues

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

### 2. Check OS-specific process list

Depending on the OS, run the appropriate command to list running processes and identify the editor:

**Windows (PowerShell):**
```powershell
Get-Process | Where-Object { $_.Name -match "code|cursor|idea|webstorm|pycharm|rider|goland|clion|eclipse|sublime|nvim|vim|emacs|windsurf|zed|devenv" } | Select-Object Name, Id | Format-Table -AutoSize
```

**macOS / Linux (bash/zsh):**
```bash
ps aux | grep -iE "code|cursor|idea|webstorm|pycharm|rider|goland|clion|eclipse|sublime|nvim|vim|emacs|windsurf|zed|devenv" | grep -v grep
```

### 3. Check environment variables

```powershell
# Windows
Get-ChildItem Env: | Where-Object { $_.Name -match "VSCODE|CURSOR|JETBRAINS|ECLIPSE|TERM_PROGRAM|VSAPPIDNAME" }
```

```bash
# macOS / Linux
env | grep -iE "VSCODE|CURSOR|JETBRAINS|ECLIPSE|TERM_PROGRAM|VSAPPIDNAME"
```

### 4. Report the result

After gathering the information, answer in the following format:

> **Detected IDE:** `<IDE Name>`  
> **Version (if available):** `<version>`  
> **OS:** `<operating system>`  
> **Confidence:** High / Medium / Low  
> **How detected:** `<brief explanation of which signal was used>`

If no IDE can be determined, report:

> **Detected IDE:** Unknown  
> **Reason:** No matching process or environment variable found.  
> **Suggestion:** Please share the output of the process-list command above so I can help identify your editor.

## Example Output

> **Detected IDE:** Visual Studio Code  
> **Version (if available):** 1.97.2  
> **OS:** Windows 11  
> **Confidence:** High  
> **How detected:** Environment variable `VSCODE_PID` is present and process `code.exe` is running.

## Notes
- This skill works best when Copilot has access to terminal output or environment context.
- On systems where process inspection is restricted, confidence may be lower.
- If multiple IDEs are detected (e.g., VS Code + Cursor running simultaneously), list all of them.

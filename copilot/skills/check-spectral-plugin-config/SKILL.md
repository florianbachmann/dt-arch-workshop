---
name: check-spectral-plugin-config
description: validates the Stoplight Spectral plugin configuration in VS Code, specifically checks if spectral.rulesetFile is defined, and warns the user if it is missing
---
# SKILL: check-spectral-plugin-config

## Purpose
This skill validates the configuration of the **Stoplight Spectral** VS Code extension (`stoplight.spectral`). It assumes VS Code is the active IDE and the plugin is already installed. The skill checks whether `spectral.rulesetFile` is defined in the workspace or user settings and issues a clear warning if it is missing.

## Trigger
Use this skill when the user asks questions like:
- "Is the Spectral plugin configured correctly?"
- "Check the Spectral plugin configuration"
- "Is my Spectral ruleset configured?"
- "Why is Spectral not linting anything?"
- or when troubleshooting Spectral linting issues in the current workspace.

## Instructions for Copilot

When this skill is invoked, perform the following checks **in order**:

---

### Step 1: Check workspace settings (`.vscode/settings.json`)

Use the VS Code Copilot tools to check the workspace settings file:

1. Use `file_search` with the pattern `.vscode/settings.json` to verify the file exists in the workspace.
2. If found, use `grep_search` with the query `spectral.rulesetFile` and `includePattern` set to `.vscode/settings.json` to check whether the key is defined.
3. If the key is found, use `read_file` on `.vscode/settings.json` to extract the exact configured value.

> **Do not use terminal commands for this step.** The `file_search`, `grep_search`, and `read_file` tools are more reliable in the Copilot context and avoid terminal output parsing issues.

---

### Step 2: Check user settings (fallback)

If no workspace setting is found, check the VS Code user settings file using `run_in_terminal` (with `isBackground: false`) and immediately read the output. Use the following OS-specific commands:

**Windows (PowerShell):**
```powershell
$f = "$env:APPDATA\Code\User\settings.json"; if (Test-Path $f) { $m = Select-String -Path $f -Pattern 'spectral.rulesetFile'; if ($m) { Write-Output "USER_FOUND: $($m.Line.Trim())" } else { Write-Output 'USER_NOT_SET' } } else { Write-Output 'USER_FILE_NOT_FOUND' }
```

**macOS (zsh):**
```bash
f="$HOME/Library/Application Support/Code/User/settings.json"; [ -f "$f" ] && (grep -i 'spectral.rulesetFile' "$f" || echo 'USER_NOT_SET') || echo 'USER_FILE_NOT_FOUND'
```

**Linux (bash/zsh):**
```bash
f="$HOME/.config/Code/User/settings.json"; [ -f "$f" ] && (grep -i 'spectral.rulesetFile' "$f" || echo 'USER_NOT_SET') || echo 'USER_FILE_NOT_FOUND'
```

> **Important:** After running the command, the terminal output **must be read and evaluated** before proceeding. Parse the output for `USER_FOUND`, `USER_NOT_SET`, or `USER_FILE_NOT_FOUND` to determine the result. Do **not** skip this evaluation or mark this step as `➖ Not checked` if the command was executed.

---

### Step 3: Verify the ruleset file exists on disk

Use the VS Code Copilot `file_search` tool to verify that the file referenced in `spectral.rulesetFile` exists in the workspace:

1. Extract the filename from the configured `spectral.rulesetFile` value (e.g., `gapi-linter-rules.spectral-v2.12.0-beta.yaml`).
2. Use `file_search` with the exact filename as the query pattern.
3. If the file is found in the workspace root or at the configured path, the ruleset exists. If no result is returned, the file is missing.

> **Do not use terminal commands for this step.** The `file_search` tool is more reliable in the Copilot context for verifying file existence within the workspace.

---

### Step 4: Evaluate the result

| Scenario | Action |
|---|---|
| `spectral.rulesetFile` is set in workspace settings and file exists | ✅ Report the configured value — everything is correct |
| `spectral.rulesetFile` is set in workspace settings but file does not exist | 🚨 **Warn** — path is broken |
| `spectral.rulesetFile` is set in user settings only | ⚠️ Warn — user-level only, recommend workspace-level |
| `spectral.rulesetFile` is **not set anywhere** | 🚨 **Issue a clear warning** (see below) |

#### 🚨 Warning — No ruleset configured

If `spectral.rulesetFile` is not defined anywhere, output the following warning:

> **⚠️ WARNING: No Spectral ruleset configured!**
>
> The `spectral.rulesetFile` setting is **not defined** in your workspace (`.vscode/settings.json`) or user settings.  
> Without a ruleset, the Stoplight Spectral extension **will not lint your API specification files**.
>
> **How to fix:**  
> Add the following to your workspace's `.vscode/settings.json`:
> ```json
> {
>   "spectral.rulesetFile": "./your-ruleset.yaml"
> }
> ```
> Replace `./your-ruleset.yaml` with the path to your ruleset file relative to the workspace root.  
> Example for G-API linting: `"spectral.rulesetFile": "./gapi-linter-rules.spectral-v2.12.0-beta.yaml"`

#### 🚨 Warning — Ruleset file not found on disk

If `spectral.rulesetFile` is set but the file does not exist:

> **⚠️ WARNING: Spectral ruleset file not found!**
>
> The setting `spectral.rulesetFile` is configured as `<value>`, but the file does **not exist** at that path.  
> Spectral will fail silently and not lint your files.
>
> **How to fix:**  
> Verify the path is correct relative to the workspace root and that the ruleset file is present.

---

### Step 5: Report the result

Answer in the following format:

> **IDE:** Visual Studio Code *(assumed)*  
> **Plugin:** `stoplight.spectral` *(assumed installed)*
>
> **Spectral Configuration:**
> - **`spectral.rulesetFile` (workspace `.vscode/settings.json`):** `<value>` / ❌ Not set
> - **`spectral.rulesetFile` (user settings):** `<value>` / ❌ Not set
> - **Ruleset file exists on disk:** ✅ Yes / ❌ No / ➖ Not checked
> - **Status:** ✅ Configured / ⚠️ User-level only / 🚨 NOT CONFIGURED — linting will not work!
> - **Note:** `<any relevant hint or warning>`

---

## Example Output — Ruleset configured correctly

> **IDE:** Visual Studio Code *(assumed)*  
> **Plugin:** `stoplight.spectral` *(assumed installed)*
>
> **Spectral Configuration:**
> - **`spectral.rulesetFile` (workspace):** `./gapi-linter-rules.spectral-v2.12.0-beta.yaml`
> - **`spectral.rulesetFile` (user settings):** ❌ Not set
> - **Ruleset file exists on disk:** ✅ Yes
> - **Status:** ✅ Configured — Spectral is active and linting with the configured ruleset.

---

## Example Output — No ruleset configured

> **IDE:** Visual Studio Code *(assumed)*  
> **Plugin:** `stoplight.spectral` *(assumed installed)*
>
> **Spectral Configuration:**
> - **`spectral.rulesetFile` (workspace):** ❌ Not set
> - **`spectral.rulesetFile` (user settings):** ❌ Not set
> - **Ruleset file exists on disk:** ➖ Not checked
> - **Status:** 🚨 NOT CONFIGURED — linting will not work!
>
> ⚠️ **WARNING:** No Spectral ruleset configured! Add the following to `.vscode/settings.json`:
> ```json
> {
>   "spectral.rulesetFile": "./your-ruleset.yaml"
> }
> ```

---

## Notes
- The `spectral.rulesetFile` setting should be defined at workspace level (`.vscode/settings.json`). **Workspace-level is strongly recommended** to ensure all contributors use the same ruleset.
- If the referenced ruleset file does not exist on disk, Spectral will fail silently — always verify the path is correct and relative to the workspace root.
- This skill assumes VS Code is already detected as the active IDE and `stoplight.spectral` is installed. Use the `check-spectral-plugin` skill first if those preconditions are not yet confirmed.

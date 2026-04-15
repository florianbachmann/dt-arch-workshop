---
name: configure-spectral-plugin
description: configures the Stoplight Spectral plugin in VS Code, specifically sets spectral.rulesetFile and enables the plugin.
---
# SKILL: configure-spectral-plugin

## Purpose
This skill configures the **Stoplight Spectral** VS Code extension (`stoplight.spectral`) for the current workspace. It searches the workspace for linter ruleset files matching `*.spectral*.yaml`, determines which one to use, and writes the correct configuration into `.vscode/settings.json`, setting both `spectral.rulesetFile` and `spectral.enable`.

## Trigger
Use this skill when the user asks questions like:
- "Configure the Spectral plugin"
- "Set up the Spectral linter"
- "Configure spectral.rulesetFile for me"
- `/configure-spectral-plugin`
- or any request to activate or configure the Stoplight Spectral extension in the current workspace.

---

## Instructions for Copilot

When this skill is invoked, perform the following steps **in order**:

---

### Step 1: Search the workspace for ruleset files

Use the `file_search` tool with the glob pattern `**/*.spectral*.yaml` to find all candidate ruleset files in the workspace.

Collect the full list of matching files and their workspace-relative paths.

---

### Step 2: Evaluate the number of results

#### Case A — Exactly one file found

Proceed automatically. Use this file as the ruleset.
Extract its workspace-relative path (e.g., `./gapi-linter-rules.spectral-v2.12.0-beta.yaml`).
Continue to **Step 3**.

#### Case B — Multiple files found

Present the list of found files to the user and ask them to choose which ruleset to use.
Display each file as a numbered list with its relative path.
Wait for the user's selection before continuing.
Once the user has selected a file, use that file's path.
Continue to **Step 3**.

#### Case C — No files found

Do **not** continue with configuration.
Output the following message and stop:

> **⚠️ No ruleset file found in the workspace.**
>
> No file matching `*.spectral*.yaml` was found in your workspace.
> Please add a Spectral ruleset file (e.g., `gapi-linter-rules.spectral-v2.12.0-beta.yaml`) to the workspace root before running this configuration again.
>
> If you are using G-API linting, the appropriate file can be obtained from the G-API Management tooling distribution.

---

### Step 3: Check whether `.vscode/settings.json` exists

Use the `file_search` tool with the pattern `.vscode/settings.json` to check if the file already exists.

- If the file **exists**: read its contents with `read_file` to understand the current state.
- If the file **does not exist**: it will be created in Step 4.

---

### Step 4: Write the configuration

#### Sub-case: `.vscode/settings.json` does **not** exist

Use the `create_file` tool to create `.vscode/settings.json` with the following content (substitute the actual chosen ruleset path):

```json
{
    "spectral.rulesetFile": "./<chosen-ruleset-file>",
    "spectral.enable": true
}
```

#### Sub-case: `.vscode/settings.json` **exists**

Use `replace_string_in_file` or `multi_replace_string_in_file` to update the file:

1. If `spectral.rulesetFile` already exists in the file → update its value to the chosen ruleset path.
2. If `spectral.enable` already exists in the file → update its value to `true`.
3. If either key is **missing** → add it inside the existing JSON object.

> **Important:** Preserve all existing settings in the file. Do not overwrite unrelated settings.
> The path written to `spectral.rulesetFile` must be relative to the workspace root and start with `./`.

---

### Step 5: Verify the result

After writing the file, use `grep_search` with the query `spectral.rulesetFile` and `includePattern` set to `.vscode/settings.json` to confirm the setting was written correctly.

---

### Step 6: Report the result

Report the outcome to the user in the following format:

> **Spectral Plugin Configuration — Complete**
>
> - **Ruleset file found:** `<path to selected file>`
> - **`spectral.rulesetFile` set to:** `"./<chosen-ruleset-file>"`
> - **`spectral.enable` set to:** `true`
> - **Configuration written to:** `.vscode/settings.json`
> - **Status:** ✅ Spectral is now configured and active for this workspace.

If multiple files were found and the user chose one, add:

> - **Note:** Multiple ruleset files were found. The user selected `<chosen file>`.

If the file was newly created (did not exist before), add:

> - **Note:** `.vscode/settings.json` was created (it did not exist before).

---

## Example Output — Single ruleset found and configured

> **Spectral Plugin Configuration — Complete**
>
> - **Ruleset file found:** `gapi-linter-rules.spectral-v2.12.0-beta.yaml`
> - **`spectral.rulesetFile` set to:** `"./gapi-linter-rules.spectral-v2.12.0-beta.yaml"`
> - **`spectral.enable` set to:** `true`
> - **Configuration written to:** `.vscode/settings.json`
> - **Status:** ✅ Spectral is now configured and active for this workspace.

---

## Example Output — Multiple rulesets found

> **Multiple ruleset files found. Please choose which one to use:**
>
> 1. `./gapi-linter-rules.spectral-v2.12.0-beta.yaml`
> 2. `./gapi-linter-rules.spectral-v2.11.0.yaml`
>
> Please reply with the number of the file you want to use.

*(After user selects → proceed with configuration as in the single-file case.)*

---

## Example Output — No ruleset found

> **⚠️ No ruleset file found in the workspace.**
>
> No file matching `*.spectral*.yaml` was found in your workspace.
> Please add a Spectral ruleset file to the workspace root before running this configuration again.

---

## Notes
- The `spectral.rulesetFile` path must always be **relative to the workspace root** and begin with `./`.
- `spectral.enable` must always be set to `true` — do not leave it as `false` or omit it.
- If `.vscode/settings.json` already contains other settings, they must be preserved unchanged.
- This skill does **not** install the Spectral plugin. Use the `check-spectral-plugin` skill first to verify the plugin is installed.
- This skill assumes VS Code is the active IDE.
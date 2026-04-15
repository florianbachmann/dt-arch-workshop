---
name: check-spectral-cli
description: detects which IDE or editor the user is currently working in, checks if the Stoplight Spectral CLI is installed, and reports the result clearly
---
# SKILL: checkSpectralCLI

## Purpose
This skill checks whether **Node.js**, **npm**, and the **Stoplight Spectral CLI** (`@stoplight/spectral-cli`) are installed and available in the terminal of the current IDE or editor. It reports the installed versions and provides guidance if any prerequisite is missing.

## Trigger
Use this skill when the user asks questions like:
- "Is the Spectral CLI installed?"
- "Is `spectral` available in the terminal?"
- "Check if Spectral CLI is installed"
- "Do I have the Spectral command-line tool?"
- or when CLI-based linting is required and availability needs to be confirmed.

## Instructions for Copilot

When this skill is invoked, perform the following checks **in order**:

---

### Step 1: Detect the current IDE

Use the available context signals to identify the IDE (see `check-ide` skill for details). This determines which terminal type is available (PowerShell, bash, etc.).

---

### Step 2: Check if Node.js is available

Run the following command in the terminal:

**Windows (PowerShell) / macOS / Linux (bash/zsh):**
```bash
node --version
```

- If the command returns a version string (e.g., `v22.14.0`), Node.js **is installed**. Note the version and continue.
- If the command fails or returns `command not found` / `not recognized`, Node.js **is NOT installed**.
  - Report:
    > **Node.js:** Not installed or not available in PATH.
    > **Action required:** Install Node.js from https://nodejs.org (LTS version recommended).
    > Without Node.js and npm, the Spectral CLI cannot be installed or used.
  - **Stop here and do not continue with further checks.**

---

### Step 3: Check if npm is available

Run the following command in the terminal:

**Windows (PowerShell) / macOS / Linux (bash/zsh):**
```bash
npm --version
```

- If the command returns a version string (e.g., `10.9.2`), npm **is installed**. Note the version and continue.
- If the command fails or returns an error, npm **is NOT available**.
  - Report:
    > **npm:** Not installed or not available in PATH.
    > **Action required:** npm is bundled with Node.js. Try reinstalling Node.js from https://nodejs.org.
    > Without npm, the Spectral CLI cannot be installed or used.
  - **Stop here and do not continue with further checks.**

---

### Step 4: Check globally installed npm packages for Spectral CLI

Use `npm list -g` to list all globally installed npm packages and filter for Spectral:

**Windows (PowerShell):**
```powershell
npm list -g | Select-String -Pattern "spectral"
```

**macOS / Linux (bash/zsh):**
```bash
npm list -g | grep -i "spectral"
```

Additionally, check only top-level global packages (without transitive dependencies) using `npm list -g --depth=0`:

**Windows (PowerShell):**
```powershell
npm list -g --depth=0 | Select-String -Pattern "spectral"
```

**macOS / Linux (bash/zsh):**
```bash
npm list -g --depth=0 | grep -i "spectral"
```

- If either command returns a line containing `@stoplight/spectral-cli`, the Spectral CLI **is installed globally**. Continue to Step 6.
- If both commands return empty output, the Spectral CLI **is NOT installed globally**. Continue to Step 5.

---

### Step 5: Check locally installed npm packages for Spectral CLI

Check whether Spectral CLI is installed locally in the current project directory:

**macOS / Linux (bash/zsh):**
```bash
npm list --depth=0 | grep -i "spectral"
```

**Windows (PowerShell):**
```powershell
npm list --depth=0 | Select-String -Pattern "spectral"
```

- If the command returns a line containing `@stoplight/spectral-cli`, the Spectral CLI **is installed locally**.
- If both global and local checks return empty output, the Spectral CLI **is NOT installed**.
  - Report:
    > **Spectral CLI (@stoplight/spectral-cli):** Not installed.
    > **Action required:** Install the Spectral CLI globally by running:
    > ```bash
    > npm install -g @stoplight/spectral-cli
    > ```
    > Or install it locally in your project:
    > ```bash
    > npm install --save-dev @stoplight/spectral-cli
    > ```

---

### Step 6: Confirm the installed Spectral CLI version

Run the following command to confirm the installed version directly:

**Windows (PowerShell) / macOS / Linux (bash/zsh):**
```bash
spectral --version
```

- If the command returns a version string (e.g., `6.13.1`), the Spectral CLI **is installed and working correctly**.
- If the command fails despite npm showing `@stoplight/spectral-cli` as installed, the CLI binary may not be in the system PATH.
  - Report:
    > **Spectral CLI binary:** Not found in PATH.
    > **Note:** `@stoplight/spectral-cli` is installed via npm but the `spectral` command is not accessible.
    > **Action required:**
    > - Ensure the npm global bin directory is in your PATH. Run `npm bin -g` to get the path.
    > - Or reinstall globally: `npm install -g @stoplight/spectral-cli`

---

### Step 7: Report the result

After completing all checks, report in the following format:

> **Node.js:** `<version>` OK
> **npm:** `<version>` OK
> **Spectral CLI (@stoplight/spectral-cli):** `<version>` OK
> **Installation scope:** Global / Local
> **Command available:** `spectral --version` -> `<version>`
> **IDE / Terminal:** `<detected IDE>`

If any component is missing, report with NOT OK and include the appropriate action required (as described in the relevant step above).

---

## Example Output (all available)

> **Node.js:** `v22.14.0` OK
> **npm:** `10.9.2` OK
> **Spectral CLI (@stoplight/spectral-cli):** `6.13.1` OK
> **Installation scope:** Global
> **Command available:** `spectral --version` -> `6.13.1`
> **IDE / Terminal:** Visual Studio Code (PowerShell)

## Example Output (Spectral CLI missing)

> **Node.js:** `v22.14.0` OK
> **npm:** `10.9.2` OK
> **Spectral CLI (@stoplight/spectral-cli):** Not installed NOT OK
> **Action required:** Run `npm install -g @stoplight/spectral-cli`

## Example Output (Node.js / npm missing)

> **Node.js:** Not installed NOT OK
> **npm:** Not available NOT OK
> **Spectral CLI (@stoplight/spectral-cli):** Cannot be checked - Node.js is required.
> **Action required:** Install Node.js from https://nodejs.org (LTS version recommended).

## Notes
- `npm list -g` lists all globally installed packages including transitive dependencies.
- `npm list -g --depth=0` lists only top-level global packages; this is the preferred check for determining if Spectral CLI was explicitly installed.
- If running inside a devcontainer or WSL environment, npm and Node.js availability depends on the container/WSL setup.
- `spectral --version` is the definitive test that the CLI binary is operational and accessible in PATH.

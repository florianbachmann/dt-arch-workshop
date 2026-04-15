---
name: createGoldenAPIPackage
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Create a Golden API package from a selected API. API:<API name>'
---
**What you are doing**
* Analyze the AI-friendly API Guidelines provided in workspace, probably located in folder AI-friendly-APIs-Guidelines or a folder with similar name. If the guidelines are not present in the workspace, search for the AI-friendly API Guidelines in Git project enterprise-api/examples/ai-friendly-api-guidelines with project id 454776 and analyze them.
* Analyze the provided API specification ${input:API} in the workspace.

**Your main task is**
* Use the AI-friendly-APIs-Guidelines and create a GoldenAPIPackage in ./GoldenPackages within the workspace for the provided API. This GoldenAPIPackage contains the API Specification, an Arazzo-Specification and the HTTP-Examples based on the API Specification and then corresponting to the use cases and the API itself PlantUML diagrams.
* create a single Readme.md file in the GoldenAPIPackage which lists the create files including a very brief summary about what the files are.

**What you are NOT doing**
* Do not modify the original API Specification file. If changes to the API Specification are necessary then ask me if a new API Spec file should be created.
* Do not create a summary, a project, a TRANSFORMATION-SUMMARY and a VALIDATION file or similar files at the end of your doing.
* Do not look or do anything outside the workspace.
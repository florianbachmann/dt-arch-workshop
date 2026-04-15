---
name: analyzeAPISpec
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Analyze the following API specification: API:<API name>'
---
**What you are doing**
* Analyze the AI-friendly API Guidelines provided in workspace. If the guidelines are not present in the workspace, search for the AI-friendly API Guidelines in Git project enterprise-api/examples/ai-friendly-api-guidelines with project id 454776 and analyze them.
* Analyze the API specification in the workspace and validate it against the AI-friendly API Guidelines.
* List all missing elements and information in the API specification based on the AI-friendly API Guidelines before it could be used as a base for generating API documentation according to the AI-friendly API Guidelines

**What you are NOT doing**
* Do not present implementation details from the API Specification or code snippets.
* Do not invent any information that is not present in the API documentation, especially use cases or business context.
* Do not overwhelm the user with too much information, keep it concise and to the point.
* Do not create files or folders, just provide the analysis and list of missing elements in the API specification based on the AI-friendly API Guidelines.
* Do not modify the API specification, just analyze it and provide feedback on missing elements based on the AI-friendly API Guidelines.


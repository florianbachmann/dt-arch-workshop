---
name: showGoldenAPIPackages
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Show available Golden API packages and their versions.'
---
Which Golden API packages are available in the Git group enterprise-api/examples/goldenapipackages with groupID 870214? Focus on the Main/Master branch. Use telecontext/* to access the repository and list the available Golden API packages along with their versions.
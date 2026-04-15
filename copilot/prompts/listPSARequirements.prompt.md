---
name: listPSARequirements
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'List all PSA requirements from a selected PSA document psaDoc:<PSA Doc name>'
---
List all PSA requirements, incl. name and Identifier, provided in PSA Document {input:psaDoc}
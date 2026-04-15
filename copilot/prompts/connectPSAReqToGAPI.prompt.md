---
name: connectPSAReqToGAPI
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'Explain the following PSA Requirement: Req:<requirement Id, e.g. 3.02 Req 23>'
---
Find and explain to me the connection/relationship between the following PSA Requirement ${input:Req} and a guideline provided in the API Standards & Conventions.
Provide a link to the connected guideline in the API Standards & Conventions.
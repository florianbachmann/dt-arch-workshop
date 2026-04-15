---
name: listLintingRules
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'List all Linting rules from a selected Linting ruleset and version ruleset:<ruleset name> version:<ruleset version>'
---
List all Linting rules, incl. name, description and severity, provided in Linting ruleset {input:ruleset} version {input:version} from API Standards & Conventions.
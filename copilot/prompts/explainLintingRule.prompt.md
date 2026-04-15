---
name: explainLintingRule
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'Explain the following linting rule:<rule name>'
---
Explain to me the following linting rule ${input:rule}. Include in the explanation the description of the rule and the source code of the rule which is provided in the API Standards & Conventions including the version and type (GAPI, MAPI, BASIS, OWASP) of the ruleset file. 
If you can't find the source code in the API Standards & conventions, don't give any source code in your answer.
Base your answer on the latest version auf the API Standards & Conventions and the latest version of the Linting rules. 
If there is a direct connection or link to a Guideline from GAPI Standards & Conventions, ask me if I want to get this guideline also explained.
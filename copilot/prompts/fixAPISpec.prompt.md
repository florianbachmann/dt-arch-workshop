---
name: fixAPISpecToComplyToLintingRule
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Fix my API: <API Spec> to be compliant to linting rule: <rule name>'
---
Fix my API Specification ${input:API} to fulfill rule ${input:rule}. Change only what is necessary to be compliant to the rule. 
If necessary information to fix the API Spec is missing, ask me to provide the missing information or use dummy values.
If there are more than one way to fix the API Specification to be compliant to the rule, ask me which way I want to choose.
If there are more than one violation of the rule in the API Specification, fix one after another by asking me to continue to the next violation.
Do not change anything else within the API Specification. 

If the rule is unclear or unknown, look up the rule by using telecontext and tools query_company_knowledge.
Include in the look-up the description of the rule and the source code of the rule which is provided in the API Standards & Conventions including the version and type (GAPI, MAPI, BASIS, OWASP) of the ruleset file. 
If you can't find the source code in the API Standards & conventions, don't give any source code in your answer.
Base your answer and the fixing of the API Specification on the latest version auf the API Standards & Conventions and the latest version of the Linting rules. 
If there is a direct connection or link to a Guideline from GAPI Standards & Conventions, ask me if I want to get this guideline also explained.
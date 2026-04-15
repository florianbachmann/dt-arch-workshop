---
name: explainPSARequirement
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'Explain the following PSA Requirement: Req:<requirement Id, e.g. 3.02 Req 23>'
---
Explain to me the following PSA Requirement ${input:Req}. Include in the explanation the description of the requirement and the source code of the requirement. Focus your explanations on why this requirement is important for IT security. 
If it is connected to OWASP Web Application Security Risks or OWASP API Security Risks then provide a short hint and link to the OWASP documentation of the risks.
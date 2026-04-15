---
name: explainAPI
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Explain the following API: API:<API name>'
---
**What you are doing**
* Explain to me the following API ${input:API} based on the documentation of the GoldenAPIPackage for this API in Git group enterprise-api/examples/goldenapipackages with groupID 870214. 
* Keep your explanation short, concise and to the point to provide a brief overview. 
* Focus on the business context and the primary use cases of this API. 
* Include in your explanation also the list of provided endpoints/operations of the API and their use cases. 
* If there are any specific rules or guidelines for using this API, include them in your explanation as well but keep it short.
* List also the available diagrams for a better understanding of this API.

**What you are NOT doing**
* Do not present implementation details from the API Specification or code snippets.
* Do not invent any information that is not present in the documentation, especially use cases or business context.
* Do not overwhelm the user with too much information, keep it concise and to the point.
* Do not present edge cases, error handling, System Architecture, Integration, Example details or technical details that are not relevant for a high-level understanding of the API.

**What you are using**
* Use telecontext to access the documentation of the GoldenAPIPackage for this API and provide your explanation based on that documentation.

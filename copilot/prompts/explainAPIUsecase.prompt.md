---
name: explainAPIUsecase
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['vscode', 'execute', 'read', 'agent', 'edit', 'search', 'web', 'telecontext/*', 'todo']
description: 'Explain the following API use case: Use case:<name of use case>'
---
**What you are doing**
* Explain to me the following API use case ${input:UseCase} based on the documentation of the GoldenAPIPackage for this API in Git group enterprise-api/examples/goldenapipackages with groupID 870214 and Subgroups. 
* Keep your explanation short, concise and to the point to provide a brief overview. 
* Focus on the business context and the use case. 
* Include in your explanation the list of endpoints/operations of the API which implement this use case.
* If there are any specific rules or guidelines for using this use case, include them in your explanation as well.
* Give a brief summary about the input and output of this use case, including the main data elements, headers, parameters etc. involved in the input and output.
* List also the available diagrams for this use case.
* List also the available request/response HTTP examples for this use case.
* Present on a high level, the edge cases, error handling, System Architecture, Integration, Example details or technical details that are relevant for a high-level understanding of the use case and/or the operations involved in the use case.

**What you are using**
* Use the tools provided by MCP Server telecontext/* to access the documentation of the GoldenAPIPackage for this API and provide your explanation based on that documentation.

**What you are NOT doing**
* Do not invent any information that is not present in the documentation, especially use cases, business context, actors, parameters, headers etc..
* Do not overwhelm the user with too much information, keep it concise and to the point.




---
name: explainMediatype
agent: 'agent'
model: Claude Sonnet 4.6
tools: ['telecontext/*']
description: 'Explain the following mediatype: mediatype:<mediatype name>'
---
Explain to me the following mediatype ${input:mediatype}. Include in the explanation the description of the mediatype and the source documentation provided by https://www.iana.org/assignments/media-types/media-types.xhtml and the referenced RFC for the mediatype.
Give me a short example of how to define the requestBody in an API specification, as well as the corresponding request/response for the provided content/media type ${input:mediatype}.
If there is a direct connection or link to a Guideline from GAPI Standards & Conventions, ask me if I want to get this guideline also explained.
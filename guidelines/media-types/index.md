---
title: HTTP Media Types
description: Guidelines for media types in HTTP requests and responses
---

# HTTP Media Types

## Statement

The Consumer and the Provider of an API **MUST** state the media type used to format the payload of the request resp. response, via the [`Content-Type`](../http-headers/standard-headers/content-type.md) header.

If and only if the consumer wants a different media type than the below defined default media types, the Consumer of an API **MUST** state the media types it is able to consume - in responses to its requests to that API - via the [`Accept`](../http-headers/standard-headers/accept.md) header.

For each API, its [API Specification](../../basics/definitions.md#api-specification) **MUST** state the supported media types, as defined by [the used standard](../../basics/api-specification.md), see also the below [Implementation](#implementation) section.

In _requests_, only the following HTTP Media Types **MUST** be used in the particular HTTP method to format its [**resource representations**](..#representations).:

- **`application/json`**\
  `PUT`, `POST` requests

- **`application/merge-patch+json`**\
  `PATCH` requests using the Merge Patch method

- **`application/json-patch+json`**\
  `PATCH` requests using the JSON Patch method

- **`application/json-patch-query+json`**\
  `PATCH` requests using the JSON Patch Query method

In _responses_, only the following HTTP Media Types **MUST** be used in the particular HTTP method to format its [**resource representations**](..#representations):

- **`application/json`**\
  `GET`, `PUT`, `POST` successful responses containing a resource payload

- **`application/problem+json`**\
  any unsuccessful responses containing the error object as payload

:::danger Attention

Other Media Types **MUST NOT** be used for resource representations!

Neither in _requests_ nor in _responses_!

:::

As character set, UTF-8 **MUST** be used.\
As character set, `UTF-8` **MAY** be specified with the above media types in the `Accept` and `Content-Type` headers; if omitted, `UTF-8` is implied.\
In the API Specification, the charset **MUST NOT** be appended to media types.

The [`Accept-Charset`](../http-headers/standard-headers/accept-charset.md) header **MUST NOT** be used.

For APIs that transmit an actual [**resource**](..#resources) - i.e. not only its representation, e.g. when transferring a file - other Media Types **MAY** be used, depending on the nature of the transmitted resource.

The `Accept` and `Content-Type` headers **MUST NOT** be specified in the API Specification.

If a consumer in the `Accept` request header requests no media type that the provider can produce, the provider **MUST** reject the request with status code `406 Not Acceptable`.

If a consumer in the `Content-Type` request header does not state a media type used to format its payload that the provider is able to consume, the provider **MUST** reject the request with status code `415 Unsupported Media Type`.

A provider **MUST NOT** use for the response payload a media type that is incompatible to all the media types the consumer requested in the 'Accept' request header.

## Rationale

For organizations to have a successful platform, they must serve data in formats developers are accustomed to using, and in consistent ways that allow developers to handle responses with common code. Web-based communication, especially when a mobile or other low-bandwidth client is involved, has moved quickly in the direction of JSON for a variety of reasons, including its tendency to be lighter weight and its ease of consumption with JavaScript-based clients.

The representation of resources that are exchanged when URIs are accessed can have different formats. The consumer of a service can specify which types of content it accepts in its request via the header parameter `Accept`. Responses of the provider but also requests that transport content (such as PUT and POST) indicate in which representation the content is actually transferred using the `Content-Type` header.

### Concerning "Accept" And "Content-Type" Headers in the API Specification

The [Swagger 2.0 standard](https://swagger.io/specification/v2/) in the "Parameter Object" section allows only custom headers to be defined in the API Specification, and the [OpenAPI Specification standard](https://spec.openapis.org/oas/v3.0.3) in section "Parameter Object" resp. "Response Object" explicitly demands the definition of the `Accept` and `Content-Type` headers be ignored if provided. Consequently, to reduce API Specification to only the necessary elements, we do not allow to specify them at all.

### Concerning Character Sets

- [RFC8259 (The JavaScript Object Notation (JSON) Data Interchange Format), section 8.1 (Character Encoding)](https://www.rfc-editor.org/rfc/rfc8259.html#section-8.1) requires UTF-8 be used for `application/json`.
- For `application/merge-patch+json`, the [iana.org registry for media types](https://www.iana.org/assignments/media-types/media-types.xhtml#application) requires conformance to `application/json`.
- For `application/json-patch+json`, [RFC6902 (JavaScript Object Notation (JSON) Patch), section 3 (Document Structure)](https://www.rfc-editor.org/rfc/rfc6902#section-3) defines a JSON Patch document as a JSON document.
- For `application/json-patch-query+json`, [TMF630 (REST API Design Guidelines), Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/), Part 5, defines a JSON Patch Query document to follow the same structure as a JSON Patch document, with the only difference that the "path" member includes a query parameter.
- For `application/problem+json`, [RFC9457 - Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) defines the Problem Details Object to be modeled as JSON object.

In summary, all of the above media types are restricted to use the UTF-8 character set. Therefore, it is not necessary to explicitly state the use of that character set as part or the media type. For the same reason, using the `Accept-Charset` (which is even stated as "deprecated" in [RFC9110 HTTP Semantics, Section 12.5.2](https://www.rfc-editor.org/rfc/rfc9110#name-accept-charset)) is not necessary and does not provide any additional information.

On the other hand, implementation frameworks (like e.g. Spring) that automatically generate `Accept` and `Content-Type` headers include the UTF-8 charset into the header values; removing them implies unnecessary additional effort; therefore, using these additions are not forbidden, as long as only UTF-8 is used.

## Implementation

The different [standards for API Specifications](../../basics/api-specification.md) define how the media types and the headers have to be specified.\
A summary of these definitions is given in the following:

### "Accept" And "Content-Type" Headers

Although these standard headers must not be defined in the API Specification,
they must be used in requests and responses as follows:

- `GET` and `DELETE` requests do not have a payload, so no `Content-Type` request header is needed.
- `POST`and `PUT` requests have a complete resource representation as payload, so the `Content-Type` header must be provided.
- `PATCH` requests have a payload that conveys detailed instructions on the to be applied changes,
  whose format and semantics depends on the chosen patch method;
  therefore, the `Content-Type` header are necessary to express through the corresponding Media Type which method is used.
- All but the `DELETE` operation in case of success are supposed to return a representation of one or more resources,
  so the request must state the expected media type in the `Accept` header.
- If the operation is successfully fulfilled, the response must contain the `Content-Type` response header,
  stating the actual media type used to format the returned result.
- If the operation could not be successfully fulfilled by the service implementing the API,
  the [Error Object guideline](../../models/error-message.md) requires
  an Error object be returned in the response payload,
  and thus the corresponding media type must be provided in the `Content-Type` response header.
- If the operation fails for other reasons outside the service, a payload may or may not be returned,
  as generally defined by the HTTP specification, and correspondingly a `Content-Type` header may or may not have to be provided.

### Swagger 2.0

When using the Swagger 2.0 standard to formulate the API Specification, the following elements are used to state the used media types:

- global `consumes` element on top-level of the API Specification\
  An optional list of Media Types the API's operations can consume.\
  This is global to all operations but can be overridden on specific calls.

- global `produces` element on top-level of the API Specification\
  An optional list of Media Types the API's operations can produce.\
  This is global to all operations but can be overridden on specific calls.

- `consumes` element on a specific operation for a specific endpoint\
  An optional list of Media Types this operation can consume.\
  This overrides the global definition on top-level of the API Specification.\
  An empty value may be used to clear the global definition.

- `produces` element on a specific operation for a specific endpoint\
  An optional list of Media Types this operation can produce.\
  This overrides the global definition on top-level of the API Specification.\
  An empty value may be used to clear the global definition.

:::tip (collapsed) Example: specifying Media Types in a Swagger 2.0 API Specification

```yaml showLineNumbers {17-21,30-31,55-56,79-83}
<Snippet src="/standards-and-security/api-guidelines/snippets/http-mediatypes/specification-in-swagger2.0.swagger.yaml"/>
```

:::

### OpenAPI 3.x

When using the OpenAPI Specification 3 standard (in any of its versions 3.0.x or 3.1) to formulate the API Specification,
there are no global elements to specify media types,
but the media type has to be explicitly stated for the request body and each response payload of each operation.

The following elements are used to state the used media types:

- the `content` element of an operation's [`requestBody`](https://spec.openapis.org/oas/v3.0.3#request-body-object) element maps media type names to [Media Type Objects](https://spec.openapis.org/oas/v3.0.3#mediaTypeObject) that define in detail the structure the request payload must fulfill when the corresponding media type is applied;\
  the provider may specify several media types, each with a specific payload structure, but note that by this guideline this is restricted depending on the operation to the allowed media types.

- for each status code defined for an operation, the `content` element of the corresponding [`Response Object`](https://spec.openapis.org/oas/v3.0.3#response-object) maps media type names to [Media Type Objects](https://spec.openapis.org/oas/v3.0.3#mediaTypeObject) that define in detail the structure of the response payload for that response;
  the provider may support several media types, but note that this is restricted by this guideline depending on the operation and status code to the allowed media types.

:::tip (collapsed) Example: specifying Media Types in an OpenAPI 3.0.x API Specification

```yaml showLineNumbers {24,32,38,44,62,68,79,82,85,92,98,104,110}
<Snippet src="/standards-and-security/api-guidelines/snippets/http-mediatypes/specification-in-oas3.0.oas.yaml"/>
```

:::

## Assessment

Check the API Specification for the presence and correct specification of the describer headers, parameters, and response codes, depending on the used standard.

## Exceptions

If the transmitted data is not a representation of some resource, but the actual resource itself, some other Media Type appropriate for the transferred resource **MAY** be used. This Media type **MUST** be stated as specific as possible; for general purpose cases like e.g. the transfer of any kind of file, requiring an unspecific media type like `*/*`, the API must provide as part of the payload or by some other means a more specific statement on the used Media Type, so that the receiver is able to understand how to interpret the transferred data, and the receiver must validate that the received data conforms to that Media Type.

## Additional Information

### Sources

- [iana.org - Registry for Media Types](https://www.iana.org/assignments/media-types/media-types.xhtml#application)
- [RFC6902 - JavaScript Object Notation (JSON) Patch](https://www.rfc-editor.org/rfc/rfc6902)
- [RFC9457 - Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [RFC8259 - The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC9110 - HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [TMF630 - REST API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

### Remarks on some Other Media Types

- An old version of this guideline also allowed the use of `application/stream+json` "for consuming server-sent-events".\
  This is no officially registered mediatype, and the only specification of this mediatype seems to be in context of "Spring WebFlux", but that denotes this mediatype as deprecated.\
  Also, analysis of existing API Specifications on TARDIS shows that this mediatype is nowhere used.\
  We therefore removed it from this guideline.
- In the analysis of existing API Specifications two other media types `application/octet-stream` and `application/offset+octet-stream` turned up.\
  The first of these is specified in [RFC2046](https://www.rfc-editor.org/rfc/rfc2046.html#section-4.5.1),\
  whereas the second one is no registered mediatype.\
  If these media types are necessary and cannot be avoided, adding them to the guideline can be requested from the [G-API Management](mailto:api@telekom.de).

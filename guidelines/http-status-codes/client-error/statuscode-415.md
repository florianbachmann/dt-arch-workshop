---
title: 415 Unsupported Media Type
---

# 415 Unsupported Media Type

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `415 Unsupported Media Type` status code indicates that the request content is in a format not supported by this method on the target resource.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** be used by the API Provider if he does not support the format (media type and/or encoding) the consumer uses to provide the payload of a `POST`, `PUT` or `PATCH` request.

    Remark: Other operations do not contain a payload.

    The format problem might be due to the request's indicated [`Content-Type`](../../http-headers/standard-headers/content-type.md) or [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md), or as a result of inspecting the data directly.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible:\
    When the API Specification does not list the stated format, a code generator may provide validation routines that reject requests having an unsupported format with this status code.

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed in the API Specification for each `POST`, `PUT` or `PATCH` operation.

    **MUST NOT** be listed for other operations.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    If the problem was caused by an unsupported content coding, the [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) response header field **MUST** be used to indicate which (if any) content codings would have been accepted in the request.

    If the cause was an unsupported media type, the [`Accept`](../../http-headers/standard-headers/accept.md) response header **MUST** be used to indicate which media types would have been accepted in the request.

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST NOT** return any payload.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST NOT** repeat the request unmodified.

    **SHOULD** examine any returned [`Accept`](../../http-headers/standard-headers/accept.md) and/or [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) response header.

    **MAY** repeat the request using any of the supported formats.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

A consumer of an API can use the [`Content-Type`](../../http-headers/standard-headers/content-type.md) request header to specify the media type of the request payload.\
For each operation of an API that has a payload, the supported media types are specified in the API Specification as described in the [media types guidelines](../../http-mediatype), which for each HTTP method also lists the generally allowed media types.

In addition, the consumer can apply different encodings to the request payload, e.g. to use compression, and then needs to inform the API provider on this, using the [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md) request header, so that the provider can correctly decode and understand the request contents.

Not all possible media types and encodings need to be supported by the API provider.

If the consumer uses a media type to format the request payload that the provider does not support and thus is not able to process, the provider rejects the request with the `415 Unsupported Media Type` status code.

Information on the supported media types resp. encoding must be returned using the [`Accept`](../../http-headers/standard-headers/accept.md) resp. [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) response header, as defined by the HTTP standard, see the section on the HTTP definition according to HTTP semantics of the `415 Unsupported Media Type` status code.

An Error Object is not necessary to return these details.

## Implementation

In requests and responses, the [`Content-Type`](../../http-headers/standard-headers/content-type.md) specifies the media type of the underlying data.
[`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md) headers may be used to indicate additional content codings applied to the data, usually for the purpose of data compression.

The format issue can be detected by checking the [`Content-Type`](../../http-headers/standard-headers/content-type.md) header and the optional [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md) header, or by inspecting the payload directly. See page [Media Types](../../http-mediatype) for allowed media types.

### How to Specify the Media Type

In the [API Specification](../../../basics/definitions.md#api-specification), the supported media types **MUST** be specified as follows:

### Swagger 2.0

The media types accepted for requests to all endpoints and operations of the API is defined by the `consumes` top-level attribute. It contains a list of MIME types the operations can consume in general, but can be overridden on a per endpoint operation level.

Similarly, the media types supported for responses of all endpoints and operations of the API is defined by the `produces` top-level attribute. It contains a list of MIME types the APIs can consume in general, but can be overridden on a per endpoint operation level.

::::tip (collapsed) Example excerpt from a Swagger 2.0 API Specification

See here an excerpt from a Swagger 2.0 API Specification that demonstrates how the supported media types and the `415` status code are defined.

```yaml showLineNumbers {2-5,14-16,30-38}
openapi: '2.0'
consumes:
  - application/json
produces:
  - application/json
paths:
  /example/{id}:
    put:
      tags:
        - exampleTag
      summary: Update an existing example
      description: Update an example by ID
      operationId: updateExample
      consumes:
        - application/json
        - application/xml
      parameters:
        - name: id
          in: path
          required: true
        - name: example
          description: The updated example
          in: body
          required: true
      responses:
        '200':
          description: Successful operation
          schema:
            $ref: '#/definitions/ExampleResponse'
        '415':
          description: 'Unsupported Media Type'
          headers:
            Accept:
              description: The media types the API accepts in requests to this operation
              type: string
            Accept-Encoding:
              type: string
              description: The encodings the API accepts in requests to this operation
```

:::warning Use only allowed Media Types

This is only an example and allowed media types should be validated against the [corresponding guideline](../../http-mediatype)

:::

::::

### OAS 3

In OAS3, no default for the mediatypes supported in requests and responses can be defined.

For each endpoint and operation, the mediatypes accepted for the request payload (if the operations supports a payload) **MUST** be specified under the `content` element of the `requestBody`.

Similarly, for each endpoint and operation and status code the mediatypes supported for the response payload **MUST** be specified under the `content` element of the response.

::::tip (collapsed) Example excerpt from an OAS3 API Specification

See here an excerpt from an OAS3 API Specification that demonstrates how the supported media types and the `415` status code are defined

```yaml showLineNumbers {17,20,28,31-39}
openapi: '3.0.3'
paths:
  /example/{id}:
    put:
      tags:
        - exampleTag
      summary: Update an existing example
      description: Update an example by ID
      operationId: updateExample
      parameters:
        - name: id
          in: path
          required: true
      requestBody:
        description: Update an existent example in the example list
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ExampleRequestJson'
          application/xml:
            schema:
              $ref: '#/components/schemas/ExampleRequestXml'
        required: true
      responses:
        '200':
          description: Successful operation
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ExampleResponseJson'
        '415':
          description: 'Unsupported Media Type'
          headers:
            Accept:
              description: The media types the API accepts in requests to this operation
              type: string
            Accept-Encoding:
              type: string
              description: The encodings the API accepts in requests to this operation
```

:::warning Use only allowed Media Types

This is only an example and allowed media types should be validated against the [corresponding guideline](../../http-mediatype)

:::

::::

### How to Fix

Fixing `415` errors mainly depend upon what the consumer is sending and what a provider can process. To try resolving `415` errors

**.. as a provider:**

- ensure your API Specification properly specifies the supported media types;
- ensure that you are receiving requests with proper [`Content-Type`](../../http-headers/standard-headers/content-type.md) and [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md) request header value;
- verify that your service is able to process the value defined in the `Content-Type` request header;
- if consumers ask for support of an so far unsupported media type or encoding, consider implementing it, respecting the [allowed media types](../../http-mediatype).

**.. as a consumer:**

- check the API Specification of the provider and acknowledge supported media types;
- ensure that you are using accepted values for the [`Content-Type`](../../http-headers/standard-headers/content-type.md) request header and optionally the [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md) request header;
- if the server does not accept any of the resource representations the consumer so far is able to produce, implement any of the media types and encodings supported by the provider.

## Assessment

Guideline compliance is assessed through the following Linting rules:

- request-mediatype-oas2
- request-mediatype-oas3
- response-content-oas2
- response-content-oas3
- response-mediatype-4xx-5xx-oas3
- response-mediatype-oas2
- response-mediatype-oas3

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the HTTP response methods are mapped to more specific semantics, as described on the [HTTP Request page](../../http-request).

    See [Client Error Responses](../../http-response/4xx.md) on how to use this status code in your API specifications.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.16](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.16) defines:

    The `415 Unsupported Media Type` status code indicates that the origin server is refusing to service the request because the content is in a format not supported by this method on the target resource.

    The format problem might be due to the request's indicated [`Content-Type`](../../http-headers/standard-headers/content-type.md) or [`Content-Encoding`](../../http-headers/standard-headers/content-encoding.md), or as a result of inspecting the data directly.

    If the problem was caused by an unsupported content coding, the [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) response header field ought to be used to indicate which (if any) content codings would have been accepted in the request.

    On the other hand, if the cause was an unsupported media type, the [`Accept`](../../http-headers/standard-headers/accept.md) response header can be used to indicate which media types would have been accepted in the request.

    Source: [RFC9110: HTTP Semantics, section 15.5.16](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.16)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The request entity has a media type which the server or resource does not support.

    For example, the client uploads an image as image/svg+xml, but the server requires that images use a different format..

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The requested content type is not supported by the REST service.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

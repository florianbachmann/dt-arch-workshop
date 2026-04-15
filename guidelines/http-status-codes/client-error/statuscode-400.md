---
title: 400 Bad Request
---

# 400 Bad Request

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `400 Bad Request` status code indicates that the server cannot or is not willing to process
    the request due to something that is perceived to be a client error,
    and for which none of the other status codes applies.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider for an operation if it cannot or is not willing to process the request due to something that is perceived to be a client error, and if none of the other status codes applies.

    Examples include, but are not restricted to:

    - invalid request message framing, e.g.
      - the content's length not matching the `Content-Length` header
    - deceptive request routing
    - malformed request syntax, e.g.
      - providing a payload in operations that do not allow a payload
      - providing no payload for operations that require a payload
    - invalid payload data structure
      - in a `GET` with unsupported query fields
      - in a `POST` or `PUT` when the payload does not match the specified data structure
      - in a `PATCH` with syntactically incorrect patch expressions,
        or referring to data elements not being part of the specified data structure
      - providing values to change read-only attributes (even if the provided value is identical to the current value)
      - violation of data types or field-level restrictions, like `maxLength` and `pattern`, or `enum` values
    - any other client error that is not covered by any of the other `4xx` client error status codes.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for any operation.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    none
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST** return an [Error Object](../../6_models  /error-message.md),
    providing more detailed information of the cause for the rejection of the request.
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat the request without modification.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

This is a "catch-all" status code to capture all client errors
that cannot be clearly assigned to any of the other scenarios.

:::danger MUST be used and listed according to PSA requirements

PSA Requirement ID: 3.02-12/9.1 mandates that all data transmitted in requests resp. responses MUST be validated by the provider resp. the consumer against a detailed specification, and that any unexpected data MUST NOT be processed. This includes data provided in the request path, query parameters, headers, and payload.

PSA Requirement ID: 3.02-23/9.1 prescribes that in case of invalid input data, the API **MUST** respond with an appropriate status code.

In particular, providing data that does not conform to the specified data structure is considered a [client error](../../../basics/definitions.md#client-errors), so that a `4xx` status MUST be returned.

According to [RFC9110 (HTTP Semantics)](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5), the `400 Bad Request` status code is the appropriate status code to be used in such cases.

Considering that each operation provided by an API may get some input data from the consumer, either in the request path, query parameters, headers, or payload, the `400 Bad Request` status code **MUST** be used by the API's implementation.

According to the [overarching rule](../index.md#general-statement) that "a status code **MUST** be listed for an operation in the API Specification if and only if it is used in the implementation code".

Overall, the `400 Bad Request` status code **MUST** be listed for each operation in the API Specification.

:::

The response codes `400`, `409` and `422` **MUST** also be used in conjunction with the header [`X-Idempotency-Key`](../../http-headers/proprietary-headers/x-idempotency-key.md).

## Implementation

The `400 Bad Request` status code **MUST** be listed for each operation,
with the [Error object](../../../models/error-message.md) as payload
to provide more details on the problem.

## Assessment

Not listing the `400 Bad Request` for an operation in the API Specification must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In REST context, the parameters, headers and payload of requests is clearly defined by the
    [API Specification](../../../basics/definitions.md#api-specification)
    and the [used standard](../../../basics/api-specification.md).
    Not matching this specification is valued as implementation error on the client side
    and thus is handled as a bad request, reported under this status code in addition
    to those cases listed as example in the HTTP specification.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1) defines:

    The `400 Bad Request` status code indicates that the server cannot or will not process
    the request due to something that is perceived to be a client error
    (e.g., malformed request syntax, invalid request message framing, or deceptive request routing).

    Source: [RFC9110: HTTP Semantics, section 15.5.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **MAY** be used to indicate nonspecific failure. The request could not be understood by the server.
    The client **SHOULD NOT** repeat the request without modifications.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The request is malformed, input parameters are invalid.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

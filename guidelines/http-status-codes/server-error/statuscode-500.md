---
title: 500 Internal Server Error
---

# 500 Internal Server Error

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `500 Internal Server Error` status code indicates that a server involved in the processing of the request
    experienced an unexpected condition that prevents the server from fulfilling its task.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** use if any unforeseen server-side problem occurred, i.e. for any problem for which no other server-side status code is defined.

    **MUST** be used instead of `502 Bad Gateway` or `504 Gateway Timeout` status codes.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed for each operation.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    none

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md)
    and **SHOULD** provide details on the cause of the problem.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **SHOULD** consider the detail information if an [Error Object](../../../models/error-message.md) is returned.

    **MUST NOT** repeat the request without modification.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Unforeseeable problems can occur in any complex IT system at any time.

`500 Internal Server Error` status code acts as "catch-all" response for all unexpected issues/exceptions.

The service implementing the API must anticipate such problems so that no failure to process goes unnoticed.
It must provide details on the error to its consumers via the Error object in the response payload.

:::danger Use "500 Internal Server Error" instead of "502 Bad Gateway" and "504 Gateway Timeout"

Note that PSA requirements demand that API services must not reveal information on their implementation details.\
Using the [`502 Bad Gateway`](statuscode-502.md) or [`504 Gateway Timeout`](statuscode-504.md) status codes would reveal that the API service is implemented by using other services.\
Therefore, the `500 Internal Server Error` status code **MUST** be used instead of `502 Bad Gateway` or `504 Gateway Timeout`, and consequently **MUST** be documented in the API Specification.

:::

## Implementation

For each operation of each path defined in the API Specification,
the `500 Internal Server Error` response code must be listed,
with the [Error object](../../../models/error-message.md) as its response payload.

## Assessment

The `500 Internal Server Error` response code must be listed in the API Specification,
and its payload must be as defined in the [Error object](../../../models/error-message.md) guideline,
with the appropriate media type.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP status code.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.6.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.1) defines:

    The `500 Internal Server Error` status code indicates that the server encountered an unexpected condition that prevented it from fulfilling the request.

    Source: [RFC9110: HTTP Semantics, section 15.6.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.1)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    A generic error message, given when an unexpected condition was encountered and no more specific message is suitable.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Indicates that the server encountered an unexpected condition that prevented it from fulfilling the request.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

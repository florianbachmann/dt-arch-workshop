---
title: 503 Service Unavailable
---

# 503 Service Unavailable

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `503 Service Unavailable` status code indicates that a server involved in processing of the request
    is currently unable to handle the request due to a temporary overload or scheduled maintenance,
    which will likely be alleviated after some delay.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** be used if the API's provider itself implements a mechanism to respond to requests in case of overload or maintenance.

    **MUST NOT** be used otherwise.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed if used by the service.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    The server **MAY** send a `Retry-After` header field to suggest an appropriate amount of time for the client to wait before retrying the request.

    If the provider sends a `Retry-After` response header, it **MUST** be specified in the API Specification.

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md) if this status code is listed in the API Specification.
    The provided error details **SHOULD** indicate whether repetition of the request without modification might be successful or not.

    **MUST NOT** be returned otherwise.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **SHOULD** consider the provider's indication regarding repeatability, if an [Error Object](../../../models/error-message.md) provided.

**MAY** repeat the request without modification, if safety of another call can be assured (avoid duplicates and inconsistencies).

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Unavailability can occur for many reasons, at a multitude of components.
Examples may be a server or network element being down,
either by failure, overload or for maintenance reasons.

In most cases, the HTTP server producing this response is not the service implementing the API,
but either the server on which the service resides, the API Gateway,
or some other component of the network infrastructure.

In such cases, the provider has no influence on the occurrence of the problem,
or the response provided to the consumers, and therefore this status code
must not be listed in the API Specification for such situations.\
Also, the response will not contain more details in an Error object in its payload.\
Because optional use of the `Retry-After`header is specified according to the HTTP Semantics (see the section below),
that header may be present in the response or not, depending on the component producing the response.

On the other hand, the provider may also implement a mechanism to reject incoming requests to an operation
due to a temporary inability to handle the request, e.g. because of planned maintenance,
overload, or unavailability of some backend service or application.\
In such case, the `503 Service Unavailable` status code must be listed for the concerned
operation, and more details must be provided through the Error object in the response's payload.

To avoid consumers repeating the request before the operation being expected to be available again,
the provider should indicate the prospective duration of unavailability through the `Retry-After` header.

## Implementation

A provider of an API must only list this status code in the API Specification,
if itself implements a mechanism to reject requests to some operation due to the provider's
temporary inability to fulfill the request.

Consumers must be prepared to handle rejections with this status code,\
with or without Error object, and with or without `Retry-After` header.

For more details, see the [Rationale](#rationale) section.

## Assessment

If the `503 Service Unavailable` response code is listed in the API Specification,
its payload must be as defined in the [Error object](../../../models/error-message.md) guideline,
with the appropriate media type.\
The `Retry-After` response header may, but does not have to be defined for such operations.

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

    [RFC9110 Section 15.6.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.4) defines:

    The `503 Service Unavailable` status code indicates that the server is currently unable to handle the request due to a temporary overload or scheduled maintenance, which will likely be alleviated after some delay.

    The server **MAY** send a `Retry-After` header field to suggest an appropriate amount of time for the client to wait before retrying the request.

    :::note

      The existence of the `503` status code does not imply that a server has to use it when becoming overloaded.
      Some servers might simply refuse the connection.

    :::

    Source: [RFC9110: HTTP Semantics, section 15.6.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.4)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The server is currently unavailable (because it is overloaded or down for maintenance). Generally, this is a temporary state.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

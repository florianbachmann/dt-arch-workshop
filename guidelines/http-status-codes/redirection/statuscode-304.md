---
title: 304 Not Modified
---

# 304 Not Modified

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `304 Not Modified` status code indicates that a conditional `GET` or `HEAD` request has been received
    and would have resulted in a `200 OK` response if it were not for the fact that the condition evaluated to false.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used for a `GET` or `HEAD` operation by the API's provider, if for that operation he implements the possibility that a consumer can impose via request headers conditions on a request, and the condition is evaluated as not being fulfilled.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for an operation that uses this status code.

    For such an operation, also the following **MUST** be listed in the API Specification:

    - the request headers the provider supports for the consumer to express a condition, and
    - the response headers it returns (either only one of the above two sets, or both)

  </TabItem>
  <TabItem value="header" label="Related Headers">
    The response **MUST** contain

    - either the response headers
      - [`Content-Location`](../../http-headers/standard-headers/content-location.md),
      - [`Date`](../../http-headers/standard-headers/date.md),
      - [`ETag`](../../http-headers/standard-headers/etag.md), and
      - [`Vary`](../../http-headers/standard-headers/vary.md)
    - or the response headers
      - [`Cache-Control`](../../http-headers/standard-headers/cache-control.md) and
      - [`Expires`](../../http-headers/standard-headers/expires.md)

    Conditions on a request can be expressed by providing several request headers;
    for details see the specification of [HTTP Semantics (RFC9110)](https://www.rfc-editor.org/rfc/rfc9110)
    and of [HTTP Caching (RFC9111)](https://www.rfc-editor.org/rfc/rfc9111).

  </TabItem>
  <TabItem value="response" label="Response Payload">
    no: this status code is meant to be used to avoid superficial network traffic.
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST** be prepared to receive a response with this status code if he uses request headers that are defined in the API specification to impose a condition on a request.

    **MUST NOT** repeat the request unmodified.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

See the HTTP Semantics section below.

A typical example of a technical use case is [`HTTP Caching`](../../../technical/caching.md).

## Implementation

If the provider implements this response for an operation,
the API Specification **MUST** list

- the `304 Not Modified` status code, with no payload,
- the request headers the provider supports for the consumer to express a condition, and
- the response headers it returns (either only one of the above two sets, or both)

## Assessment

If the `304 Not Modified` response is listed for an operation, and

- none of the above sets of required response headers is defined, or
- any of the above sets of required response headers is not defined completely, or
- no valid request header for expressing a condition is defined,

this must be reported.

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

    [RFC9110 Section 15.4.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.5) defines:

    The `304 Not Modified` status code indicates that a conditional `GET` or `HEAD` request has been received
    and would have resulted in a `200 OK` response if it were not for the fact that the condition evaluated to false.

    In other words, there is no need for the server to transfer a representation of the target resource
    because the request indicates that the client, which made the request conditional, already has a valid representation;
    the server is therefore redirecting the client to make use of that stored representation
    as if it were the content of a `200 OK` response.

    The server generating a `304` response **MUST** generate any of the following header fields
    that would have been sent in a `200 OK` response to the same request:

    - `Content-Location`, `Date`, `ETag`, and `Vary`
    - `Cache-Control` and `Expires`

    Since the goal of a `304` response is to minimize information transfer
    when the recipient already has one or more cached representations,
    a sender **SHOULD NOT** generate representation metadata other than the above listed fields
    unless said metadata exists for the purpose of guiding cache updates
    (e.g., `Last-Modified` might be useful if the response does not have an `ETag` field).

    Requirements on a cache that receives a `304` response are defined in [section 4.3.4 of RFC9111](https://www.rfc-editor.org/rfc/rfc9111#section-4.3.4).
    If the conditional request originated with an outbound client,
    such as a user agent with its own cache sending a conditional `GET` to a shared proxy,
    then the proxy **SHOULD** forward the `304` response to that client.

    A `304` response is terminated by the end of the header section; it cannot contain content or trailers.

    Source: [RFC9110: HTTP Semantics, section 15.4.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.5)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD** be used to preserve bandwidth.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly state rules on the use of the 3xx (redirection) response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

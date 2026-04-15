---
title: 206 Partial Content
---

# 206 Partial Content

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `206 Partial Content` status code **MUST NOT** be used.

    :::warning

      **May Change in future**

      This is temporary only and may change in future;
      TM Forum OpenAPI Design Guidelines Version 5 introduce
      (as alternative implementation of pagination)
      range requests, for which this status code is mandatory.

    :::

  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API's provider.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST NOT** be listed.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    none
  </TabItem>
  <TabItem value="response" label="Response Payload">
    not relevant
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat this request without modification.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

TMF uses `206` in context of pagination, but pagination as defined by TMF is not based on range requests,
so that this is inconsistent with the HTTP Semantics of this status code.

An option was to use range requests to implement pagination. But ...

The HTTP Standard only defines range requests as scenarios where the `206 Partial Contents` is used.\
It refers to the iana [HTTP Range Unit Registry](https://www.iana.org/assignments/http-parameters/http-parameters.xhtml) for specified range units;\
that registry only specifies "bytes" as range units, so that ranges can only be expressed in number of octets, which does not make sense in REST context.

Therefore, using range requests for pagination is in conflict with the HTTP Standard and should not be applied.

The CAMARA description does not make sense either, because there is no such thing as a "partial GET request".

## Implementation

This status code **MUST NOT** be listed in the API Specification.

## Assessment

If the `206 Partial Content` status code is listed in the API Specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    As long as `ranges` in range requests are not defined as a "range of elements from an array of resources", there is no specific REST semantics of this HTTP status code.

    Such a use of range requests might be useful to implement pagination, but for that, both TMF as well as our [corresponding guideline](../../../technical/pagination/index.md) define different implementations.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.3.7](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.7) defines:

    The `206 Partial Content` status code indicates that the server is successfully fulfilling a range request for the target resource by transferring one or more parts of the selected representation.

    A server that supports range requests (Section 14) will usually attempt to satisfy all of the requested ranges, since sending less data will likely result in another client request for the remainder. However, a server might want to send only a subset of the data requested for reasons of its own, such as temporary unavailability, cache efficiency, load balancing, etc. Since a `206` response is self-descriptive, the client can still understand a response that only partially satisfies its range request.

    A client **MUST** inspect a `206` response's `Content-Type` and `Content-Range` field(s) to determine what parts are enclosed and whether additional requests are needed.

    A server that generates a `206` response **MUST** generate the following header fields, in addition to those required in the subsections below, if the field would have been sent in a `200 OK` response to the same request: `Date`, `Cache-Control`, `ETag`, `Expires`, `Content-Location`, and `Vary`.

    A `Content-Length` header field present in a `206` response indicates the number of octets in the content of this message, which is usually not the complete length of the selected representation. Each `Content-Range` header field includes information about the selected representation's complete length.

    A sender that generates a `206` response to a request with an `If-Range` header field **SHOULD NOT** generate other representation header fields beyond those required because the client already has a prior response containing those header fields. Otherwise, a sender **MUST** generate all of the representation header fields that would have been sent in a `200 OK` response to the same request.

    A `206` response is heuristically cacheable; i.e., unless otherwise indicated by explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Sub-sections further provide more details on how [single parts](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.7.1), [multiple parts](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.7.2) resp. [combining parts](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.7.3) are transferred.

    Source: [RFC9110: HTTP Semantics, section 15.3.7](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.7)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **MUST** be used for Partial resource returned in response (with pagination)

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

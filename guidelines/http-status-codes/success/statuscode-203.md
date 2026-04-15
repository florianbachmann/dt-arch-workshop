---
title: 203 Non-Authoritative Information
---

# 203 Non-Authoritative Information

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `203 Unauthorized Information` **MUST NOT** be used by any API.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by any API.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST NOT** be listed.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    not relevant
  </TabItem>
  <TabItem value="response" label="Response Payload">
    not relevant
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    not relevant
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

### Analysis of Existing APIs

The `203 Unauthorized Information` is not used by any of the APIs currently exposed on TARDIS Production.

There is no reason to change that.

## Implementation

NONE

## Assessment

If for any operation the `203 Non-Authoritative Information` status code is specified in the API Specification, this must be reported.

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

    [RFC9110 Section 15.3.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.4) defines:

    The `203 Non-Authoritative Information` status code indicates that the request was successful but the enclosed content has been modified from that of the origin server's `200 OK` response by a transforming proxy.

    This status code allows the proxy to notify recipients when a transformation has been applied, since that knowledge might impact later decisions regarding the content.

    For example, future cache validation requests for the content might only be applicable along the same request path (through the same proxies).

    A 203 response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.3.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.4)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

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

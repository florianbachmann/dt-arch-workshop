---
title: 402 Payment Required
---

# 402 Payment Required

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `402 Payment Required` status code **MUST NOT** be used.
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
    not relevant
  </TabItem>
  <TabItem value="response" label="Response Payload">
    not relevant
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    not relevant
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

The HTTP Specification only reserves this status code for future use,
but its name indicates the intention to introduce a commercial, probably monetary semantics.

When APIs subject to the G-API Guidelines will be exposed to external consumers,
and aims at imposing the necessity for payment for accessing and/or using the API,
this status code should be used to indicate that the request was rejected due to
insufficient payment arrangements.

Because details on payment models are not yet defined, using this status code is not yet allowed.\
If this status code becomes necessary, changing this rule can be requested form the G-API Management.

## Implementation

The `402 Payment Required` status **MUST NOT** be listed in the API Specification.

## Assessment

Listing this status code in the API Specification is reported.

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

    [RFC9110 Section 15.5.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.3) defines:

    The `402 Payment Required` status code is reserved for future use.

    Source: [RFC9110: HTTP Semantics, section 15.5.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.3)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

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

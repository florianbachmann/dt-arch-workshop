---
title: 411 Length Required
---

# 411 Length Required

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `411 Length Required` status code indicates that a server involved in the processing of the request refuses to accept the request without a defined `Content-Length`.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API Provider.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST NOT** be listed.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    `Content-Length` request header has not been provided or has an invalid value.
  </TabItem>
  <TabItem value="response" label="Response Payload">
    none
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat the request without providing the content's length in the `Content-Length` request header.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

It can be assumed that the service itself does not need to know the content's size before accepting a request, and will therefore not issue such an error response.

Thus, in normal cases, the problem occurs only if some other network element or the infrastructure or framework used to implement or operate the provider service requires the `Content-Length`request header. In such cases, it cannot be expected that the error response then contains the defined [Error object](../../../models/error-message.md).\
Consequently, the service usually has no control over this error occurring and thus must not list it in the API Specification.\
On the other hand, consumers have to be able to cope with such a situation even if the API's specification does not list this status code.

Therefore, this status code must not be listed in the API Specification.

## Implementation

This status code must not be listed in the API Specification.

## Assessment

If status `411 Length Required` is listed for an operation as possible response in the API's specification, this must be reported as `info` severity.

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

    [RFC9110 Section 15.5.12](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.12) defines:

    The `411 Length Required` status code indicates that the server refuses to accept the request without a defined `Content-Length`.

    The client **MAY** repeat the request if it adds a valid `Content-Length` header field containing the length of the request content.

    Source: [RFC9110: HTTP Semantics, section 15.5.12](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.12)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The server refuses to accept the request without a defined `Content-Length`.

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

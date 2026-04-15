---
title: 417 Expectation Failed
---

# 417 Expectation Failed

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    `417 Expectation Failed` status code indicates that the expectation given in the request's `Expect` header field (see [RFC9110 Section 10.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.1) could not be met by at least one of the inbound servers.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MAY** be used by any API Provider if and only if the use case of `Expect` header is supported by the API Provider.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    no

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed if `Expect` Use Case is implemented.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    [`Expect`](../../http-headers/standard-headers/expect.md)

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST NOT** return any payload.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    does not have to be prepared that requests are rejected because a client that receives a `417 (Expectation Failed)` status code in response to a request containing a `100-continue` expectation SHOULD repeat that request without a `100-continue` expectation.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

The `417 Expectation Failed` status code is used to indicate that the expectation given in the request's `Expect` header field could not be met by at least one of the inbound servers.

The `417 Expectation Failed` status code is used only in conjunction with the `Expect` header field, which is used to indicate that the client expects a certain behavior from the server before sending the request body.

## Implementation

The `417` response merely indicates that the response chain does not support expectations (e.g., it passes through an HTTP/1.0 server).

Therefore, no payload, like an Error object, is returned in the response, and the API Consumer should not expect any payload.

## Assessment

NONE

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

    [RFC9110 Section 15.5.18](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.18) defines:

    The 417 (Expectation Failed) status code indicates that the expectation given in the request's Expect header field (Section 10.1.1) could not be met by at least one of the inbound servers.

    Source: [RFC9110 Section 15.5.18](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.18)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    There is no specific TMF semantics or use of this HTTP status code.

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    There is no specific M-API semantics or use of this HTTP status code.

  </TabItem>
</Tabs>

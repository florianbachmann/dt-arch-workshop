---
title: 100 Continue
---

# 100 Continue

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    Indicates that the initial part of a request has been received and has not yet been rejected by the server.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used if the Expect header use case is supported by the provider:

    When the request contains an `Expect` header field that includes a `100-continue` expectation, the `100 Continue` response indicates that the server wishes to receive the request content, as described in [RFC9110 Section 10.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.1.1). The client ought to continue sending the request and discard the `100` response.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    NO
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed if the Expect Use case according to [Section 10.1.1 of the HTTP Specification](https://www.rfc-editor.org/rfc/rfc9110.html#field.expect) is supported by the provider.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">
    The `100` response Code is only used in conjunction with the [`Expect`](../../http-headers/standard-headers/expect.md) header field,
    which **MAY** be used in requests to indicate that the client expects a `100 Continue` response before sending the request content.  
  </TabItem>
  <TabItem value="response" label="Response Payload">
    No payload is allowed in a `100 Continue` response.
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **SHOULD** discard the `100 Continue` response and continue sending the request content, as described in [Section 10.1.1 of the HTTP Specification](https://www.rfc-editor.org/rfc/rfc9110.html#field.expect).
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    NO
  </TabItem>
</Tabs>

## Rationale

This is the default status code to indicate a successful processing of the request is expected by the API Provider.\
The `100 Continue` status code is used to indicate that the initial part of a request has been received and has not yet been rejected by the server.\
The `100 Continue` status code is a interim response that allows the client to continue sending the request content, as described in [Section 10.1.1 of the HTTP Specification](https://www.rfc-editor.org/rfc/rfc9110.html#field.expect).

## Implementation

The `100 Continue` status code must be specified in the API Specification for each operation that supports the Expect header use case, as described in [Section 10.1.1 of the HTTP Specification](https://www.rfc-editor.org/rfc/rfc9110.html#field.expect).

The HTTP methods which support the `100 Continue` status code are: `POST`, `PUT`, `PATCH`, and `DELETE`.

The `100 Continue` response code is only used in conjunction with the `Expect` header.

## Assessment

none.

## Exceptions

none.

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP status code.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.2.1](https://www.rfc-editor.org/rfc/rfc9110.html#name-100-continue) defines:

    The 100 (Continue) status code indicates that the initial part of a request has been received and has not yet been rejected by the server. The server intends to send a final response after the request has been fully received and acted upon.

    When the request contains an Expect header field that includes a 100-continue expectation, the 100 response indicates that the server wishes to receive the request content, as described in Section 10.1.1. The client ought to continue sending the request and discard the 100 response.

    If the request did not contain an Expect header field containing the 100-continue expectation, the client can simply discard this interim response.

    Source: [RFC9110 Section 15.2.1](https://www.rfc-editor.org/rfc/rfc9110.html#name-100-continue)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    There is no specific TMF semantics or use of this HTTP status code.

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly state rules on the use of the 1xx (informational) response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 10.06.2025) does not allow 100 Continue as a response code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

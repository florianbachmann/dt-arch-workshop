---
title: 414 URI too Long
---

# 414 URI Too Long

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `414 URI Too Long` HTTP Status Code indicates that a server involved in processing the request is not able or willing to fulfill its task because the URI of the request is too long.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API Provider because he **MUST NOT** impose any size limit on the URI.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible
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
    **MUST NOT** repeat the request unmodified.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

Usually, it can be assumed that the service itself does not impose a length restriction of the URI and will therefore not issue such an error response.

Thus, in normal cases, the problem occurs only if the length of the URI exceeds a size limit set by some network element or the infrastructure or framework used to implement or operate the provider service. In such cases, it cannot be expected that the error response then contains the defined [Error object](../../../models/error-message.md).\
Consequently, the service usually has no control over this error occurring and thus must not list it in the API Specification.\
On the other hand, consumers have to be able to cope with such a situation even if the API's specification does not list this status code.

Analysis of existing APIs shows that this status code is not used, so that no exceptional cases have to be taken into account.

Therefore, this status code must not be listed in the API Specification.

## Implementation

This status code must not be listed in the API Specification.

## Assessment

If status `414 URI Too Long` is listed as possible response in the API's specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In context of TMF OpenAPIs, this problem can occur when

    - very complex JsonPatch queries are used in a query parameter of a GET request (see [Complex Queries](../../../technical/complex-queries.md))
    - the `fields` query parameter defined by TMF is used to request a large number of attributes of the retrieved resources.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.15](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.15) defines:

    The `414 URI Too Long` status code indicates that the server is refusing to service the request because the target URI is longer than the server is willing to interpret.

    This rare condition is only likely to occur when a client has improperly converted a `POST` request to a `GET` request with long query information, when the client has descended into an infinite loop of redirection (e.g., a redirected URI prefix that points to a suffix of itself) or when the server is under attack by a client attempting to exploit potential security holes.

    A `414` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.5.15](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.15)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The server is refusing to service the request because the Request-URI is longer than the server is willing to interpret.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 26.01.2026) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

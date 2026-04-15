---
title: 408 Request Timeout
---

# 408 Request Timeout

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `408 Request Timeout` status code indicates that a server involved in processing the request
    did not receive a complete request message within the time that it was prepared to wait.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API's provider because he **MUST NOT** implement a timeout for the execution of requests.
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
    **SHOULD NOT** repeat this request without modification, because it cannot detect whether the cause will be temporary only.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

Timeouts limits can be imposed by network elements like the API Gateway or others.

API providers have no influence of such occurrences and thus must not list this status code in the API Specification.

Nevertheless, consumers must be prepared to handle request timeouts.

## Implementation

This status code must not be listed in the API Specification.

:::note

The widely adopted framework "Spring" throws this error automatically if it is not able to provide the requested representation of a resource.

:::

## Assessment

If status `408` is listed as possible response in the API's specification, this must be reported.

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

    [RFC9110 Section 15.5.9](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.9) defines:

    The `408 Request Timeout` status code indicates that the server did not receive a complete request message within the time that it was prepared to wait.

    If the client has an outstanding request in transit, it **MAY** repeat that request.

    If the current connection is not usable (e.g., as it would be in HTTP/1.1 because request delimitation is lost), a new connection will be used.

    Source: [RFC9110: HTTP Semantics, section 15.5.9](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.9)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The request took longer than the server was prepared to wait. The server would like to shut down this unused connection.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

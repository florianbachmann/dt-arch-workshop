---
title: 502 Bad Gateway
---

# 502 Bad Gateway

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `502 Bad Gateway` status code indicates that a server involved in processing of the request received an invalid response from an inbound server it accessed while attempting to fulfill the request.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST NOT** be used by an API's provider, to not communicate details on its implementation, including which backends it accesses in order to fulfill the request.

    Instead, `500 Internal Server Error` **MUST** be returned.

    Information on the invalid response, in particular its source, **SHOULD** be logged by the provider for later inspection.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed if used by the service.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    none

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md) if this status code is listed in the API Specification;\
    **SHOULD NOT** indicate the server returning the invalid response;\
    **MAY** indicate the kind of data that could not be retrieved resp. the functionality that could not be carried out.\
    **MUST NOT** be returned otherwise.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **SHOULD** consider the error details, if an [Error Object](../../../models/error-message.md) is returned.

    **MUST NOT** repeat the request without modification.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

A server providing an invalid response can occur for many reasons, at a multitude of components.
Examples may be a bug or inconsistent data in the upstream service.

If the HTTP server producing this response is not the service implementing the API,
but either the server on which the service, the API Gateway,
or some other component of the network infrastructure, the provider has no influence on the occurrence of the problem,
or the response provided to the consumers, and therefore this status code
must not be listed in the API Specification for such situations.\
Also, the response will not contain more details in an Error object in its payload.

On the other hand, if necessary for consumers to handle the situation, the provider
may also use this status code to indicate the incorrect response
received from the services it accesses while trying to fulfill the request.\
In such an exceptional case, the `502 Bad Gateway` status code must be listed for the concerned
operation, and more details must be provided through the Error object in the response's payload.

Because in general it cannot be expected that the service causing the problem will be able
to provide a valid response within a considerable period of time (e.g. fixing a bug may take
considerable time), and the existence of side effects due to the processing not being completed
cannot be guaranteed, consumers must not repeat the request without modification.

Disregard whether the `502 Bad Gateway` status is listed for an operation in the API Specification,
consumers must be prepared to cope with rejections with this status code, either with or without Error payload.

## Implementation

A provider of an API must only list this status code in the API Specification,
if itself implements a mechanism to detect invalid responses of the services it accessed,
and to reject the corresponding consumer's request with this status code.

Consumers must be prepared to handle rejections with this status code,\
with or without Error object.

For more details, see the [Rationale](#rationale) section.

## Assessment

If the `502 Bad Gateway` response code is listed in the API Specification,
its payload must be as defined in the [Error object](../../../models/error-message.md) guideline,
with the appropriate media type.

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

    [RFC9110 Section 15.6.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.3) defines:

    The `502 Bad Gateway` status code indicates that the server, while acting as a gateway or proxy, received an invalid response from an inbound server it accessed while attempting to fulfill the request.

    Source: [RFC9110: HTTP Semantics, section 15.6.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.3)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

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

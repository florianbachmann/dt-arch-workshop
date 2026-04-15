---
title: 504 Gateway Timeout
---

# 504 Gateway Timeout

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `504 Gateway Timeout` indicates that a server involved in processing the request
    did not receive a timely response from an upstream server it needed to access in order to complete the request.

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

    **MUST** be listed if used by the service

  </TabItem>
  <TabItem value="header" label="Related Headers">

    none

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md) if listed in the API Specification.

    The provided error details **SHOULD** indicate whether repetition of the request without modification might be successful or not.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST** consider the provider's indication regarding repeatability, if an [Error Object](../../../models/error-message.md) is provided.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Timeouts can occur for many reasons, at a multitude of components.
Examples may be a process like a database query taking too long,
too large response data that takes too long to transfer, network bandwidth problems,
or an upstream service being unavailable for some reason.
Components where they originate may be the backend, the provider, or any intermediary network component.

In many cases, the server producing this response is not the service implementing the API,
but either the server on which the service resides, the API Gateway,
or some other component of the network infrastructure.

The upstream server could be e.g. the actual service implementing the API,
or some service or backend application it calls to process the request,
which takes longer than the maximum span of time acceptable to the server.

Disregard whether the API's provider either has any influence on the occurrence of,
or any possibility to detect, such a situation,
it usually has no knowledge of any timeout configuration of the downstream network infrastructure,
and therefore cannot control the rejection.
Therefore, for these cases it must not list this status code in the API Specification.

Only if the provider service itself implements a mechanism that monitors processing time of a request
and aborts its execution when a maximum period of time is exceeded, it controls the
occurrence of the timeout, and thus must list this status code in the API Specification.
It then must provide more details in the response payload, as usual using an Error object,
which then should indicate to the consumer whether unmodified repetition of the request might
be successful or not.

On the other hand, timeouts can occur for any API, so that consumers must be prepared
to cope with rejections with this status code, either with or without Error payload.

## Implementation

A provider of an API must only list this status code in the API Specification,
if itself implements a timeout mechanism.

Consumers must be prepared to handle rejections with this status code.

For more details, see the [Rationale](#rationale) section.

## Assessment

If the `504 Gateway Timeout` response code is listed in the API Specification,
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

    [RFC9110 Section 15.6.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.5) defines:

    The `504 Gateway Timeout` status code indicates that the server, while acting as a gateway or proxy, did not receive a timely response from an upstream server it needed to access in order to complete the request.

    Source: [RFC9110: HTTP Semantics, section 15.6.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.5)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Indicates that the server, while acting as a gateway or proxy, cannot get a response in time. Used for returning partial errors to client.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

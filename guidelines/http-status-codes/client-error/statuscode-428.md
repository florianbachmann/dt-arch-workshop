---
title: 428 Precondition Required
---

# 428 Precondition Required

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `428 Precondition Required` status code indicates that the consumer did not provide a required request header that imposes a precondition in a request to an operation.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** be returned by the API's provider if the consumer did not provide an [`If-Match`](../../http-headers/standard-headers/if-match.md) header in a request to an operation that modifies an existing resource and that is protected against the Lost-Update Problem.

    In particular, **MUST** be returned by the API's provider in an [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) scenario, if the consumer did not provide an [`If-Match`](../../http-headers/standard-headers/if-match.md) header in a request to an operation that modifies an existing resource and that is protected against the Lost-Update Problem.

    Other scenarios where this status code must be used because consumers are required to provide a precondition request header include [Caching](../../../technical/caching.md).

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    no

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed for an operation, if the API's provider requires consumers to provide the [`If-Match`](../../http-headers/standard-headers/if-match.md) request header or any other request header that defines a precondition.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    - [`If-Match`](../../http-headers/standard-headers/if-match.md)
    - [`ETag`](../../http-headers/standard-headers/etag.md)

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md) that provides detailed information on the not-provided precondition.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST NOT** repeat this request without modification.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

See the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

For other scenarios where an `If-Match` or other precondition request headers can also be used, see the [Caching](../../../technical/caching.md) technical use case.

## Implementation

See the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

For other scenarios where an `If-Match` or other precondition request headers can also be used, see the [Caching](../../../technical/caching.md) technical use case.

For more details, in particular on how the `If-Match` header contains the resource's entity tag, see the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

## Assessment

The `428 Precondition Required` response code must be defined for each operation that requires a precondition request header, in particular the `If-Match` header.

The `428 Precondition Required` response code must not be defined for any operation that does not require a precondition request header.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the HTTP response methods are mapped to more specific semantics, as described on the [HTTP Request page](../../http-request).

    In particular, `PUT` and `POST` requests are supposed to modify an existing resource, so that in their context the lost-update problem can be expected to occur.

    Note that the `PUT` operation in REST context is not supposed to create a new resource, so that it alway modifies an existing resource and thus needs the `If-Match`header to detect concurrent updates.

    The `DELETE` operation does not modify the target resource, but removes it, which probably is intended even if the resource has been changed by a concurrent request. On the other hand, the decision to delete a resource may have been met according to its state, i.e. the values of its attributes, which may have been changed by the concurrent consumer, so that the reason for deletion might be outdated. It is up to the discretion of the API provider if the lost-update problem should be taken care of in the `DELETE` operation or not.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC6585 Section 3](https://www.rfc-editor.org/rfc/rfc6585.html#section-3) defines:

    The `428` status code indicates that the origin server requires the request to be conditional.

    Its typical use is to avoid the "lost update" problem, where a client `GET`s a resource's state, modifies it, and `PUT`s it back to the server, when meanwhile a third party has modified the state on the server, leading to a conflict.

    By requiring requests to be conditional, the server can assure that clients are working with the correct copies.

    Responses using this status code **SHOULD** explain how to resubmit the request successfully.

    :::info (collapsed) Example

      ```http
        HTTP/1.1 428 Precondition Required
        Content-Type: text/html
      ```

      ```html showLineNumbers
      <html>
        <head>
          <title>Precondition Required</title>
        </head>
        <body>
          <h1>Precondition Required</h1>
          <p>
            This request is required to be conditional;
            try using "If-Match".
          </p>
        </body>
      </html>
      ```

    :::

    Responses with the `428` status code **MUST NOT** be stored by a cache.

    Source: [RFC6585 Section 3](https://www.rfc-editor.org/rfc/rfc6585.html#section-3)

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

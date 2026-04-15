---
title: 412 Precondition Failed
---

# 412 Precondition Failed

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `412 Precondition Failed` status code indicates that the consumer provided a request header
    that imposes a precondition on the execution of an operation that supports this, and the precondition evaluated to false.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be returned by the API Provider in an [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) scenario, if the consumer provided values for the Entity Tags of the to-be-modified resource in the [`If-Match`](../../http-headers/standard-headers/if-match.md) header in a request to an operation that modifies existing resources and if the provider implements the concerned avoidance mechanism, and if the validation of any of the resources Entity Tags fails.

    :::note

      - Failing validation can be caused by a not provided an Entity Tag for at least one of the to-be-modified resources,\
        or by providing a not matching Entity Tag, indicating that that resource has been modified meanwhile.
      - The request must be rejected using this status code disregard of whether the use of the `If-Match` header is specified as required or not.
      - The request must not be rejected if the `If-Match` header is not specified in the API Specification, disregard the value of the provided header.

    :::

    Other scenarios where this status code must be used because a precondition imposed by a provided request header
    evaluates to false include [Caching](../../../technical/caching.md).

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed for an operation if the API's provider enables consumers to provide the [`If-Match`](../../http-headers/standard-headers/if-match.md) request header or any other request header that defines a precondition.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    yes:

    - [`If-Match`](../../http-headers/standard-headers/if-match.md)
    - [``ETag``](../../http-headers/standard-headers/etag.md)
    - others that define a precondition

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md), providing information on the failed precondition, e.g. referring the resources for which the precondition failed.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST NOT** repeat the request unmodified.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

See the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

For scenarios where an `If-Match` or similar header can also be used, see the [Caching](../../../technical/caching.md) technical use case.

## Implementation

See the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

For other scenarios where an `If-Match` or other precondition request headers can also be used, see the [Caching](../../../technical/caching.md) technical use case.

For more details, in particular on how the `If-Match` header contains the resource's entity tag, see the [Avoiding the Lost-Update Problem](../../../technical/lost-updates.md) technical use case.

## Assessment

The `412 Precondition Failed` response code must be defined for each operation that is specified to handle the lost-update problem,
i.e. for each operation that specifies a mandatory `If-Match` request header.

The `412 Precondition Failed` response code must be defined for each operation that specifies any precondition request header.

The `412 Precondition Failed` response code must not be defined for any operation that does not specify the `If-Match` or other precondition request header.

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

    [RFC9110 Section 15.5.13](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.13) defines:

    The `412 Precondition Failed` status code indicates that one or more conditions given in the request header fields evaluated to false when tested on the server. This response status code allows the client to place preconditions on the current resource state (its current representations and metadata) and, thus, prevent the request method from being applied if the target resource is in an unexpected state.

    Source: [RFC9110: HTTP Semantics, section 15.5.13](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.13)

    :::info

      Please refer to [Avoiding Lost Updates](../../../technical/lost-updates.md) for more details.

    :::

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The precondition given in one or more of the request-header fields evaluated to false when it was tested on the server.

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

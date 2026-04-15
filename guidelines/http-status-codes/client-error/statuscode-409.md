---
title: 409 Conflict
---

# 409 Conflict

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `409 Conflict` indicates that a [Business Error](../../../basics/definitions.md#business-error)
    was detected by the API provider that prevented the successful processing of the requested operation.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** be used to report a [Business Error](../../../basics/definitions.md#business-error),
    defined as a scenario where the requested operation could not be fulfilled due to some underlying business rule or conflict.

    The `409 Conflict` **MUST NOT** be used to signal any other outcome than a Business Error.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    no

  </TabItem>

  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed for an operation if it might return this status code.

    The relevant Business Errors that can occur for an API operation **SHOULD** be clearly stated in the description of the concerned operation in the API Specification, and more elaborated information **SHOULD** be provided in the [complementary documentation](../../../basics/documentation.md#complementary-documentation).

  </TabItem>
  <TabItem value="header" label="Related Headers">

    - [`X-Business-Context`](../../http-headers/proprietary-headers/x-business-context.md)
    - [`X-Idempotency-Key`](../../http-headers/proprietary-headers/x-idempotency-key.md)

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md).

    It **MUST** include a meaningful Problem Message according to the definition in the [Error Message](../../../models/error-message.md) guideline.

    It **SHOULD** contain an indication if and under which circumstances execution of the operation will be possible.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST** evaluate the [Error Object](../../../models/error-message.md) received in the response and react corresponding to the cause of the error.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

For a detailed consideration of which status code is to be used to signal a business error, see the corresponding technical use case on [Business Errors](../../../technical/business-error.md).

The response codes `400`, `409` and `422` **MUST** also be used in conjunction with the header [`X-Idempotency-Key`](../../http-headers/proprietary-headers/x-idempotency-key.md).

## Implementation

When a provider cannot successfully fulfill a request to a request to perform an operation due to a business error, it **MUST** reject the request with the `409 Conflict` status code, providing more detailed information on the cause of rejection in an [Error object](../../../models/error-message.md) as response payload.

For each operation for which the API provider might detect a business error that prevents the successful execution of the requested function,
the `409 Conflict` status code **MUST** be listed in the API Specification, with the Error object as response payload.

## Assessment

If the `409 Conflict` status code is listed for an operation, not providing an Error object as payload must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no commonly accepted REST-specific semantics of a `409 Conflict` error.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.10](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.10) defines:

    The `409 Conflict` status code indicates that the request could not be completed due to a conflict with the current state of the target resource.

    This code is used in situations where the user might be able to resolve the conflict and resubmit the request. The server **SHOULD** generate content that includes enough information for a user to recognize the source of the conflict.

    Conflicts are most likely to occur in response to a `PUT` request. For example, if versioning were being used and the representation being `PUT` included changes to a resource that conflict with those made by an earlier (third-party) request, the origin server might use a `409` response to indicate that it can't complete the request. In this case, the response representation would likely contain information useful for merging the differences based on the revision history.

    Source: [RFC9110: HTTP Semantics, section 15.5.10](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.10)

    :::info related Technical Use Case

      Please refer to [Business Error](../../../technical/business-error.md) for more details.

    :::

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The request could not be completed due to a conflict with the current state of the target resource.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The request could not be completed due to a conflict with the current state of the target resource.\
    This code is used in situations where the user might be able to resolve the conflict and resubmit the request.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

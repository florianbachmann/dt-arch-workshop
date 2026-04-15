---
title: 422 Unprocessable Content
---

# 422 Unprocessable Content

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `422 Unprocessable Content` status code **MUST NOT** be used by any API Provider, except in a certain use case.
    Only in case of using the header ``X-Idempotency-Key`` this status code **MUST** be used by an API Provider.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST** be used by API Provider only in conjunction with the header ``X-Idempotency-Key`` .

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    no

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    `X-Idempotency-Key`: see [X-Idempotency-Key](../../http-headers/proprietary-headers/x-idempotency-key.md)

  </TabItem>
  <TabItem value="response" label="Response Payload">

    not relevant

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    does have to expect this status code only if they provided the header ``X-Idempotency-Key``.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

See the [Business Error](../../../technical/business-error.md#analysis-of-discussed-alternatives) technical use case for the rationale of not using this status code to convey business errors.

See the [X-Idempotency-Key](../../http-headers/proprietary-headers/x-idempotency-key.md) use case for the rationale of using this status code to solve the retry problem.
The response codes `400`, `409` and `422` **MUST** also be used in conjunction with the header [`X-Idempotency-Key`](../../http-headers/proprietary-headers/x-idempotency-key.md).

## Implementation

No implementation required.

### Example API Spec

:::tip (collapsed) Example API Specification for status code "422"

```yaml showLineNumbers {28-29,37-38,45-59}
<Snippet src="/standards-and-security/api-guidelines/snippets/http-status-codes/422.oas.yaml"/>
```

:::

## Assessment

NONE

## Exceptions

Only in conjunction with header `X-Idempotency-Key`.

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    See the [Business Error](../../../technical/business-error.md#analysis-of-discussed-alternatives) technical use case for the rationale of not using this status code.

    The decision to instead use `409 Conflict` status code to indicate the occurrence of a business error originates from the original release of the API Standards and Conventions, up to version 1.0.9. An agreement to select another status code and e.g. to align with the M-API guidelines could not been met.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.21](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.21) defines:

    The `422 Unprocessable Content` status code indicates that the server understands the content type of the request content (hence a `415 Unsupported Media Type` status code is inappropriate), and the syntax of the request content is correct, but it was unable to process the contained instructions.

    For example, this status code can be sent if an XML request content contains well-formed (i.e., syntactically correct), but semantically erroneous XML instructions.

    Source: [RFC9110: HTTP Semantics, section 15.5.21](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.21)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The request was well-formed but was unable to be followed due to semantic errors.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Business errors blocked request processing. It isn't used as HTTP response code when resource is created.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

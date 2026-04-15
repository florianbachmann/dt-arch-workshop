---
title: 403 Forbidden
---

# 403 Forbidden

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `403 Forbidden` status code indicates that the authenticated consumer and/or user is not authorized
    to perform the requested operation on the target resource.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider, if for the request it could not be verified (by validating the access token) that the request was transferred via the API Gateway TARDIS.

    **MUST** be used by the API's provider, if for a request the authenticated consumer and/or user is not authorized
    to perform the operation on that resource.

    **MUST NOT** be used, if the existence of the addressed resource must not be revealed to the consumer and/or its user.
    Instead, `404 Not Found` must be returned.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for each operation.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    [`Authorization`](../../http-headers/standard-headers/authorization.md) is used in requests to submit the Gateway Token.
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST NOT** return any payload.

    In particular, the response **MUST NOT** reveal any information on the target resource.

  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat this request without modification.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

As defined in the guideline on [Last Mile Security](../../../security/last-mile-security.md),
the provider must validate the Gateway Token received with every request, and in case of failure must reject the request
with status code `401 ``resp. 403 Forbidden`, depending on the claim that failed validation.

For details when to use which status, see the pseudocode implementation in the [TARDIS Customer Manual](https://docs.devops.telekom.de/docs/developer-tools/tardis/stargate/#implement-a-check-for-gateway-token-validation-mandatory).

Note that validation of the gateway token ensures that the request did not bypass the API gateway, and it also ensures
that the consumer in his subscription was granted the scopes included in the token;
scopes may be required for either the API as a whole or on operation-specific level;
for details see the definition of security schemes in the respective standard for formulating
the [API Specifications](../../../basics/api-specification.md).

:::warning Avoid revealing the existence of the targeted resource

If for a request that addresses a dedicated entity (by including its `id` in the path) the existence of the
targeted resource must not be revealed to the consumer and/or its user,
the [`404 No Found`](statuscode-404.md) status code should be used instead.\
This solution is preferred over using a `403 Forbidden` response.

:::

:::warning Excluding resources for which authorization is insufficient

If for a request that targets a set of otherwise unspecified resources (e.g. a `GET` with query parameters),
the request may only be performed on those resources of the query result for which the consumer resp. user
is authorized to execute the operation, and it may only return those resources in the response payload.\
The insufficient authorization must not be indicated in the response, e.g. by using any of the mentioned status codes,
but that status code must be used that would be returned if these resources were excluded by the query condition.\
In particular, an otherwise successful search request (`GET` with query parameters) must be answered by a [`200 OK`](../success/statuscode-200.md)
response with only those resources in the payload array the consumer and the user are authorized to retrieve.

:::

## Implementation

The `403 Forbidden` status code must be listed for any operation in the API Specification.

This is also required if the provider chooses for an operation to use only the `404 Not Found` status code
to not reveal the existence of the target resource, so that this behavior is not made known to the consumers.

:::warning 401 vs. 403

    The most situations when to use 401 or 403 are quite clear:

    - 401 Unauthorized: Client does not present (valid) authorization, when authorization is required.
    - 403 Forbidden: Client presents valid authorization for the resource or the operation, but lacks permission for the requested action on the resource (i.e. Client can read but not modify resources or client is not allowed to address certain resources).

    But there are some edge cases where it is not that clear which status code to use, e.g. if an client calls an API with an valid authorization but the authorization instance is not accepted by the API provider, or in context of using scopes.
    In such worthy of discussion situations, it's up to the API provider to decide which status code to use because the ``403 Forbidden`` status code is to be used whenever "the server understood the request but _refuses_ to fulfill it"[^1] or "the server _considers_ them [the authentication credentials] insufficient to grant access."[^1].

:::

## Assessment

The `403 Forbidden` must be defined in the API Specification for every operation.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In REST context, the `403 Forbidden` status code usually indicates that the consumer is not entitled to access a specific resource.\
    Note that this revealed information on the existence of the resource, in contradiction to secrecy requirements.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.4) defines:

    The `403 Forbidden` status code indicates that the server understood the request but refuses to fulfill it.

    A server that wishes to make public why the request has been forbidden can describe that reason in the response content (if any).

    If authentication credentials were provided in the request, the server considers them insufficient to grant access. The client **SHOULD NOT** automatically repeat the request with the same credentials. The client **MAY** repeat the request with new or different credentials. However, a request might be forbidden for reasons unrelated to the credentials.

    An origin server that wishes to "hide" the current existence of a forbidden target resource **MAY** instead respond with a status code of `404 Not Found`.

    Source: [RFC9110: HTTP Semantics, section 15.5.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.4)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD** be used to forbid access regardless of authorization state.

    For example, a client may be authorized to interact with some, but not all of a REST API’s resources.
    If the client attempts a resource interaction that is outside of its permitted scope, the REST API should respond with `403`.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    It's used when the authentication succeeded but authenticated user doesn't have permission to the request resource.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

[^1]: [RFC9110: HTTP Semantics, section 15.5.4 (403 Forbidden)](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.4)

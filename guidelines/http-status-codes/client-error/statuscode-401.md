---
title: 401 Unauthorized
---

# 401 Unauthorized

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `401 Unauthorized` status code indicates that the consumer or,
    when using human to machine authentication, the user on whose behalf the consumer issues the request,
    did not provide credentials that enables authentication of the consumer and/or the user.

    The `401 Unauthorized` status code **MUST NOT** be used to indicate
    that an authenticated consumer resp. user is not authorized to access the API
    or perform the request at all or on the targeted resource(s). For this, use the
    [`403 Forbidden`](statuscode-403.md) status code instead.

  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider, if for the request it could not be verified (by validating the access token) that the request was transferred via the API Gateway TARDIS.

    **MUST** be used by the API's provider for an operation if the service providing the API
    implements authentication checks in addition to the checks performed by the API gateway
    or upstream identity management systems.

    **MUST NOT** be used otherwise.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible:  
    e.g. by TARDIS trying to authenticate the consumer or user,
    and when the token is expired.
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for any operation.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    **MUST** return a [`WWW-Authenticate`](../../http-headers/standard-headers/www-authenticate.md) header field containing at least one challenge applicable to the target resource,
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST NOT** return any payload.

    In particular, the response **MUST NOT** reveal any information on the target resource.

  </TabItem>
  <TabItem value="consumer" label="Consumer">
    The request **MUST NOT** be repeated unmodified.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

In context of APIs exposed via the TARDIS API Gateway (Stargate or Spacegate), the gateway in collaboration with its identity management system IRIS performs authentication of the consumer application, and if authentication of the actual user is required, the corresponding human to machine authentication is performed
by an identity management system connected to the consumer or any upstream application.\
Rejection of requests due to missing or invalid authentication credentials usually takes place in those places, and the request does not reach the API provider, and thus the provider is not the originator of the rejection.

As defined in the guideline on [Last Mile Security](../../../security/last-mile-security.md),
the provider must validate the Gateway Token received with every request, and in case of failure must reject the request
with status code `401 ``resp. 403 Forbidden`, depending on the claim that failed validation.

For details when to use which status, see the pseudocode implementation in the [TARDIS Customer Manual](https://docs.devops.telekom.de/docs/developer-tools/tardis/stargate/#implement-a-check-for-gateway-token-validation-mandatory).

When the API provider applies further authorization checks, the place of denial is the provider, so that when using the `401 Unauthorized` response, that status code must be listed for the corresponding operation in the API Specification.

:::note

**Authenticated but not authorized**

If the consumer resp. user is authenticated, but is not authorized to perform the operation on a
specific resource identified by its URI (usually by including the resource's ID as last part of the URI),
the [`403 Forbidden`](statuscode-403.md) or the [`404 No Found`](statuscode-404.md) status code must be used instead,
depending on whether the existence of the target resource may be revealed to the consumer and user or not.

For a request that targets via some kind of query condition a set of otherwise unspecified resources
(e.g. a `GET` with query parameters), the request may only be performed on those resources of
the query result for which the consumer resp. user is authorized to execute the operation,
and it may only return those resources in the response payload.\
The insufficient authorization must not be indicate in the response, e.g. be using any of the mentioned status codes.

:::

## Implementation

The `401 Unauthorized` status code must be listed for an operation in the API Specification especially if the provider implements its own authentication checks in addition to those applied by the upstream gateway or identity management system.

:::info

**401 vs. 403**

The most situations when to use 401 or 403 are quite clear:

- 401 Unauthorized: Client does not present (valid) authorization, when authorization is required.
- 403 Forbidden: Client presents valid authorization for the resource or the operation, but lacks permission for the requested action on the resource (i.e. Client can read but not modify resources or client is not allowed to address certain resources).

But there are some edge cases where it is not that clear which status code to use, e.g. if an client calls an API with an valid authorization but the authorization instance is not accepted by the API provider, or in context of using scopes.\
In such worthy of discussion situations, it's up to the API provider to decide which status code to use because the `403 Forbidden` status code is to be used whenever "the server understood the request but _refuses_ to fulfill it"[^1] or "the server _considers_ them \[the authentication credentials] insufficient to grant access."[^1].

:::

## Assessment

Based on static analysis of the API specification it is not possible to decide if the `401 Unauthorized` status code is rightfully listed in the API Specification or missing from it. Therefore, both presence and absence of this status code is permitted and not reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources that have been taken into consideration when formulating the above guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP status code.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.2) defines:

    The `401 Unauthorized` status code indicates that the request has not been applied because it lacks valid authentication credentials for the target resource.

    The server generating a `401` response **MUST** send a `WWW-Authenticate` header field containing at least one challenge applicable to the target resource.

    If the request included authentication credentials, then the `401` response indicates that authorization has been refused for those credentials.
    The user agent **MAY** repeat the request with a new or replaced `Authorization` header field.
    If the `401` response contains the same challenge as the prior response, and the user agent has already attempted authentication at least once,
    then the user agent **SHOULD** present the enclosed representation to the user, since it usually contains relevant diagnostic information.

    Source: [RFC9110: HTTP Semantics, section 15.5.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.2)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **MUST** be used when there is a problem with the client’s credentials.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Wrong or no authentication ID/password provided.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

[^1]: [RFC9110: HTTP Semantics, section 15.5.4 (403 Forbidden)](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.4)

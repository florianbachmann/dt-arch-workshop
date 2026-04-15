---
title: 201 Created
---

# 201 Created

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `201 Created` status code indicates that a request to create a new resource has been processed successfully.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used to indicate that a request to create a new resource has been processed successfully.

    :::note

      **Only `POST` creates new REST resources**

      In REST context, only a `POST` request is meant to create a new resource;
      a representation of the newly created resource is returned as response payload,
      including the newly assigned ID of that resource.

      Note that the ID cannot have been specified in the request.

    :::

    The `201 Created` status code **MUST NOT** be used for any other purpose.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for each `POST` request, if the provider implements synchronous handling of resource creation.

    None of the other requests may be used to create new resources.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    - The `Content-Type` header **MUST** be used in requests and responses to describe the format of the payload.
    - The `Location` header **SHOULD** be returned, containing the URL of the newly created resource.
    - The `Last-Modified` header **SHOULD** return the timestamp of resource creation.
    -  If the provider implements the optimistic locking mechanism to [avoid lost-updates](../../../technical/lost-updates.md), he **MUST** return the `ETag` header to return the created resource's entity tag.

  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST** return a representation of the newly created resource in the response payload, including at least the newly assigned ID of that resource.

    Note that the ID cannot have been specified in the request.

  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **SHOULD** accept the returned ID if later access or update to the new resource at a later point in time is intended.

    **MUST NOT** repeat the request, the resource already has been created, and creation is not idempotent.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

Using a specific status code `201 Created` (instead of e.g. `200 OK`) establishes the semantic difference to any other operation.

For more details, see the below section elaborating the REST context.

## Implementation

The `201 Created` status code **MUST** be specified in the API Specification for each `POST` operation.

The `201 Created` status code **MUST NOT** be specified for any other operation.

## Assessment

If for a `POST` operation the `201 Created` status code is not listed, this must be reported.

If for any other operation the `201 Created` status code is listed, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.  
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the HTTP response methods are mapped to more specific semantics, as described on the [HTTP Request page](../../http-request).

    In particular, only `POST` requests are meant to be used to create REST resources.

    Other requests are not meant to create new resources. In particular:

    - `GET` only retrieves data and does not alter the server's state; in particular, it does not create a new resource.
    - `PUT` replaces an existing resource - identified by its ID - by some other resource under the same ID.
       Note that this contradicts the rule that IDs must not be reused for some other resource.
    - `PATCH` modifies an existing resource, but does not create a new one.
    - `DELETE` obviously does not create anything.

    In notification scenarios, one service might publish the fact that some resource has been created, modified or deleted.
    A subscriber to such events might use this to store information on the resource; but this is not the creation of a new resource, but only the creation of a local representation of a resource existing somewhere else.

    See [Successful Responses](../../http-response/2xx.md) on how to use this status code in your API specifications.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.3.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.2) defines:

    The `201 Created` status code indicates that the request has been fulfilled and has resulted in one or more new resources being created.

    The primary resource created by the request is identified by either a Location header field in the response or, if no Location header field is received, by the target URI.

    The `201` response content typically describes and links to the resource(s) created. Any validator fields (see [section 8.8 of RFC9110](https://www.rfc-editor.org/rfc/rfc9110#section-8.8)) sent in the response convey the current validators for a new representation created by the request. Note that the `PUT` method has additional requirements that might preclude sending such validators.

    Source: [RFC9110: HTTP Semantics, section 15.3.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.2)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **MUST** be used to indicate successful resource creation.
    Return message **SHOULD** contain a resource representation and a `Location` header with the created resource’s URI.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    [CAMARA API Design Guidelines, section 3.2](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#32-http-response-codes) (as of 23.06.2023) specifies as condition for using this status code:

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The request has been fulfilled and resource created. Resource is returned in the body of the message. Usually returned for successful POST API action.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

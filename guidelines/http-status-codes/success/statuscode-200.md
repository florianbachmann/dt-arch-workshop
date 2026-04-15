---
title: 200 OK
---

# 200 OK

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `200 OK` status code indicates that the request has been processed completely and successfully.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used if any of the following requests has been processed completely and successfully:

    - Request to retrieve a specific existing resource (`GET` by ID)
    - Request to search for resources matching some query criteria (`GET` with query parameters)
    - Request to completely replace a specific existing resource by some other resource under the same ID (`PUT`)
    - Request to modify properties of an existing resource (`PATCH`)

:::note Synchronous only

The condition of successful processing implies that processing has completed,
which excludes asynchronous processing. When the request is handled asynchronously,
it is not known if and when the actual processing will take place,
and whether it will succeed. Thus, `202 Accepted` must be returned instead.

:::

The `200 OK` status code **MUST NOT** be used for any other operation.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for each of the above listed operations if the provider implements synchronous behavior.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    - The `Content-Type` response header **MUST** indicate the media type used to format the payload.
    - In responses to `GET` or `HEAD` with ID or with query parameters, the API provider **SHOULD** send any available validator fields for the selected representation, with both an `ETag` and a `Last-Modified` date being preferred.
    - In responses to state-changing methods, any validator fields sent in the response convey the current validators for the new representation formed as a result of successfully applying the request semantics.

    Note that the `PUT` method has additional requirements that might preclude sending such validators.

    For details, see [Section 8.8 of the HTTP Specification](https://www.rfc-editor.org/rfc/rfc9110#section-8.8).

  </TabItem>
  <TabItem value="response" label="Response Payload">
    For all of the above operations, the response payload must contain the affected resource(s):

    - `GET` by ID returns a representation of the resource identified by the provided ID.
    - `GET` with query parameters returns an array of representations of all resources matching the provided query criteria - subject to [pagination](../../../technical/pagination/index.md). Note that the set of results might be the empty set, so the result array might be empty.
    - `PUT` returns a representation of the resource that replaced the resource identified by the provided ID.
    - `PATCH` returns a representation of the changed state of the affected resource.

  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **SHOULD** receive the returned representations of the selected resp. affected resources.

    **SHOULD NOT** repeat the request without modification, because it was processed successfully;
    special care must be taken in case of `PATCH` requests, it might change a property of the affected resource in a way that influences the outcome of any repetition of the request.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

This is the default status code to indicate successful processing of the request.\
It is used in all cases for which no more specific status code has been defined.

## Implementation

The `200 OK` status code must be specified for each of the above mentioned operations.

It must not be listed for any operation for which a more specific success status code is demanded.

## Assessment

If for any of the above listed operations n either the `200 OK` nor the `202 Accepted` status code is listed, this must be reported.

If for any other operation the `200 OK` status code is listed, this must be reported with "ERROR" severity.

## Exceptions

When the provider of an API processes any operation asynchronously, it must respond with the `202 Accepted` status code.\
When the provider implements for an operation only the asynchronous behavior, only the `202 Accepted` success status code may be listed for that operation;
if for any of the above listed operations, the provider implements both the synchronous and the asynchronous behavior, both status codes `200 OK` and `202 Accepted` must be specified.

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the HTTP response methods are mapped to more specific semantics, as described on the [HTTP Request page](../../http-request).

    See [Successful Responses](../../http-response/2xx.md) on how to use this status code in your API specifications.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.3.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.1) defines:

    The 200 (OK) status code indicates that the request has succeeded.\
    The content sent in a `200` response depends on the request method.\
    For the methods defined by [RFC9110 Section 9](https://www.rfc-editor.org/rfc/rfc9110#section-9), the intended meaning of the content can be summarized as:

| Request Method  | Response content                                                                         |
| --------------- | ---------------------------------------------------------------------------------------- |
| `GET`           | a representation of the target resource                                                  |
| `HEAD`          | a representation of the target resource, like `GET`, but without the representation data |
| `POST`          | a representation of the status of, or results obtained from, the action                  |
| `PUT`, `DELETE` | a representation of the status of the action                                             |
| `OPTIONS`       | a representation of communication options for the target resource                        |
| `TRACE`         | a representation of the request message as received by the server returning the trace    |

    Aside from responses to `CONNECT`, a `200` response is expected to contain message content unless the message framing explicitly indicates that the content has zero length. If some aspect of the request indicates a preference for no content upon success, the origin server ought to send a `204 No Content` response instead. For `CONNECT`, there is no content because the successful result is a tunnel, which begins immediately after the `200` response header section.

    A `200` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    In `200` responses to `GET` or `HEAD`, an origin server **SHOULD** send any available validator fields for the selected representation, with both an entity tag and a `Last-Modified` date being preferred.

    In `200` responses to state-changing methods, any validator fields sent in the response convey the current validators for the new representation formed as a result of successfully applying the request semantics. Note that the `PUT` method has additional requirements that might preclude sending such validators.

    Source: [RFC9110: HTTP Semantics, section 15.3.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.1)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD** be used to indicate nonspecific success.\
    **MUST NOT** be used to communicate errors in the response.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Response to a successful REST API action.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

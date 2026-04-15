---
title: 204 No Content
---

# 204 No Content

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `204 No Content` status code indicates success of a `DELETE` operation.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider to indicate success of a `DELETE` operation.

    **MUST NOT** be used for any other operation.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for any `DELETE` operation.

    **MUST NOT** be listed for any other operation.

  </TabItem>
  <TabItem value="header" label="Related Headers">
    no
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST NOT** return any payload, because the resource has been deleted and no longer exists.
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat this request without modification.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

### Analysis of Existing APIS

Many APIs on TARDIS production list the `204` status code; the most common uses - non exhaustive list - are:

- success response on a `DELETE` operation
- indication that a notification has successfully been sent, without returning the sent notification
- a search request (`GET` with query parameters) did not find any resources matching the search criteria

There are also several invalid uses which are not allowed by these guidelines, mainly due to the REST context:

- cases that via the `202 No Content` response claim to provide no content in the response, by at the same time defining a response payload (both cases exist, a success response payload, as well as an Error object) - for sure no valid application of this status code
- indication that a `POST` updated an existing resource provided in the request, so that returning it is assumed not to be necessary - surely an invalid application; in fact not only of the `204`, but mainly of the `POST`, which never is meant to perform an update, but only to create a new resource.
- indication that a `PATCH` updated an existing resource according to the provided change specification, but the changed resource could not be returned (there is no description of any reason why that might be the case)
- the consumer used the value `204-no-content` of the custom request header `X-Expect` (not defined by these guidelines) to express that the consumer does not want to receive any content - a similar use case is currently being discussed by TM Forum for the OpenAPI V5 release and thus might become valid in future
- as result of a `DELETE`, while there is also a `200 OK` listed for the same operation, without defining any response payload - it is not clear what the difference between the two might be, so one of these must be seen as invalid
- as successful result of a retrieval request (`GET` with resource ID in the URL) that did not find the resource - this does not make sense, because trying to retrieve a resource by its ID implies that the ID is known to the consumer, which either is a situation where the resource once existed and some other API provided an outdated reference to the consumer, or a misuse of the retrieval request to try to find a resource by some "guessed" ID value, which must be valued as security violation. In both cases, it is not a success, but a client error which must be replied by rejecting the request with a [`404 Not Found`](../client-error/statuscode-404.md) response.
- indication that in a search (`GET` with query parameters) the end of pagination has been reached - since the end of pagination can be derived from the `Paging` object returned in previous page retrievals (see the [Pagination](../../../technical/pagination/index.md) technical use case) before retrieving the next page, this situation is an incorrect implementation on the consumer side, which must be rejected as `400 Bad Request`.
- and many many more very peculiar cases ...

This shows that a very precise definition of the cases that may be indicated by the `204 No Content` status code is required, in order to achieve a consistent behavior of our APIs.

Taking into consideration that all operations other than `DELETE` are required to return some payload:

- `GET` by ID returns the found resource
- `GET` by Query returns an array containing the found resources; the array is empty if nothing was found
- `POST` returns the newly created resource
- `PUT` returns the resource that replaced the previous one
- `PATCH` returns the modified resource
- asynchronous operations return some object that can be used to retrieve the status of the operation

we restrict the `204 No Content` on the `DELETE` operation and demand that this is the only success response code to be used.

## Implementation

The `204 No Content` status code **MUST** be specified for any `DELETE` operation in the API Specification.

## Assessment

If for a `DELETE` operation the `204 No Content` status code is not specified in the API Specification, this must be reported.

If for any other operation the `204 No Content` status code is specified in the API Specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the HTTP response methods are mapped to more specific semantics, as described on the [HTTP Request page](../../http-request).

    See [Successful Responses](../../http-response/2xx.md) on how to use this status code in your API specifications.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.3.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.5) defines:

    The `204 No Content` status code indicates that the server has successfully fulfilled the request and that there is no additional content to send in the response content.

    Metadata in the response header fields refer to the target resource and its selected representation after the requested action was applied.

    For example, if a `204` status code is received in response to a `PUT` request and the response contains an `ETag` field, then the `PUT` was successful and the `ETag` field value contains the entity tag for the new representation of that target resource.

    The `204` response allows a server to indicate that the action has been successfully applied to the target resource, while implying that the user agent does not need to traverse away from its current "document view" (if any). The server assumes that the user agent will provide some indication of the success to its user, in accord with its own interface, and apply any new or updated metadata in the response to its active representation.

    For example, a `204` status code is commonly used with document editing interfaces corresponding to a "save" action, such that the document being saved remains available to the user for editing. It is also frequently used with interfaces that expect automated data transfers to be prevalent, such as within distributed version control systems.

    A `204` response is terminated by the end of the header section; it cannot contain content or trailers.

    A `204` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.3.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.5)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD** be used when the response body is intentionally empty.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The server has successfully fulfilled the request and that there is no additional content to send in the response payload body.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

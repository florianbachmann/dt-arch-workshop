---
title: 404 Not Found
---

# 404 Not Found

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `404 Not Found` status code indicates that the [identifier](../../../models/identifiers.md)
    the consumer included as part of the request URI in order to address a dedicated resource
    is not known to the provider.

    This status code might also indicate that the addressed server, base path, API version, or resource endpoint does not exist.

    :::warning Use `404 Not Found` for these operations only

      The following operations address a single resource by including its identifier in the URI:

      - `GET` with ID - retrieve a specific resource
      - `HEAD` with ID - its "pre-flight" analogue
      - `PATCH` - modify properties of a specific resource
      - `PUT` - replace all property values of a specific resource by new values
      - `DELETE` - remove a specific resource

      Only for these operations the `404 Not Found` status code may be used!

      For `DELETE` the use of this status code is optional, for the others it is mandatory!

    :::

    :::danger Do NOT use "404 Not Found" for these operations & Use Cases

      The following operations do not address a single resource:

      - `GET` without ID - addresses the collection of resources of a given type, may or may not filter the results by query parameters.
      - `HEAD` without ID - its "pre-flight" analogue
      - `POST` - create a new resource; the ID will be created by the provider and thus cannot be provided by the consumer.

      For these operations, the use of the `404 Not Found` status code is strictly forbidden!

    :::

  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider if a request addresses a specific resource
    by including its [identifier](../../../models/identifiers.md) as part of the request URI,
    and that resource is not available at the provider.

    This status code **MUST** also be reported in favour of a [`403 Forbidden`](statuscode-403.md) response
    when the resource exists, but the consumer is not entitled to access it and must not know that it exists.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible:

    This status code might also be returned by some intermediary network element,
    including TARDIS and the provider's infrastructure,
    and also by the used implementation framework (e.g. Spring),
    for example if the addressed server, base path, API version, or resource endpoint does not exist.

  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed in the [API Specification](../../../basics/api-specification.md) for any operation
    that addresses a single resource by including its [identifier](../../../models/identifiers.md) as part of the request URI.

    **MUST NOT** be listed for any other operation.

  </TabItem>
  <TabItem value="header" label="Related Headers">
    none
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **MUST NOT** return any payload in a request to a main resource.

    **MAY** return an [Error Object](../../6_models  /error-message.md)
    in a request to a sub-resource (e.g. `GET ../mainResource/{id}/subResource/{subId}`),
    and then **MUST** indicate whether the main-resource or only the sub-resource could not be found.

  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat this request.

    In case of requests to a sub-resource the consumer **SHOULD** investigate if an Error Object is returned,
    and if it indicates whether the main- or the sub-resource could not be found.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

The described constellation can only occur in context of the following HTTP methods:

- `GET` and `HEAD` with a dedicated resource's URI, representing a retrieval of a dedicated resource
  (see also the description in the REST context section below)
- `PUT` with a dedicated resource's URI, representing a replacement of a dedicated resource by some other resource
- `PATCH` with a dedicated resource's URI, representing a modification of a dedicated resource

Although also a `DELETE` usually uses a resource's URI to address that resource,
failure to find that resource does not have to be reported as error,
because the result of the operation is independent on whether the resource could be found by the provider or not.

These constellations can rightfully occur because the consumer has got some resource together with related resources referred to by their IDs (e.g. a `Product` referring to its owner modelled as a `PartyRef` sub-resource), and the sub-resource has been deleted.\
This can not only happen if the deletion took place after the reference has been obtained by the consumer; it can also occur before, when the provider of the API from which the consumer obtained the main resource was not aware that the referred sub-resource has already been deleted.\
The consumer will then not be aware of the deletion, and trying to retrieve the referred resource will fail with the `404 Not Found` status code.

Consumers must be prepared to cope with such a situation.

:::warning Security-relevant event

Occurrence of the `404 Not Found` status code might also indicate a possible security breach:

A malicious consumer might try out if a resource with some "thought-up" ID exists, e.g. by increasing a known ID, or by trying to find a pattern to derive a valid ID from from a set of known IDs.

**Such a situation MUST be regarded as serious security event, and MUST be handled as required by corresponding security rules**

:::

Due to the potential security cause, repeated occurrences of `404 Not Found` rejections **MUST** be investigated.\
For this to be feasible, implementations that might obscure the discovery of such situations must be avoided.

In particular, the `404 Not Found` **MUST NOT** be used to indicate that a query request (GET without ID, but with query criteria) did not find any resources matching the filter criteria.

Also, searches not finding any matches is neither a [client error](../../../basics/definitions.md#client-errors), a [business error](../../../basics/definitions.md#business-error), nor a [service fault](../../../basics/definitions.md#service-faults), but a correct outcome of the search. Thus, the correct response is a `200 OK`, with the empty set (array without any element) returned.

:::warning Error KPIs

This rule is also particularly important because the ratio of error responses in relation to successfully processed requests are valued as quality KPI of our API landscape. Wrongly reporting correctly processed requests as errors indicate misleading signals to IT management.

:::

## Implementation

The API Specification **MUST** list the `404 Not Found` status code for each operation that
addresses a dedicated resource via the resource's URI.\
Exception: For a `DELETE`, this status code is optional.

The API Specification **MUST NOT** list the `404 Not Found` status code for `GET` operations
that address a set of resources via query criteria.

A `404 Not Found` response specification **MUST NOT** define any response content.

### Bad Practices

#### Use Case 1: Get with ID as Query Parameter

Using an identifier in a `GET` or `HEAD` method as a query parameter and returning a `404` response if there is no such resource.

Instead, include the identifier in the URI.

Do not establish a "single resource retrieval", i.e. a `GET with ID` in the above sense,
but handle it in the same way as a search task.

#### Use Case 2: Get with Query Parameter & Empty Result List

Using a `GET` or `HEAD` method with a query parameter and returning a `404` response if there is no such resource.

Instead, return a `200` response code with the empty list because the request is technical successful and the correct answer the the chosen query parameters is an empty list.

#### Use Case 3: Get by ID & Checking Existence

Using a Get-by-ID request to check if the resource with the ID exists.

Instead, use a Get request to retrieve all or a subset of the resources, then loop through the result list and check if the resource with the ID exists, and then retrieve the resource with a Get-by-ID.\
(yes, you trade this against 2 requests instead of 1. But: if you need to verify an ID in this kind of way, where did you get the questionable ID from in the first place???)

## Assessment

Operations for endpoints that address a dedicated resource via its URI and
that do not list the `404 Not Found` status code must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, one has to distinguish two semantically different uses of the HTTP GET method:

    - **Retrieval** requests unambiguously identify a dedicated resource for which they want to get a representation,
      by including the resource's `id` as part of the target URI.
      The existence of that resource is known to them in prior, or at least can be assumed to be true,
      e.g. because they received a reference to that resource from some other API, containing the `id`.
      The successful response returns a representation of the identified resource.
      If that request fails, this indicates an error (the reference is either wrong or the referred resource
      has been deleted and the reference is a "left-over" that still exists due to decoupling of these APIs,
      or the consumer is not entitled to access and know about that resource).
      The request must therefore be rejected, by reporting either a `404 Not Found` or a `410 Gone` status code.
    - **Search** requests do not unambiguously address a single resource via its `id`, but provide search criteria,
      usually as query request parameters. The expectation is to get representations of all resource that
      these criteria and that the consumer is entitled to access and know about.
      The successful response returns an array of these representations.
      If no resource matching the criteria is found, this is not an error, but expresses the fact that no resource
      fulfills the criteria. The requested function has been executed successfully, not returning any results.
      Consequently, the response must have status code `200 OK`, returning an empty array.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.5) defines:

    The `404 Not Found` status code indicates that the origin server did not find a current representation for the target resource or is not willing to disclose that one exists.

    A `404` status code does not indicate whether this lack of representation is temporary or permanent; the `410 Gone` status code is preferred over `404` if the origin server knows, presumably through some configurable means, that the condition is likely to be permanent.

    A `404` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.5.5](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.5)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **MUST** be used when a client’s provided URI cannot be mapped to a resource URI.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    When a non-existent resource is requested.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

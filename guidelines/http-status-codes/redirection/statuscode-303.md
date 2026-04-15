---
title: 303 See Other
---

# 303 See Other

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `303 See Other` status code **MUST NOT** be used.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API's provider.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST NOT** be listed.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    none
  </TabItem>
  <TabItem value="response" label="Response Payload">
    not relevant
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    not relevant
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

The `303 See Other` is usually used on a `POST` request that is meant to start some longer activity,
when the provider is not able to return in the response a status of that activity.\
Instead, the response is supposed to provide the [`Location`](../../http-headers/standard-headers/location.md) header,
containing the URI from which the consumer can retrieve the status of the activity.

In REST context, and in particular in TM Forum OpenAPIs,
such potentially long-lasting activities are modelled as "task resources",
which are `POST`ed to the API, and the response either contains the result,
or the task resource with an `id` that the consumer can retrieve via a `GET`to that `id` from the same endpoint.

Therefore, communicating a different URI via a `303`response is not needed.

For details, see chapter 8 of part 1 of the [TM Forum API Design Guidelines](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/).

## Implementation

The `303 See Other` status code must not be listed for any operation in the API Specification.

## Assessment

If the `303 See Other` status code is listed in the API Specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP status code.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.4.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.4) defines:

    The `303 See Other` status code indicates that the server is redirecting the user agent to a different resource,
    as indicated by a URI in the `Location` header field, which is intended to provide an indirect response to the original request.

    A user agent can perform a retrieval request targeting that URI (a `GET` or `HEAD` request if using HTTP),
    which might also be redirected, and present the eventual result as an answer to the original request.
    Note that the new URI in the `Location` header field is not considered equivalent to the target URI.

    This status code is applicable to any HTTP method.
    It is primarily used to allow the output of a `POST` action to redirect the user agent to a different resource,
    since doing so provides the information corresponding to the `POST` response as a resource that can be separately identified, bookmarked, and cached.

    A `303` response to a `GET` request indicates that the origin server does not have a representation
    of the target resource that can be transferred by the server over HTTP. However,
    the Location field value refers to a resource that is descriptive of the target resource,
    such that making a retrieval request on that other resource might result in a representation
    that is useful to recipients without implying that it represents the original target resource.
    Note that answers to the questions of what can be represented, what representations are adequate,
    and what might be a useful description are outside the scope of HTTP.

    Except for responses to a `HEAD` request, the representation of a `303` response ought to contain
    a short hypertext note with a hyperlink to the same URI reference provided in the `Location` header field.

    Source: [RFC9110: HTTP Semantics, section 15.4.4](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.4)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD** be used to refer the client to a different URI – can be used with a `Location` header containing the URI of a resource that shows the outcome of an asynchronous task.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly state rules on the use of the 3xx (redirection) response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

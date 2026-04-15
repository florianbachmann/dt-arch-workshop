---
title: 501 Not Implemented
---

# 501 Not Implemented

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `501 Not Implemented` status code indicate that the API's provider cannot fulfill
    the request because the corresponding functionality has not been implemented.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST NOT** be used.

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

    does not have to be prepared to cope with rejections with this status code.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    yes

  </TabItem>
</Tabs>

## Rationale

The API Specification is supposed to establish a contract with which the provider
promises to its existing and prospective consumers a clearly and comprehensively defined functionality.
Not implementing any of these promised services is a serious violation of this contract.

In particular, when basing an API implementation on a standard API (e.g. a TM Forum OpenAPI),
and not fully realizing all details defined in the API Specification originating from the standard,
the not implemented details must be removed from the API Specification, so that it retains its contractual nature.

Nevertheless, there may be situations where incomplete implementations may be permissible.
For example, in a preliminary release on a development or testing environment,
partial implementations may already be provided to consumers before the full scope has been completed.

In exceptional cases, due to urgency of business requirements, production deployment of incomplete implementations
might also be acceptable for a short period of time, but must be completed as soon as feasible.

This status code may also be appropriate to indicate that some very specific combination of input values and/or
backend data cannot be processed as expected, because handling this combination has not been implemented,
and this exceptional constellation cannot be expressed by using the
[definition language used for the API Specification](../../../basics/api-specification.md).

For all such situations, the `501 Not Implemented` status code must be used to indicate to the consumer,
that he has tried to access a service that has not yet been realized.\
The details provided in the payload's Error object must explain what exactly has not been implemented,
and if and when implementation can be expected.

The existence of such incomplete implementations must be indicated by listing the `501 Not Implemented`
response for the concerned operation so that developers of the consumer's API become aware of the situation
and know that they must not expect the full functionality.\
As soon as the implementation has been completed, this status code must be removed from the API Specification.

## Implementation

The `501 Not Implemented` status code may be used to indicate to the API's consumer's developers
that they cannot expect that the functionality defined by the API Specification can already be relied on.\
The status code must be listed in the API Specification at the respective operations.

Deployment of APIs with missing or incomplete implementations on non-production environments is permissible.

Deployment of APIs with missing or incomplete implementations on production environments only permissible in exceptional cases.

## Assessment

The existence of a `501 Not Implemented` status code must be detected by the linter rules and reported.

Note that this does not indicate that the use of the status code is an ERROR,
but that exposing an incomplete implementation is, in particular on production.

## Exceptions

NONE

Note that using the `501 Not Implemented` status code indicates an incomplete implementation,
which in itself should be a rare exception. Therefore, exceptions from this rule are not acceptable at all.

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In the context of a REST API, the API Specification is supposed to establish a contract
    with which the provider promises to its existing and prospective consumers the clearly and comprehensively
    defined functionality. Not implementing any of the thus promised services is a serious violation of this contract.

    In particular, when basing an API implementation on a standard API (e.g. a TM Forum OpenAPI), and not fully realizing all details defined in the API Specification originating from the standard, the not implemented details must be removed from the API Specification, so that it retains its contractual nature.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.6.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.2) defines:

    The `501 Not Implemented` status code indicates that the server does not support the functionality required to fulfill the request.

    This is the appropriate response when the server does not recognize the request method and is not capable of supporting it for any resource.

    A `501` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.6.2](https://www.rfc-editor.org/rfc/rfc9110#section-15.6.2)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The server either does not recognize the request method, or it lacks the ability to fulfil the request.

    Usually this implies future availability (e.g., a new feature of a webservice API).

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Indicates that the server does not support the functionality required to fulfill the request.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

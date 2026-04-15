---
title: 300 Multiple Choices
---

# 300 Multiple Choices

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `300 Multiple Choices` status code **MUST NOT** be used.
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
    **MUST NOT** repeat this request without modification.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    yes
  </TabItem>
</Tabs>

## Rationale

Thinkable scenarios in which an API might provide several different representations of a resource are:

- different formats (expressed as media types) for representing the resource;\
  this is handled by defining a default for the media type used in responses,
  so that requests that do not explicitly request a specific format get that standard.
- different backends accessed through the same "overlay" API, each providing their own copy of the resource
  (e.g. data on a customer that is maintained in Fixednet as well as Mobile backends);
  the Overlay API then must either unify the representation of the data so that the consumer
  is not aware of the different data sources, or it must provide request parameters that enables the consumer to chose.

None of such (and possibly similar) scenarios are handled by responding with the `300 Multiple Choices` status code.

## Implementation

This status code **MUST NOT** be listed in the API Specification.

## Assessment

If the `300 Multiple Choices` status code is listed in the API Specification, this must be reported.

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

    [RFC9110 Section 15.4.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.1) defines:

    The `300 Multiple Choices` status code indicates that the target resource has more than one representation, each with its own more specific identifier, and information about the alternatives is being provided so that the user (or user agent) can select a preferred representation by redirecting its request to one or more of those identifiers.

    In other words, the server desires that the user agent engage in reactive negotiation to select the most appropriate representation(s) for its needs.

    If the server has a preferred choice, the server **SHOULD** generate a `Location` header field containing a preferred choice's URI reference. The user agent **MAY** use the `Location` field value for automatic redirection.

    For request methods other than `HEAD`, the server **SHOULD** generate content in the `300` response containing a list of representation metadata and URI reference(s) from which the user or user agent can choose the one most preferred. The user agent **MAY** make a selection from that list automatically if it understands the provided media type. A specific format for automatic selection is not defined by this specification because HTTP tries to remain orthogonal to the definition of its content. In practice, the representation is provided in some easily parsed format believed to be acceptable to the user agent, as determined by shared design or content negotiation, or in some commonly accepted hypertext format.

    A 300 response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    :::note

      The original proposal for the `300` status code defined the URI header field as providing a list of alternative representations, such that it would be usable for `200`, `300`, and `406` responses and be transferred in responses to the `HEAD` method. However, lack of deployment and disagreement over syntax led to both URI and Alternates (a subsequent proposal) being dropped from this specification. It is possible to communicate the list as a `Link` header field value (see [RFC8288](https://www.rfc-editor.org/rfc/rfc8288)) whose members have a relationship of "alternate", though deployment is a chicken-and-egg problem.

    :::

    Source: [RFC9110: HTTP Semantics, section 15.4.1](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.1)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly state rules on the use of the 3xx (redirection) response codes.

</TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Indicates that the request has more than one possible responses. The user-agent or the user should choose one of them.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

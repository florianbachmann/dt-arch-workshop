---
title: 410 Gone
---

# 410 Gone

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `410 Gone` status code indicates that access to the target resource is no longer available at the API provider and that this condition is likely to be permanent.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API Provider.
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
    yes
  </TabItem>
</Tabs>

## Rationale

Returning a `410 Gone` error indicates that the requested dedicated resource once existed, but has been deleted.

Deletion in REST context means that from the perspective of the consumers of the API the resource and any knowledge of its previous existence has vanished. And attempt by a consumer to gain information on the resource, including the fact of its previous existence, must fail. Consequently, this status code must not be returned, instead `404 Not Found` must be used.

This behavior **MUST** be realized irrespective of the implementation of deletion by the API provider or the backend holding the data:

- If the data has been deleted completely, the provider has no knowledge of its previous existence and thus cannot distinguish that `410 Gone` might be appropriate.
- If the data has not been deleted completely, the provider might still be able to detect that the resource once existed; nevertheless, this is an implementation detail that must not be made visible to consumers.

### Analysis of Existing APIs

So far, only very few APIs exposed on TARDIS specify the `410 Gone` status code. This does not justify its general application.

## Implementation

The provider must not implement in the API a distinction between never existence and ceasing of resources, and thus the `410 Gone` status code **MUST NOT** be used.

## Assessment

If this status code is listed in the API Specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    In REST context, a `410 Gone` might be used to indicate that the resource that the consumer wishes to access - i.e to retrieve by a `GET` by `id`, a `POST`, `PUT` or `DELETE` request - once existed, but meanwhile has been deleted.

    On the other hand, the behavior of an API must not depend on the internal implementation of the provider; in normal cases, deleted resources are not kept, and no information on its previous existence is available any longer. Therefore, after deletion, no knowledge on the resources existence must be made visible through the API.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.11](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.11) defines:

    The `410 Gone` status code indicates that access to the target resource is no longer available at the origin server and that this condition is likely to be permanent.

    If the origin server does not know, or has no facility to determine, whether or not the condition is permanent, the status code `404 Not Found` ought to be used instead.

    The `410` response is primarily intended to assist the task of web maintenance by notifying the recipient that the resource is intentionally unavailable and that the server owners desire that remote links to that resource be removed. Such an event is common for limited-time, promotional services and for resources belonging to individuals no longer associated with the origin server's site. It is not necessary to mark all permanently unavailable resources as "gone" or to keep the mark for any length of time -- that is left to the discretion of the server owner.

    A `410` response is heuristically cacheable; i.e., unless otherwise indicated by the method definition or explicit cache controls (see [RFC9111 Section 4.2.2: Calculating Heuristic Freshness](https://www.rfc-editor.org/rfc/rfc9111#section-4.2.2)).

    Source: [RFC9110: HTTP Semantics, section 15.5.11](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.11)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The requested resource is no longer available at the server and no forwarding address is known.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) neither recommend nor require the application of this status code.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

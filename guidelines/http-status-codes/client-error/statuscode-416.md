---
title: 416 Range Not Satisfiable
---

# 416 Range Not Satisfiable

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    `416 Range Not Satisfiable` status code indicates that the has rejected the value of the `Range` request header field because it cannot be satisfied.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MUST NOT** be used by any API Provider.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    no

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST NOT** be listed.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    - [`Range`](../../http-headers/standard-headers/range.md)

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST NOT** return any payload.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    does not have to be prepared that requests are rejected providing this status code.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Range requests are not supported.

:::info Range Requests will be supported by TMF OpenAPI V5

    The forthcoming TM Forum REST API Design Guidelines for Version 5 of the TMF OpenAPIs supports pagination by Range Requests.

    It should be anticipated that this will also be introduced here later.

:::

## Implementation

NONE

## Assessment

Defining status code `416 Range Not Satisfiable` in the API Specification must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    Range requests are used to retrieve only part of a given resource, where the only valid unit to measure the size of the range is defined to be `bytes`, see the [iana registry of range units](https://www.iana.org/assignments/http-parameters/http-parameters.xhtml#range-units). In context of REST resources, dissecting data by number of bytes is not meaningful, so that range requests ore not supported.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.5.17](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.17) defines:

    The `416 Range Not Satisfiable` status code indicates that the set of ranges in the request's `Range` header field has been rejected either because none of the requested ranges are satisfiable or because the client has requested an excessive number of small or overlapping ranges (a potential denial of service attack).

    Each range unit defines what is required for its own range sets to be satisfiable.

    A server that generates a `416` response to a byte-range request **SHOULD** generate a `Content-Range` header field specifying the current length of the selected representation.

    :::tip Example

      ```http
        HTTP/1.1 416 Range Not Satisfiable
        Date: Fri, 20 Jan 2012 15:41:54 GMT
        Content-Range: bytes */47022
      ```

    :::

    :::info

      Because servers are free to ignore `Range`, many implementations will respond with the entire selected representation in a `200 OK` response.\
      That is partly because most clients are prepared to receive a `200 OK` to complete the task (albeit less efficiently) and partly because clients might not stop making an invalid range request until they have received a complete representation.\
      Thus, clients cannot depend on receiving a `416 Range Not Satisfiable` response even when it is most appropriate.

    :::

    Source: [RFC9110 Section 15.5.17](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.17)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommends nor requires the application of this status code.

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

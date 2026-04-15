---
title: 207 Multi-Status
---

# 207 Multi-Status

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `207 Multi-Status` status code **MUST NOT** be used.

    :::warning

      **May Change in future**

      This is temporary only and may change in future;
      see the [Rationale](#rationale) section below.

    :::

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
    no
  </TabItem>
</Tabs>

## Rationale

### Analysis of Existing APIs

Analysis of existing APIs on TARDIS production shows many APIs that list the `207` response code, but:

- most of them state as description: "Warning or info",\
  in contradiction to the semantics defined by the HTTP standard;
- only few of them describe the status code as defined by the HTTP Standard: "Multi Status",\
  but the response then returns an `Error` object of some kind,
  but not anything like the "multi-status root element" mentioned in the HTTP Standard.

Both variants are not compliant to the HTTP Semantics and thus must be valued as incorrect.

### Mass Requests

REST Scenarios where different parts of a request may have to be reported in a `207 Multi-Status` response are:

- a `GET` request providing as query parameters a list of resource IDs that are to be returned
- a `POST` request providing as payload an array of resources to be created
- a `PUT` request providing a list of resource IDs to be replaced by other resources, also provided as request payload
- a `PATCH` request providing a change specification that not only defines which attributes are to be changed, but also to which resources (possibly all) the change has to be applied
- a `DELETE` request providing a list of resource IDs that are to be deleted

Note that none of such operations have been defined so far.\
They might be added to these guidelines at a later point in time.

But as far as no such "multi-requests" are covered by the guidelines, using the `207 Multi-Status` does not make sense.

When this status code will be allowed, a corresponding response object must be defined;
following the HTTP Standard, a "multi-status root element" should contain

- an array of individual "response elements",
- each
  - referring to one of the to be requested/created/replaced/changed/deleted resources and
  - containing the status code for that resource
  - and the corresponding response object, which depending on the status code is the resource, an Error object, or none at all

## Implementation

This status code **MUST NOT** be listed in the API Specification.

## Assessment

If the `207 Multi-Status` status code is listed in the API Specification, this must be reported.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.\
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    Differentiating the results of individual parts of a [Mass Request](#mass-requests) could be useful.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC4918 Section 11.1](https://www.rfc-editor.org/rfc/rfc4918.html#section-11.1) defines:

    The `207 Multi-Status` status code provides status for multiple independent operations.

    [RFC4918 Section 13](https://www.rfc-editor.org/rfc/rfc4918.html#section-13) details this as follows:

    A `Multi-Status` response conveys information about multiple resources in situations where multiple status codes might be appropriate.

    The default `Multi-Status` response body is a `text/xml` or `application/xml` HTTP entity with a `multi-status` root element.
    Further elements contain `200`, `300`, `400`, and `500` series status codes generated during the method invocation.
    `100` series status codes **SHOULD NOT** be recorded in a `response` XML element.

    Although `207` is used as the overall response status code, the recipient needs to consult the contents of the multi-status response body for further information about the success or failure of the method execution.
    The response **MAY** be used in success, partial success and also in failure situations.

    The `multi-status` root element holds zero or more 'response' elements in any order, each with information about an individual resource.
    Each `response` element **MUST** have an `href` element to identify the resource.

    Source: [RFC4918](https://www.rfc-editor.org/rfc/rfc4918.html)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    A `Multi-Status` response conveys information about multiple resources in situations where multiple status codes might be appropriate or a situation where response contains multiple 'statuses' over single resource (for example to return non-blocking warning messages).

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

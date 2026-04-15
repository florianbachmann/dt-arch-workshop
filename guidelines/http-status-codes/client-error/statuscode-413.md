---
title: 413 Content Too Large
---

# 413 Content Too Large

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `413 Content Too Large` status code indicates that a server involved in processing the request is not able or willing to accept the request payload because it is too large.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST NOT** be used by the API Provider because he **SHOULD NOT** impose any size limit on the content.

    If in an exceptional case the provider service has to impose a size limit on the content,\
    it **MUST** validate the content's size against that limit,\
    and if the limit is exceeded, it **MUST** respond with this status code.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST NOT** be listed in the normal case.

    **MUST** be listed in the exceptional case that the API's provider has to implement a size limit on the content of an operation request;\
    in that case, the size restriction **MUST** be mentioned in the `description` element of the operation for which this restriction is relevant.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    none

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST** return an [Error Object](../../../models/error-message.md), providing information on the size limit.

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST NOT** repeat the request unmodified.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Usually, it can be assumed that the service itself does not impose a size restriction on the request content and will therefore not issue such an error response.

Thus, in normal cases, the problem occurs only if the size of the content exceeds a size limit set by some network element or the infrastructure or framework used to implement or operate the provider service. In such cases, it cannot be expected that the error response then contains the defined [Error object](../../../models/error-message.md).\
Consequently, the service usually has no control over this error occurring and thus must not list it in the API Specification.\
On the other hand, consumers have to be able to cope with such a situation even if the API's specification does not list this status code.

Therefore, this status code does not have to - and due to the not provided Error object should not - be listed in the API Specification.

If in the exceptional case that a provider needs to implement a size limit, e.g. because the provider is a legacy application that cannot be adapted to cope with a large content,
this status code must be used, and as with any other error response issued by the provider service, the Error object must be included in the response, informing on the exceedance of the limit. To inform developers of consumers beforehand, the limit should be described in the API's documentation.

:::warning Existing Limits

In our IT landscape, limits on content size exist for APIs, imposed by TARDIS or the underlying cloud platforms.

For the current limits, see the [TARDIS User Manual Stargate](https://docs.devops.telekom.de/docs/developer-tools/tardis/stargate/#request-size-limitation) or [TARDIS User Manual Spacegate](https://docs.devops.telekom.de/docs/developer-tools/tardis/stargate/spacegate/#request-size-limitation).

:::

## Implementation

This status code does not have to - and due to the not provided Error object should not - be listed in the API Specification.

In the described exceptional case, when the content size limit is imposed by the API provider itself, this status code must be listed in the API Specification, with the Error object as payload to provide further information.

## Assessment

If status `413 Content Too Large` is listed as possible response in the API's specification, this must be reported as `info` severity.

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

    [RFC9110 Section 15.5.14](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.14) defines:

    The `413 Content Too Large` status code indicates that the server is refusing to process a request because the request content is larger than the server is willing or able to process.

    The server **MAY** terminate the request, if the protocol version in use allows it; otherwise, the server **MAY** close the connection.

    If the condition is temporary, the server **SHOULD** generate a `Retry-After` header field to indicate that it is temporary and after what time the client **MAY** try again.

    Source: [RFC9110: HTTP Semantics, section 15.5.14](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.14)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The server is refusing to process a request because the request entity is larger than the server is willing or able to process.

    Note that TMF630 states the name of this status code as "Request Entity Too Large".

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    Use it to signal that the request size exceeded the given limit e.g. regarding file uploads.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>

</Tabs>

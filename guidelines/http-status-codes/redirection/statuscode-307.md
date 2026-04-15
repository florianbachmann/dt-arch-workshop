---
title: 307 Temporary Redirect
---

# 307 Temporary Redirect

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `307 Temporary Redirect` status code **MUST NOT** be used.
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

Redirection of APIs in our contexts is not used.

The resolution of [consumer-side URLs](../../../versioning/index.md#consumer-side-url) to [provider-side URLs](../../../versioning/index.md#provider-side-url)
is handled by the API Gateway, so that services implementing an API can be moved without impacting consumers;
even in case of moving between cloud environments, TARDIS federation ensures that consumers do not have to use another URL to access the exposed API.

Any other change that modifies the URL under which a given resource can be accessed, e.g.

- changing the resource name or location within the API
- changing the basePath (Swagger 2.0) resp. the basePath part of the server.url (OAS 3)

is a [major change](../../../versioning/index.md#major-changes), which requires adaptation of the consumers anyway.

Using redirection for such a rare case would force all consumers to implement functionality to follow the redirection,
which bears much larger complexity that performing the actual adaptation of consumers to use a different URL.

Therefore, redirection is not to be used.

This has been aligned with TARDIS.

## Implementation

This status code **MUST NOT** be listed in the API Specification.

## Assessment

If the `307 Temporary Redirect` status code is listed in the API Specification, this must be reported.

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

    [RFC9110 Section 15.4.8](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.8) defines:

    The `307 Temporary Redirect` status code indicates that the target resource resides temporarily under a different URI and the user agent **MUST NOT** change the request method if it performs an automatic redirection to that URI.

    Since the redirection can change over time, the client ought to continue using the original target URI for future requests.

    The server **SHOULD** generate a `Location` header field in the response containing a URI reference for the different URI. The user agent **MAY** use the `Location` field value for automatic redirection. The server's response content usually contains a short hypertext note with a hyperlink to the different URI(s).

    Source: [RFC9110: HTTP Semantics, section 15.4.8](https://www.rfc-editor.org/rfc/rfc9110#section-15.4.8)

    :::note

      This status code is similar to `302 Found`, except that it does not allow changing the request method from `POST` to `GET`.

    :::

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) neither recommend nor require the application of this status code.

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

---
title: 406 Not Acceptable
---

# 406 Not Acceptable

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `406 Not Acceptable` status code indicates that the API's provider is not able or not willing
    to use for the response payload the format that the consumer has asked for in the request.
  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used by the API's provider, if the consumer requested a representation of the response payload
    that is not listed in the [API Specification](../../../basics/api-specification.md) as being supported.

    The consumer can request a specific representation by providing any of the following request headers:

    - [`Accept`](../../http-headers/standard-headers/accept.md)
    - [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md)
    - [`Accept-Charset`](../../../http-details/http-headers/standard-headers/accept-charset.md)
    - [`Accept-Language`](../../http-headers/standard-headers/accept-language.md)

    :::note

      Use the default UTF-8 charset only**

      As described in the [Media Types](../../http-mediatype) guideline, JSON is defined to use no other charset than UTF-8.
      Therefore, the [latest HTTP specification](https://www.rfc-editor.org/rfc/rfc9110.html#name-accept-charset)
      declares the `Accept-Charset` header as deprecated.

      Therefore, we do not allow requesting and using other character sets than UTF-8.

    :::

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    possible
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST NOT** be listed.
  </TabItem>
  <TabItem value="header" label="Related Headers">
    If the `406 Not Acceptable` status code is returned e.g. by the used implementation framework,
    the response might indicate the supported formats by the following response headers:

    - [`Accept`](../../http-headers/standard-headers/accept.md) to indicate the media type
      (but note that including a character set in this header is deprecated, as is the use of other character sets as `UTF-8`,
      see the [Media Type](../../http-mediatype) guideline)
    - [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) to indicate special encodings like compression
    - [`Accept-Charset`](../../../http-details/http-headers/standard-headers/accept-charset.md) to request a specific character set
      (but note that this header is deprecated, as is the use of other character sets as `UTF-8`,
      see the [Media Type](../../http-mediatype) guideline)
    - [`Accept-Language`](../../http-headers/standard-headers/accept-language.md) to request a specific language

  </TabItem>
  <TabItem value="response" label="Response Payload">
    no
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **MUST NOT** repeat this request without modification.

    **SHOULD** consider all of the returned response headers.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

A consumer can specify the formats in which it wishes to receive the response payload by providing any of the following request headers:

- [`Accept`](../../http-headers/standard-headers/accept.md) to indicate the media type\
  (but note that including a character set in this header is deprecated, as is the use of other character sets as `UTF-8`,
  see the [Media Type](../../http-mediatype) guideline)
- [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md) to indicate special encodings like compression
- [`Accept-Charset`](../../http-headers/standard-headers/accept-charset.md) to request a specific character set\
  (but note that this header is deprecated, as is the use of other character sets as `UTF-8`,
  see the [Media Type](../../http-mediatype) guideline)
- [`Accept-Language`](../../http-headers/standard-headers/accept-language.md) to request a specific language

:::note Supported Media Types listed in API Specification

As demanded in the [Media Types](../../http-mediatype) guideline, the supported media types must be specified in the [API Specification](../../../basics/api-specification.md), and as consumers can be expected to comply to the specification, the `406 Not Acceptable` status code can be expected not to occur due to a request for an unsupported media type.

:::

:::note Only UTF-8 charset supported

Requesting any other than the default charset UTF-8 is not allowed, and consumers are supposed to stick to this rule; therefore the `406 Not Acceptable` status code can be expected not to occur due to a request for an charset.

:::

:::note Encodings and languages

APIs might support specific encodings (e.g. compression) and/or languages.

If the supported choices are defined in the API Specification, e.g. as allowed values of the `Accept-Encoding` resp. `Accept-Language` request headers, it can be expected that consumers comply to this, and the `406 Not Acceptable` status code can be expected not to occur due to an invalid choice.

Otherwise, the `406 Not Acceptable` status code may occur, and consumers must be prepared to handle such situations.

:::

## Implementation

This status code does not have to be listed in the API Specification.

:::note

The widely adopted framework "Spring" throws this error automatically if it is not able to provide the requested representation of a resource.

:::

### How to Fix

The primary way to address and fix a `406` error is by checking the requests for issues in the content negotiation headers [`Accept`](../../http-headers/standard-headers/accept.md), [`Accept-Encoding`](../../http-headers/standard-headers/accept-encoding.md), [`Accept-Charset`](../../http-headers/standard-headers/accept-charset.md) and [`Accept-Language`](../../http-headers/standard-headers/accept-language.md).

Under the condition that a consumer is prepared to handle unexpected and forbidden media types not mentioned in [allowed media types](../../http-mediatype), it is an option to use wildcards for content negotiation headers.

Worthwhile to mention is that a client should always check the [API Specification](../../../basics/api-specification.md) in order to acknowledge the allowed media types.

## Assessment

If status `406` is listed as possible response in the API's specification, this must be reported as `info` severity.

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

    [RFC9110 Section 15.5.7](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.7) defines:

    The `406 Not Acceptable` status code indicates that the target resource does not have a current representation that would be acceptable to the user agent, according to the proactive negotiation header fields received in the request, and the server is unwilling to supply a default representation.

    The server **SHOULD** generate content containing a list of available representation characteristics and corresponding resource identifiers from which the user or user agent can choose the one most appropriate. A user agent **MAY** automatically select the most appropriate choice from that list. However, this specification does not define any standard for such automatic selection.

    Source: [RFC9110: HTTP Semantics, section 15.5.7](https://www.rfc-editor.org/rfc/rfc9110#section-15.5.7)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    The requested resource is capable of generating only content not acceptable according to the Accept headers sent in the request.

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The client presented a content type in the Accept header which is not supported by the server API.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

---
title: 429 Too Many Requests
---

# 429 Too Many Requests

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">

    The `429 Too Many Requests` status code indicates that the consumer has sent too many requests in a given amount of time.

  </TabItem>
  <TabItem value="service" label="Usage by Service">

    **MAY** be used by the API's provider for a specific operation if it implements a mechanism that controls the number of requests a single consumer or the set of all consumers in total may send.

  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">

    possible:\
    This status code is used by TARDIS when an overall or consumer-specific rate limit has been specified for the exposure of the API (within the Rover.yaml) and this limit is exceeded by the totality of all the API's consumers, resp. by the specific consumer.

    Please see [TARDIS-Feature for RateLimit](https://docs.devops.telekom.de/docs/developer-tools/tardis/rover/#rate-limiting).

  </TabItem>
  <TabItem value="specification" label="List in API Specification">

    **MUST** be listed (Status Code & Headers) for any operation for which the API's provider uses RateLimits.

    **MUST NOT** be listed otherwise.

  </TabItem>
  <TabItem value="header" label="Related Headers">

    The API gateway resp. the API's provider

    **SHOULD** provide the response headers

    - [`RateLimit-Limit`](../../http-headers/standard-headers/ratelimit-limit.md),
    - [`RateLimit-Remaining`](../../http-headers/standard-headers/ratelimit-remaining.md) and
    - [`RateLimit-Reset`](../../http-headers/standard-headers/ratelimit-reset.md)
    - [`Retry-After`](../../http-headers/standard-headers/retry-after.md)

    to inform the consumer when he can expect to be able to successfully re-issue the request;

    **MAY** also include these headers in responses to any requests to inform the consumer on the rate limit policy, disregard of the request's success or reason for failure.

  </TabItem>
  <TabItem value="response" label="Response Payload">

    **MUST NOT** return any payload[^1].

  </TabItem>
  <TabItem value="consumer" label="Consumer">

    **MUST** consider the detail information provided in the response headers before repeating the request.

    **MAY** repeat the request without modification after a period of time (hint: ``retry-after``) it assumes to be sufficient, if the response headers have not been provided.

  </TabItem>
  <TabItem value="cachable" label="Cacheable">

    no

  </TabItem>
</Tabs>

## Rationale

Many components involved in receiving consumer requests can comprise mechanisms to limit
the number of requests a single consumer or the totality of consumers are allowed to send in a given period of time.
This is usually applied to protect the service against overload.

:::info Consumer-specific rate limits

Consumer-specific rate limits are now supported by TARDIS. Please see [TARDIS-Feature for RateLimit](https://docs.devops.telekom.de/docs/developer-tools/tardis/stargate/#rate-limiting).

:::

For example, the provider may have set an overall rate limit in the API Gateway when exposing the API, as described in the
[TARDIS Customer Handbook](https://docs.devops.telekom.de/docs/developer-tools/tardis/rover/#rate-limiting).

In such cases, the provider service has no influence on the occurrence of the rejection,
or the response provided to the consumers.\
But this status code (and corresponding headers) must nonetheless be listed in the API Specification for such situations because the consumer must be informed about the rate limits when calling the API or a specific operation of the API.

On the other hand, the provider may also implement a mechanism to detect exceedance of some request limit,
rejecting further requests by consumer's or by a specific consumer with this status code.\
In such case, the `429 Too Many Requests` status code must also be listed for the concerned
operation, and more details must be provided through the response headers.\
By the use of the response headers, an Error Object is not necessary[^1].

Because in general it can be expected that after some time either the number of requests received by the service
normalizes, requests that have been rejected due to too many requests can be repeated without modification
after a considerable period of time. The `RateLimit-...`headers provide information that the consumer can
consider to estimate when the re-issued request is likely to be accepted.

Disregard whether the `429 Too Many Requests` status is listed for an operation in the API Specification,
consumers must be prepared to cope with rejections with this status code, either with or without Error payload.

## Implementation

A provider of an API must list this status code in the API Specification,\
either if itself implements a mechanism to detect a too high rate of requests,\
and to reject the corresponding consumer's request with this status code or if the TARDIS RateLimit feature is used.

Consumers must be prepared to handle rejections with this status code.\
They should take into account the information provided through the `RateLimit-...` headers.

For more details, see the [Rationale](#rationale) section.

## Assessment

If the `429 Too Many Requests` response code is listed in the API Specification,
the `RateLimit-...` response headers may be specified for such responses.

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

    [RFC6585 Section 4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) defines:

    The `429` status code indicates that the user has sent too many requests in a given amount of time ("rate limiting").

    The response representations **SHOULD** include details explaining the condition, and **MAY** include a `Retry-After` header indicating how long to wait before making a new request.

    :::info (collapsed) Example

      ```http
        HTTP/1.1 429 Too Many Requests
        Content-Type: text/html
        Retry-After: 3600
      ```

      ```html showLineNumbers
      <html>
         <head>
            <title>Too Many Requests</title>
         </head>
         <body>
            <h1>Too Many Requests</h1>
            <p>
               I only allow 50 requests per hour to this Web site per
               logged in user.  Try again soon.
            </p>
         </body>
      </html>
      ```

    :::

    Note that this specification does not define how the origin server identifies the user, nor how it counts requests.

    For example, an origin server that is limiting request rates can do so based upon counts of requests on a per-resource basis, across the entire server, or even among a set of servers. Likewise, it might identify the user by its authentication credentials, or a stateful cookie.

    Responses with the `429` status code **MUST NOT** be stored by a cache.

    Source: [RFC6585 Section 4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

    **SHOULD**  be used to indicate that the client has sent to many requests in a given amount of time (“rate limiting”).

    Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    See [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#31-standardized-use-of-camara-error-responses) (as of 29.01.2026)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The error is used when there may be DOS attack detected or the request is rejected due to rate limiting.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

[^1]: No Payload or Error Object is needed because all necessary information (what had happened: "Too Many Requests" and all numbers aka RateLimits) for the consumer is provided with using 429 and the numbers within the RateLimit-Headers. No more infos are needed here.

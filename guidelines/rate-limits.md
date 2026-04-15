---
title: Rate Limits
---

# RateLimits for APIs

## Statement

To protect a microservice or IT-System from overload, unintentionally by API consumers or intentionally by hackers, use Ratelimits and communicate in an explicit way service status and usage quotas.

:::danger Activating RateLimits

    Rate limits **MUST NOT** be activated in TARDIS if they have not been included in the API Specification before!!!

    Without specifying the Ratelimits functionality in the API Spec before, no API consumer can adapt the implementation of his client code especially if the API consumer generates his client code from the API Spec.

    Note that the initial introduction of RateLimits (regardless wether global or consumer-specific) is a major change and requires a new major version of the API!

:::

## Rationale

Servers use quota mechanisms to avoid systems overload, to ensure an equitable distribution of computational resources or to enforce other policies - e.g. monetization. More reasons for using RateLimits are:

- Preventing Abuse and Overuse: Rate limits help to prevent abuse by restricting the number of requests a consumer or application can make in a given time period. This ensures that no single consumer can overwhelm the system with too many requests, which could potentially degrade performance or cause downtime.
- Ensuring Fair Usage: They ensure fair usage among all consumers, preventing any one consumer or application from monopolizing the API's resources. This is particularly important in shared environments where multiple clients are accessing the same API.
- Protecting Server Resources: By limiting the rate of incoming requests, rate limits protect the server’s resources such as CPU, memory, and bandwidth. This helps in maintaining the overall health and performance of the server.
- Enhancing Security: Rate limits can mitigate certain types of attacks, like Denial of Service (DoS) attacks, where an attacker tries to overwhelm the server with a flood of requests. By capping the rate at which requests can be made, the impact of such attacks can be minimized.
- Improving consumer Experience: By controlling the flow of requests, rate limits can help in providing a more consistent and predictable consumer experience. It helps in avoiding scenarios where the server is overloaded and slow to respond.
- Cost Management: For APIs that incur costs based on usage (e.g., cloud services), rate limits help in controlling costs by preventing excessive usage. This is beneficial both for the provider, who can manage resource allocation, and for the consumer, who can avoid unexpected charges.
- Scalability: Rate limits enable better scalability by ensuring that the system can handle the load from multiple consumers and applications efficiently. This helps in planning capacity and scaling the infrastructure appropriately.

To help clients throttling their requests, servers may expose the counters used to evaluate quota policies via HTTP header fields.

Those response headers may be added by HTTP intermediaries such as API gateways and reverse proxies.

:::danger RateLimits as a Security Risk

    Keep in mind that communicating RateLimits via headers and Status Code 429 might be some kind of Security risk because it tells a hacker how many request per time unit he can send without raising alertness of the API Providers monitoring.

    So, carefully calculate the risk of revealing the RateLimits to the API consumers to support them in their API usage against the risk that a hacker might hide behind complying with the Ratelimits.

:::

## Implementation

There are 3 basic scenarios to introduce RateLimits or usage quotas for APIs and 2 ways to implement them:

1. **Rate limits for the API or the microservice behind it, as a whole:**  
   All requests of all the API consumers are counted against APIs overall quotas.
2. **Rate limits for the API or the microservice behind it, as a whole and specific to the API consumers:**  
   All requests of each single API consumer are counted against the respective API Consumer's specific quotas and, if applicable/implemented, aggregate all the API consumer specific usages against an overall quotas.
3. **Rate limits for the API or the microservice behind it, at the operations level (and possibly specific to the API consumers):**  
   All requests of each single API consumer to a single _operation_ and _endpoint_ of the API are counted against the respective API Consumers personal quotas.

**Scenario "Overall API Quotas" & Scenario "API Consumers specific Quotas"**  
Both scenarios can be implemented/introduced by using the TARDIS RateLimit feature: [Rover tutorial (RateLimits)](https://docs.devops.telekom.de/docs/developer-tools/tardis/rover/#rate-limiting).

**Scenario "API Operation specific Quotas"**[^1]  
This scenario is NOT supported by the TARDIS RateLimit feature. Therefore, if operation specific quotas are needed, either for all the consumers or for specific consumers, then the Microservice/IT-System must implement such rate limits by itself.

:::danger Do NOT mix implementations!

    **Do NOT** mix the TARDIS RateLimit feature with an homebrew implementation within your Microservice/IT-System because each implementation might overwrite the use of the headers and status code of the other implementation!

:::

### Headers & Status Codes

Whatever scenario you deem necessary, the relevant headers for RateLimits are [`RateLimit-Limit`](../http-details/http-headers/standard-headers/ratelimit-limit.md), [`RateLimit-Remaining`](../http-details/http-headers/standard-headers/ratelimit-remaining.md), [`RateLimit-Reset`](../http-details/http-headers/standard-headers/ratelimit-reset.md) and [`Retry-After`](../http-details/http-headers/standard-headers/retry-after.md) and the proprietary X-headers `X-RateLimit-Limit-Second`, `X-RateLimit-Remaining-Second`, `X-RateLimit-Limit-Minute`, `X-RateLimit-Remaining-Minute`, `X-RateLimit-Limit-Hour`, `X-RateLimit-Remaining-Hour` defined in the [Rover tutorial (RateLimits)](https://docs.devops.telekom.de/docs/developer-tools/tardis/rover/#rate-limiting), if you use the TARDIS feature.

The headers [`RateLimit-Limit`](../http-details/http-headers/standard-headers/ratelimit-limit.md), [`RateLimit-Remaining`](../http-details/http-headers/standard-headers/ratelimit-remaining.md), [`RateLimit-Reset`](../http-details/http-headers/standard-headers/ratelimit-reset.md) **SHOULD** be sent with each response (for a limited operation/endpoint or for all operations/endpoints) regardless if it's a `2xx`, `3xx`, `4xx` or `5xx`. Thereby, the consumer always knows (or he can evaluate) what his current rate limit is, how many requests per time unit remain for him and when the reset will occur for him. But note that this also imposes a security risk, because attackers gain knowledge on the limits they must respect in order to reduce the risk of detection.

The mandatory Status code is [429 Too Many Requests](../http-details/http-statuscode/client-error/statuscode-429.md). The `429` must be sent as a response when a consumer's requests exceeds his specific RateLimits or the RateLimits of the API.  
Beside the `RateLimit-*`-headers, also the [`Retry-After`](../http-details/http-headers/standard-headers/retry-after.md) **SHOULD** be sent in the `429` response.

Both, headers and Status code, **MUST** be used to correctly implement the Use Case "RateLimits" in its entirety.

For details about the headers and Status Code, please have a look at the following Guideline sections and their subsections: [HTTP Headers](../http-details/http-headers/index.md) and [HTTP Status Codes](../http-details/http-statuscode/index.md)

In scenario **"Overall API Quotas"** and scenario **"API Consumers specific Quotas"** the `RateLimit-*`- and the X-Headers and `429` will be set by the TARDIS feature.  
Using option `hideClientHeaders` of the TARDIS feature will suppress the sending of the headers.

In scenario **"API Operation specific Quotas"** the implementation within your Microservice/IT-System **MUST** set and use the `RateLimit-*`-Headers and `429` on its own.

:::warning (collapsed) Different Specifications and policies of the `RateLimit-*`-Headers

    Keep in mind that even if the `RateLimit-*`-Headers according to the [RFC "RateLimit Headers" (Draft v5)](https://datatracker.ietf.org/doc/html/draft-polli-ratelimit-headers-05)[^7] allow different specification, i.e. different use of quotas or policies like

    * "Non-parametrized responses"
         * Throttling information in responses
         * Use in conjunction with custom headers
         * Use for limiting concurrency
         * Use in throttled responses
    * "Parameterized responses"
         * Throttling window specified via parameter
         * Dynamic limits with parameterized windows
         * Dynamic limits for pushing back and slowing down
    * "Dynamic limits for pushing back with Retry-After and slow down"
         * Missing Remaining information
         * Use with multiple windows

    the TARDIS RateLimit feature supports currently only one policy ("Unparameterized responses").

    The different policies need different definitions of the `RateLimit*`-headers in the API Specification.

:::

### What to Specify in the API Specification?

In all three scenarios, all used headers and status code `429` **MUST** be specified within the API Specification.[^2]

It's recommended that, if implementing RateLimits own your own, then stick for the sake of simplicity to the definition/specification for the RateLimit-Headers of the TARDIS RateLimit feature, if it is feasible to you.

### How About Breaking Changes and the Versioning of My API?

**RateLimits and Breaking Changes**:

The following actions result in a breaking change of the API:

- Introducing and newly implementing RateLimits as a new part of the API functionality  
  because the API consumers must adapt their implementation to evaluate the `RateLimit*`- and `X-`-headers and the `429`.
- Changing the RateLimit policy to a new policy[^3]  
  because introducing or changing to a new policy changes the API specification (the definitions of the headers change) and the consumer implementation.[^4]

These actions result in a new major version of the API![^5]

**RateLimits and Non-Breaking Changes**:

The following actions result in a non-breaking change of the API:

- raising the RateLimits values (more requests per time unit) for the API as a whole or for certain consumers.
- lowering the RateLimits values (fewer requests per time unit) for the API as a whole or for certain consumers.

These actions do not result in a new version of the API, even if they "break" the API functionality for a certain consumer.

### API Provider, API Consumer and Their Interface Agreement[^6]

The initial introduction of RateLimits - disregard wether for all consumers in common, or on a per consumer level - forces the concerned consumers to adapt their implementation to evaluate the `RateLimit*`- and `X-`-headers and the `429`. Therefore, such an introduction is a major change and requires a new major version of the API.

Before introducing RateLimits as a new API functionality or lowering the RateLimits values (fewer requests per time unit) for the API as a whole or for certain consumers, API Provider and API Consumers must bilateral agree on introducing RateLimits and/or the RateLimits values for the consumer. Such an agreement about the RateLimits is part of the interface agreement between API Provider and Consumer but the final decision about introducing RateLimits and their values lies within the API Provider.

This Interface Agreement is part of the subscription process for an API consumer. Therefore, changing the RateLimits values does not require any changes in versioning of the API, but changing the values need a renegotiation of the Interface Agreement between API Consumer and API Provider, irrespectively who triggers the change of the RateLimit values. The final decision lies again within the API Provider.

## Assessment

NONE.

## Exceptions

NONE.

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.  
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="links" label="Links">

    - [RFC "RateLimit Headers" (Draft v5)](https://datatracker.ietf.org/doc/html/draft-polli-ratelimit-headers-05) [^7]
    - [Rover tutorial (RateLimits)](https://docs.devops.telekom.de/docs/developer-tools/tardis/rover/#rate-limiting)
    - [HTTP Headers](../http-details/http-headers/index.md)
    - [HTTP Status Codes](../http-details/http-statuscode/index.md)
    - [`RateLimit-Limit`](../http-details/http-headers/standard-headers/ratelimit-limit.md)
    - [`RateLimit-Remaining`](../http-details/http-headers/standard-headers/ratelimit-remaining.md)
    - [`RateLimit-Reset`](../http-details/http-headers/standard-headers/ratelimit-reset.md)
    - [`Retry-After`](../http-details/http-headers/standard-headers/retry-after.md)
    - [429 Too Many Requests](../http-details/http-statuscode/client-error/statuscode-429.md)
    - [Chapter GoldenAPI](../checklists-examples/golden-apis.md)

  </TabItem>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP header.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    Please see: [RFC "RateLimit Headers" (Draft v5)](https://datatracker.ietf.org/doc/html/draft-polli-ratelimit-headers-05) [^7] :

    Servers use quota mechanisms to avoid systems overload, to ensure an equitable distribution of computational resources or to enforce other policies - eg. monetization.

    A basic quota mechanism limits the number of acceptable requests in a given time window, eg. 10 requests per second.

    When quota is exceeded, servers usually do not serve the request replying instead with a 4xx HTTP status code (eg. 429 or 403) or adopt more aggressive policies like dropping connections.

    Quotas may be enforced on different basis (eg. per consumer, per IP, per geographic area, ..) and at different levels. For example, an consumer may be allowed to issue:

    10 requests per second;\
    limited to 60 request per minute;\
    limited to 1000 request per hour.

    Moreover, system metrics, statistics and heuristics can be used to implement more complex policies, where the number of acceptable request and the time window are computed dynamically

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    TMF defines and uses RateLimits and the RateLimits-* headers but the names of the headers differ.

    For details, please see section "TM Forum Definitions of Use" of the RateLimits-* headers details pages in chapter [HTTP Headers](../http-details/http-headers/index.md).

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    [CAMARA API Design Guidelines, section 3.5](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md#35-http-headers-definition) (as of 22.05.2024) neither recommends nor requires the application of RateLimits.

    Source: [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 22.05.2024)

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Governance, Management and Design Concepts v1.0](https://wiki.telekom.de/display/HAL/API+Governance%2C+Management+and+Design+Concepts+v1.0#APIGovernance,ManagementandDesignConceptsv1.0-_Toc494223317) (as of 22.05.2024) neither recommends nor requires the application of RateLimits.

    Source: [M-API Governance, Management and Design Concepts v1.0](https://wiki.telekom.de/display/HAL/API+Governance%2C+Management+and+Design+Concepts+v1.0)

  </TabItem>
</Tabs>

[^1]: This scenario is also the preferred one if an API Provider needs a more elaborated RateLimit policy than the one from the TARDIS feature.

[^2]: For details about how to specify the `RateLimit-*`-headers and `429` have a closer look at the details pages of the headers and 429 in [HTTP Headers](../http-details/http-headers/index.md) and [HTTP Status Codes](../http-details/http-statuscode/index.md). There you will find code examples. Also, the [Chapter GoldenAPI](../checklists-examples/golden-apis.md) provides examples.

[^3]: Currently, 12/2024, this is only possible if the RateLimits are implemented in the microservice. The TARDIS RateLimit feature does NOT support different policies.

[^4]: Switching to a different policy might mean that new headers have to be introduced, e.g. `Retry-After` header or the consumers must evaluate the new policy in a different way so that this new policy breaks their implementation.

[^5]: Please see [Versioning guideline](../versioning/index.md)

[^6]: With the term Interface agreement is not necessarily the well known document "Interface agreement/Schnittstellen-Beschreibung" as part of the PSA & SDSK process meant but at least an agreement by itself between API Consumer and API Provider about the use of the API.

[^7]: Comment on the RFC: the RFC is here cited in draft version 5, but till 12/2024 the latest draft version is 8, so far. What the RFC offers, differs heavily from version 5 to version 8. Therefore and because no final version is scheduled so far, we stick to version 5.

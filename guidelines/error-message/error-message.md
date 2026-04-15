---
title: Error Message
description: Guidelines for error handling and problem details in APIs
---

<!-- markdownlint-disable title-case-style -->

# Error Message

## Statement

If a service implementing an API reports a [Client Error](../basics/definitions.md#client-errors), [Service Fault](../basics/definitions.md#service-faults), [Business Error](../basics/definitions.md#business-error) or any other error, it **MUST** return an Error object in the payload [^1], if not stated otherwise in the status code's page in these standards and conventions.

:::danger PSA-Requirement 3.02-11/6.0

According to PSA-Requirement 3.02-11/6.0,
you **MUST NOT** convey any information or data within the Error object that enables an
attacker to learn anything about the internals of your system/microservice.

For that reason, the guidelines for some specific HTTP Status Codes do not allow any error response payload.
Besides that, the semantics of these HTTP Status Codes are clear, and therefore they do not need information.

**Strictly forbidden** are technical information or data like stack traces, exceptions, module or variable nNames, names and versions of elements of the technical infrastructure (e.g. operating system, database, virtualization system, cloud provider)!

Also, error responses must be anticipated to be captured and stored in log files for fault analysis.
Therefore, person-related or -relatable information **MUST NOT** be included in the error response.

:::

Subject to additional requirements (see below), the Error object **MUST** comply to

- either [RFC9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html);\
  see the "RFC Error Object" tab in the [Implementation section](#implementation)
- or [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) part 1, section 3.4;\
  see the "TMF Error Object" tab in the [Implementation section](#implementation).\
  note that this structure is not changed in TMF630 Version 5.0.0, but expect that it might be changed to follow the RFC structure in later TMF API versions. We therefore **RECOMMEND** using the RFC Variant.

In a given response, the used variant **MUST** be indicated by the corresponding media type communicated via the `Content-Type` response header:

- `application/problem+json`: for the RFC variant
- `application/json`: for the TMF variant

### Choose Your Variant

Depending on the chosen variant, the following additional conditions apply:

<Tabs>
  <TabItem value="rfc" label="RFC Variant">

    - Use of this object **MUST** be indicated by the media type `application/problem+json`.
    - The `type` property **MUST** be given, unique for this type of error within the API.

    :::info G-API extension of the RFC variant

      As mandatory convention, when using the RFC variant, the `type` values **MUST** conform to the following convention:

      `https://api.telekom.de/<apiName>/[v<majorVersion>/]error/<code>`

      where

      - `apiName` is the short name of the API
      - `majorVersion` is the major version of the API; it must be prefixed by `v`;\
        this part is optional, up to discretion of the API designer
      - `code` is an alphanumeric code, called "error code", unique for this type of error within the API.

      The RFC defines the `type` property to be a URI reference, which allows both absolute and relative URIs.\
      In contrast, the above pattern is not a relative URI, so specifying the format of the `type` property as `uri` is sufficient, but `uri-reference` can also be used, as this includes the `uri` format. Instead, a pattern should be defined that reflects the above.

      The value `about:blank` defined by the RFC **MUST NOT** be used, and consequently there is no default value defined.

    :::

  </TabItem>
  <TabItem value="tmf" label="TMF Variant">

    - Use of this object **MUST** be indicated by the media type `application/json`.
    - The `code` property **MUST** be given, unique for this type of error within the API; no default is used.

    :::info G-API extension of the TMF variant

      As mandatory convention, when using the TMF variant, the `code` values **MUST** conform to the following convention:

      - The value of the `code` property **MUST** be an alphanumeric string,
        called "error code", unique for this type of error within the API.
      - If the optional attribute `status` is used, it **MUST** match the pattern `<status>[-<code>]`

      where
      - `<status>` is the HTTP status code of the response,
      - the `-<code>` extension is optional,
      - and if used `<code>` must be the same value as that of the `code` property.

    :::

  </TabItem>
</Tabs>

## Rationale

HTTP status codes are generally not sufficient to convey enough information about an error to be helpful. Both [RFC9457](https://www.rfc-editor.org/rfc/rfc9457.html) and [TMF630](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) define a simple JSON structure to inform API consumers not only of the high-level error class (using the status code), but also of the finer-grained details of the problem (using the Error object).

Unfortunately TMF defined its structure before the RFC was published, leading to the structural difference. We prefer the RFC version due to the wider applicability of RFCs. The TMF variant is tolerated to avoid major changes for the many APIs that started with the TMF variant.

Using the extension mechanisms of both variants, they can be combined to become compliant to both standards, see the [Implementation](#implementation) section.

To enable consumers to identify the chosen variant, different media types must be used.

### Detailed Requirements

The following detailed requirements **MUST** be fulfilled:

- For the sake of readability of API Specifications, the Error object **MUST** be named "Error".
- The Error object **MUST** be used with status code messages 4xx and 5xx to convey additional details to the consumer, if not explicitly defined otherwise in [these Guidelines](../http-details/http-statuscode).\
  However, error responses can be returned not from the provider's implementation itself, but from infrastructure elements like API Gateways, Proxies, Firewalls, and similar, or from the implementation framework (like Java Spring or similar); to handle such cases, consumers **MUST** be robust and expect 4xx and 5xx that are not defined in the API specification and/or do not contain an Error object.
- The Error object **SHOULD** be used to convey User, Application and Extended Error information to the consumer.
- The Error object **MUST** contain sufficient information to allow a consumer to debug their application and resolve any issues that provoked the error (if possible).
- Error-Codes (`type` property in the RFC variant resp. `code` property in the TMF variant; see below) **SHOULD** map to more user-friendly and locale-specific descriptions, provided in [the API's complementary documentation](../basics/documentation.md#complementary-documentation).
- The Error object **MUST NOT** contain technical "stack-trace" elements.
- The title and detail information (for the RFC-like Error object) resp. the reason and message information (for the TMF variant) contained within the Error object **MUST NOT** be used elsewhere than between consumer and provider to identify (and log) the reason and detail of the problem. In particular:
  - The Error object **MUST NOT** be propagated beyond the boundaries of the immediate consumer.
  - The detailed error code and any other problem condition **MUST** be managed by the consumer receiving the Error object, it **MUST NOT** be passed up the call chain; this is also the case for the HTTP Status Code relating to problems with the backend services used by the provider (e.g. some serviced called, of the connection to the database), see HTTP status codes [502](../http-details/http-statuscode/server-error/statuscode-502.md) and [504](../http-details/http-statuscode/server-error/statuscode-504.md).
  - If a consumer wants to raise an error based on a received detailed error code or any other problem condition, it **MUST** be represented by a detailed error code defined by the consumer for its consumers.

### Error Code

There may be several reasons for the processing of an API request to fail and produce the same HTTP status code. To better differentiate these reasons, the API provider **MUST** distinguish these reasons by assigning more detailed error codes, which then are provided to the consumer via the Error object. The details differ between the two variants of the Error object.

#### RFC Error "type" Property

The RFC variant uses the `type` property to differentiate the error type. It is defined to be a URI reference ([RFC3986](https://www.rfc-editor.org/rfc/rfc3986.html)) that unambiguously identifies the problem type. It is not meant to be referenced to gain more detailed information.

The format defined in the [Statement](#statement) **MUST** be used for this URI. Specifying the format of the `type` property as `uri` is sufficient, but `uri-reference` can also be used, as this includes the `uri` format. To ensure matching the pattern, a regex pattern **SHOULD** be defined in the API Specification.

For RFC-like Error-Objects, consumers **MUST** use the `type` URI as the globally unique identifier for the error type.

As consistent approach across all the error type URIs, we recommend to either include a major version in all error type URIs or exclude it from all of them; each choice has pros and cons:

- having a major version in the URI allows having disjoint sets of problem types for every API major version. It lets API designers manage API problem types more freely, without being afraid to confuse API consumers. At the same time, it introduces more complexity: even a semantically unchanged error code will have different problem type URI in different API major versions
- not having a major version in the URI is suitable, when the set of error types is only extended from one major version to another, without changing the semantics of any earlier introduced error code. So you are more limited in changes, but error type URI is simpler

Error types **MUST** be described in the documentation of the API, accompanying the API specification, preferably for each endpoint and operation for which they can occur.

#### TMF Error "code" Property

The TMF variant uses the `code` property to differentiate the error type. It is defined to be an alphanumeric string that unambiguously identifies the problem type within the API. We assume this to be the analogue to the `<code>` part of the `type` URI of the RFC variant.

For TMF-like Error-Objects, consumers **MUST** use the `code` property plus the API's name and version as the primary identifier for the problem type (with other words, the `code` is unique only within the API and its version).

Error codes are API-specific and **MUST** be described in the documentation, accompanying the API specification, preferably for each endpoint and operation for which they can occur.

## Implementation

:::tip (collapsed) Recommendation: Keep. It. Simple.

In most cases, using the plain, simple standard definition of either the RFC or the TMF variant **without any extensions**, is the best you can do.\
Both definitions provide all of what an API Provider and Consumer need as an Error object.

If you think it is really necessary to extend your Error object, please reconsider this:\
probably you want to convey information which violate PSA-Requirement 3.02-11/6.0 or aren't necessary at all.

Mixing two different variants of Error objects by extending one with the properties of the other or combining them via the `oneOf` feature of OAS 3 is strongly **NOT RECOMMENDED** and **SHOULD** only be considered for a transition phase, when an API that started with the TMF variant is migrated to the RFC variant, so that consumers can still access the error information in the old format or already in the new one, thus delaying the need for a major change.

:::

<Tabs>
  <TabItem value="rfc-implementation" label="RFC Error Object">

    The RFC allows for domain-specific structures to be defined as extension of the Error object.

    The Error object is defined to have the following structure, also demonstrating an extension:

    <!--
    ```mermaid
    <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc.mmd"/>
    ```
    -->

    ![error-rfc.mmd](/standards-and-security/api-guidelines/snippets/models/error/error-rfc.svg)

    :::tip (collapsed) Plain, simple standard example RFC Model Definition as part of an OAS3 API Specification

      ```yaml showLineNumbers {4,21,26,34,37,45,51,57,58,59}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-basic.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example for simple extension of the RFC Model Definition

      If there is a need to extend the Error object to include additional properties, this can be extended by adding new properties.\
      Do not change the base definition.

      ```yaml showLineNumbers {4,56}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-extension-simple.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example for complex extension of the RFC Model Definition

      If there is a need to extend the Error object to include additional properties, this can be extended as follows, by inheriting from the base model;
      in this example, the RFC Error object is extended by attributes from the TMF variant, so that the resulting structure complies to both standards:

      ```yaml showLineNumbers {4,24,28-36,38}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-extension-complex.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example instance of the RFC variant

      The following shows examples of an actual instance of the RFC Error object as it might occur in an error response:

      Minimum viable Error object in a response with **REQUIRED** attributes:

      ```http showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-runtime-minimal-response-head.http">/>
      ```

      ```json showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-runtime-minimal-response-payload.json"/>
      ```

      Full Error object in a response with all attributes:

      ```http showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-runtime-full-response-head.http"/>
      ```

      ```json showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-rfc-runtime-full-response-payload.json"/>
      ```

      Note that the `status` field is an integer that holds the HTTP status code of the error response.

    :::

  </TabItem>
  <TabItem value="tmf-implementation" label="TMF Error Object">

    The TMF allows for domain-specific structures to be defined as extension of the Error object.

    The Error object is defined to have the following structure, also demonstrating an extension:

    <!--
    ```mermaid
    <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf.mmd"/>
    ```
    -->

    ![error-tmf.mmd](/standards-and-security/api-guidelines/snippets/models/error/error-tmf.svg)

    :::tip (collapsed) Basic example of TMF Model Definition as part of an OAS3 API Specification

      The following shows the data structure of the TMF Error object for the Version 4 of the TMF OpenAPIs;

      ```yaml showLineNumbers {4,21,27,30,33,36,39,43,46,50,53-55}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-basic.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example for simple extension of the TMF Model Definition

      If there is a need to extend the Error object to include additional properties, this can be extended by adding new properties.
      Try not to change the base definition.

      ```yaml showLineNumbers {4,21,53-55}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-extension-simple.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example for complex extension of the TMF Model Definition

      If there is a need to extend the Error object to include additional properties, this can be extended as follows, by inheriting from the base model;
      in this example, the TMF Error object is extended by attributes from the RFC variant, so that the resulting structure complies to both standards:

      ```yaml showLineNumbers {4,23,27-38,38}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-extension-complex.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example for extension of TMF(v5) Model Definition with Extensible as part of an OAS3 API Specification

      The following shows the data structure of the TMF Error object as planned for the Version 5 of the OpenAPIs;
      in that upcoming version, the standard `@...` TMF properties are inherited from a base class `Extensible`,
      which defined the `@type` to be mandatory; to anticipate the upcoming version, it is recommended to already
      include this property.

      ```yaml showLineNumbers {4,22,26,28,30,56}
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-v5-extension-complex.oas.yaml"/>
      ```

    :::

    :::tip (collapsed) Example instance of the TMF variant

      The following shows examples of an actual instance of the TMF Error object as it might occur in an error response:

      Minimum viable Error object in a response with **REQUIRED** attributes:

      ```http showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-minimal-response-head.http"/>
      ```

      ```json showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-minimal-response-payload.json"/>
      ```

      Full Error object in a response with all attributes:

      ```http showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-full-response-head.http"/>
      ```

      ```json showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-full-response-payload.json"/>
      ```

      Note that the `status` field is a string that holds the HTTP status code of the error response,
      as an option extended by the error code.

      With TMF630-conformant extension:

      ```http showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-extended-response-head.http"/>
      ```

      ```json showLineNumbers
      <Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-tmf-runtime-extended-response-payload.json"/>
      ```

      Note that the `status` field in this case does not contain the extended error code,
      in order to be compatible with the RFC field being defined as integer.

    :::

  </TabItem>
</Tabs>

### Absolute or Relative URIs: "format: uri" vs. "format: uri-reference"

[RFC9457](https://www.rfc-editor.org/rfc/rfc9457.html) allows to use both absolute and relative URIs as value of the `type` property of the Error object.\
This contradicts the pattern required in the [Statement](#statement) section above, which defines the values to be absolute URIs.

Therefore, in the API Specification the `type` property **SHOULD** be defined as string with `format: uri` and the `pattern` as defined in the [Statement](#statement).

[TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) defined the `referenceError` property to be a URL pointing to documentation describing the error. Although [these Guidelines](../security/no-absolute-urls/index.md) recommend not to use absolute URLs for APIs, this is not true for documentation URLs. Therefore, in the API Specification the `referenceError` property **SHOULD** be defined as string with `format: uri`.

### Multiple Errors

As stated in [RFC9457, section 3](https://www.rfc-editor.org/rfc/rfc9457.html#section-3), multiple errors of the same kind (i.e. reported with the HTTP Status Code) can be conveyed by returning an Error object having an extension property `errors` of type array, whose elements each describes one of the errors.

On the other hand, the RFC does not allow to convey multiple errors of different kinds (i.e. relating to different HTTP Status Codes) in the same response, but recommends to report only the status code that relates to the most relevant or urgent problem because such a behavior does not fit the mindset of HTTP semantics.

We overrule this restriction by proposing extension of the Error object by an array `furtherErrors` of item type `Error`, i.e. a recursion of the Error object's structure. This way, it is also possible to convey multiple errors of different kinds in the same response. If this is supported by the API, the `errors` property **MUST** be defined in the API Specification as extension.

:::warning

Conveying multiple errors is strongly **NOT RECOMMENDED** and should only be applied in rare cases where this is absolutely necessary!

If an API supports reporting multiple errors in the same response (of only the same or of different status codes), the extension used to convey additional errors **MUST** be defined in the API Specification as extension. The base Error object definition **MUST NOT** be changed.

:::

:::tip (collapsed) Example for Error Object with Multiple Errors

The following shows an example of conveying multiple errors by extending the RFC basic definition.

```yaml showLineNumbers {4,21,55-60}
<Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-multiple.oas.yaml"/>
```

:::

## Assessment

Check for the presence and correct structure of the Error object in the API Specification, for each specified non-successful response.

Check for the presence of the specification of the URI pattern for the `type` property, if the RFC variant is used.

## Exceptions

Even if the general rule is to return detailed error information please keep in mind that there are some exceptions to this rule.

### Infrastructure-Reported Errors

When the error is not detected by the implementation of the service, but by some operational component of the infrastructure, e.g. a network Proxy, Router, the API gateway, or the cloud infrastructure, no Error object needs to be returned.

### Framework-Reported Errors

Errors may also be detected by the used implementation framework, like e.g. Java Spring or similar. In such cases, an Error object does not have to be returned.

### Status Codes Without Error Object

For some status codes, detailed error information is not necessary or even not allowed;
such cases are described in the corresponding detail page in the [HTTP Staus Codes](../http-details/http-statuscode/index.md) section of these guidelines.

### Head Method

A response to a head method never returns any content, and thus also **MUST NOT** return an Error object.

For details, see the description of the [head method](../technical/usage-head-method.md).

## Additional Information

For additional details refer to

- [RFC9457](https://www.rfc-editor.org/rfc/rfc9457.html)
- [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

### The M-API Error Object

The guidelines for the Magenta APIs (defined on DTAG European level) specify the Error object as follows below.

:::note (collapsed) Not part of Guideline: Compatibility with M-API

The following is not part of the actual guideline, but only given for information.

If compatibility with M-API is required, it can be realized by extending the above RFC and/or TMF Error objects, adding the attributes defined for M-APIs.

<!--
```mermaid
<Snippet src="/standards-and-security/api-guidelines/snippets/models/error/error-m-api.mmd"/>
```
-->

![error-m-api.mmd](/standards-and-security/api-guidelines/snippets/models/error/error-m-api.svg)

:::

For more details, see the M-API guideline details in [HAL API Governance, Versioning and Responsibility](https://wiki.telekom.de/display/HAL/Error+Handling#ErrorHandling-HTTPBodyErrorobject).

APIs that need to support both M-API and non-M-API consumers can implement the M-API extensions as optional extensions of either the RFC or the TMF Error object.

---

[^1]: This applies only if the error is reported by the service implementing the API, but not by some infrastructure component like a Proxy, Firewall, Gateway, Kubernetes cluster, and similar.

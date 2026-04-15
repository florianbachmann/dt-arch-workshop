---
title: HTTP Status Codes
---

# HTTP Status Codes

## General Statement

:::warning When to list a Status Code in the API Specification

A status code **MUST** be listed for an operation in the [API Specification](../../basics/api-specification.md) if and only if it is used in the implementation code.

Status codes that can be returned only by the infrastructure, or not at all, **MUST NOT** be listed.

In this context, "infrastructure" denotes any network element, proxy, the API Gateway, and also the implementation framework used for the provider service.

:::

:::warning Handling by Consumer

The Consumer **MUST** be prepared to receive any status code, even those not listed below and/or described on the details pages.

Being prepared means that as absolute minimum the consumer must continue working in all cases, preferable logging any error for inspection.

The Consumer **SHOULD** consider implementation of specific handling if the status code is listed in the API Specification.\
 This is also **RECOMMENDED** for status codes that might be returned by the infrastructure only.

:::

## Overview of HTTP Status Codes

For detailed statements, background and how other standards use the status codes, access the detail page of the status code.

:::info (collapsed) HTTP Status Codes: Tree Overview

```mermaid
<Snippet src="/standards-and-security/api-guidelines/snippets/http-status-codes/tree-of-codes.mmd"/>
```

:::

::::info HTTP Status Codes: Table Overview

:::note (collapsed) Legend

The below table columns provide information on the following:

  <Tabs>
    <TabItem value="tab1" label="Code">

      The numeric value of the Status Code and its descriptive name.

      A :pencil2: symbolizes that the detail page of the status code as undergone a change since the last release.

    </TabItem>
    <TabItem value="tab2" label="Operation">

      For which operations is the status code relevant?

      Note that for some status codes differentiation by operation is necessary, including distinction between

      - a query (`GET?query=`) and
      - single resource retrieval (`GET{id}`).

      For status codes that are not to be used, '---' is listed.

      `GET` always implies the corresponding `HEAD`.
    </TabItem>
    <TabItem value="tab3" label="Use in Service">

      May/should/must it be used by the code implementing the provider service?\
      In some cases special conditions exist when this applies; for details see the corresponding detail page.

      The symbols used in this column:

      :white_check_mark:   **MUST** be used.\
      :warning:            **MUST** be used under special conditions, see the detail page of this status code.\
      :x:                  **MUST NOT** be used.

    </TabItem>
    <TabItem value="tab4" label="Infrastructure">

      Can it originate from any component of the infrastructure, including TARDIS, a proxy or other network element, or the implementation framework (e.g. Spring)?

      The symbols used in this column:

      :white_check_mark:   This status code is known to be used. Consumer  **MUST** consider it.\
      :x:                  This status code is usually not used by the infrastructure.

    </TabItem>
    <TabItem value="tab5" label="Response Payload">

      What should be returned in the response payload?

      The symbols used in this column:

      :x:                  A payload **MUST NOT** be returned.\
      `---`                Indicates that the related status code is not used, so the response payload is not of interest here.

      Otherwise the to be returned payload is mentioned.

    </TabItem>
    <TabItem value="tab6" label="Header">

      Are request and/or response headers needed?

      The symbols used in this column:

      :warning:            Is connected to one or more specific request and/or response headers; see the detail page of this status code.\
      :x:                  There is no specific header involved with this status code.
      `---`                Indicates that the related status code is not used, so headers are not of interest here.

    </TabItem>
    <TabItem value="tab7" label="Repetition">

      Can a request be repeated when it has been rejected with this status code?

      The symbols used in this column:

      :information_source: Further information must be considered before repeating a request that has been rejected with this status code.\
      :x:                  A request that has been rejected with this status code must not be repeated unmodified.\
      `---`                Indicates that the related status code is not used, so repetitions are not of interest here.

    </TabItem>
    <TabItem value="tab8" label="Cacheable">
      Can a response with this status code be cached or not?

      The symbols used in this column:

      :white_check_mark:   Responses with this status codes are [heuristically Cacheable](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.1)\
      :x:                  Responses with this status code **MUST NOT** be cached.

    </TabItem>

  </Tabs>

:::

| Code                                                               | Operation                                    | use in<br/>Service | Infra-<br/>structure |             Response<br/>Payload             |  Header   | Repetition<br/>possible |     Cacheable      |
| ------------------------------------------------------------------ | -------------------------------------------- | :----------------: | :------------------: | :------------------------------------------: | :-------: | :---------------------: | :----------------: |
| [100<br/>Continue](informational/statuscode-100.md)                | `POST`<br/>`PUT`<br/>`PATCH`<br/>`DELETE`    |     :warning:      |         :x:          |                     :x:                      | :warning: |           ---           |        :x:         |
| [200<br/>OK](success/statuscode-200.md)                            | `GET?query=`                                 | :white_check_mark: |         :x:          | (Object with an)<br/> array of<br/>resources | :warning: |           ---           | :white_check_mark: |
| [200<br/>OK](success/statuscode-200.md)                            | `GET{id}`<br/>`PUT`<br/>`PATCH`              | :white_check_mark: |         :x:          |            addressed<br/>resource            | :warning: |           ---           | :white_check_mark: |
| [201<br/>Created](success/statuscode-201.md)                       | `POST`                                       | :white_check_mark: |         :x:          |           resource<br/>with new ID           | :warning: |           :x:           |        :x:         |
| [202<br/>Accepted](success/statuscode-202.md)                      | - **ALL** -                                  |     :warning:      |         :x:          |               status & monitor               |    :x:    |           :x:           |        :x:         |
| [203<br/>Non-Authoritative Information](success/statuscode-203.md) | ---                                          |        :x:         |         :x:          |                     ---                      |    ---    |           ---           | :white_check_mark: |
| [204<br/>No Content](success/statuscode-204.md)                    | `DELETE`                                     | :white_check_mark: |         :x:          |                     :x:                      |    :x:    |           :x:           | :white_check_mark: |
| [206<br/>Partial Content](success/statuscode-206.md)               | ---                                          |      :x:[^1]       |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [207<br/>Multi-Status](success/statuscode-207.md)                  | ---                                          |      :x:[^1]       |         :x:          |                     ---                      |    :x:    |           ---           |        :x:         |
| [300<br/>Multiple Choices](redirection/statuscode-300.md)          | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [301<br/>Moved Permanently](redirection/statuscode-301.md)         | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [302<br/>Found](redirection/statuscode-302.md)                     | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           |        :x:         |
| [303<br/>See Other](redirection/statuscode-303.md)                 | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           |        :x:         |
| [304<br/>Not Modified](redirection/statuscode-304.md)              | `GET`                                        |     :warning:      |         :x:          |                     :x:                      | :warning: |           :x:           |        :x:         |
| [307<br/>Temporary Redirect](redirection/statuscode-307.md)        | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           |        :x:         |
| [308<br/>Permanent Redirect](redirection/statuscode-308.md)        | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [400<br/>Bad Request](client-error/statuscode-400.md)              | - **ALL** -                                  | :white_check_mark: |  :white_check_mark:  |               **Error Object**               |    :x:    |           :x:           |        :x:         |
| [401<br/>Unauthorized](client-error/statuscode-401.md)             | - **ALL** -                                  | :white_check_mark: |  :white_check_mark:  |                     :x:                      | :warning: |           :x:           |        :x:         |
| [402<br/>Payment Required](client-error/statuscode-402.md)         | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           |        :x:         |
| [403<br/>Forbidden](client-error/statuscode-403.md)                | - **ALL** -                                  | :white_check_mark: |  :white_check_mark:  |                     :x:                      | :warning: |           :x:           |        :x:         |
| [404<br/>Not Found](client-error/statuscode-404.md)                | `GET?query=`                                 |        :x:         |  :white_check_mark:  |                     ---                      |    :x:    |           :x:           | :white_check_mark: |
| [404<br/>Not Found](client-error/statuscode-404.md)                | `GET{id}`<br/>`PUT`<br/>`PATCH`<br/>`DELETE` | :white_check_mark: |  :white_check_mark:  |             **Error Object**[^2]             |    :x:    |           :x:           | :white_check_mark: |
| [405<br/>Method Not Allowed](client-error/statuscode-405.md)       | ---                                          |        :x:         |  :white_check_mark:  |                     ---                      |    :x:    |           :x:           | :white_check_mark: |
| [406<br/>Not Acceptable](client-error/statuscode-406.md)           | - **ALL** -                                  | :white_check_mark: |  :white_check_mark:  |                     :x:                      | :warning: |           :x:           |        :x:         |
| [408<br/>Request Timeout](client-error/statuscode-408.md)          | ---                                          |        :x:         |  :white_check_mark:  |                     ---                      |    :x:    |           :x:           |        :x:         |
| [409<br/>Conflict](client-error/statuscode-409.md)                 | - **ALL** -                                  |     :warning:      |         :x:          |               **Error Object**               |    :x:    |  :information_source:   |        :x:         |
| [410<br/>Gone](client-error/statuscode-410.md)                     | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [411<br/>Length Required](client-error/statuscode-411.md)          | ---                                          |        :x:         |  :white_check_mark:  |                     ---                      | :warning: |           :x:           |        :x:         |
| [412<br/>Precondition Failed](client-error/statuscode-412.md)      | - **ALL** -                                  |     :warning:      |  :white_check_mark:  |               **Error Object**               | :warning: |           :x:           |        :x:         |
| [413<br/>Content Too Large](client-error/statuscode-413.md)        | - **ALL** -                                  |     :warning:      |  :white_check_mark:  |               **Error Object**               |    :x:    |           :x:           |        :x:         |
| [414<br/>Uri Too Long](client-error/statuscode-414.md)             | ---                                          |        :x:         |  :white_check_mark:  |                     ---                      |    :x:    |           :x:           | :white_check_mark: |
| [415<br/>Unsupported Media Type](client-error/statuscode-415.md)   | `POST`<br/>`PUT`<br/>`PATCH`                 | :white_check_mark: |  :white_check_mark:  |                     :x:                      | :warning: |           :x:           |        :x:         |
| [416<br/>Range Not Satisfiable](client-error/statuscode-416.md)    | ---                                          |      :x:[^1]       |         :x:          |                     ---                      | :warning: |           ---           |        :x:         |
| [417<br/>Expectation Failed](client-error/statuscode-417.md)       | `POST`<br/>`PUT`<br/>`PATCH`<br/>`DELETE`    |     :warning:      |         :x:          |                     :x:                      | :warning: |           ---           |        :x:         |
| [422<br/>Unprocessable Content](client-error/statuscode-422.md)    | `POST`<br/>`PATCH`                           |     :warning:      |         :x:          |                     ---                      | :warning: |           ---           |        :x:         |
| [428<br/>Precondition Required](client-error/statuscode-428.md)    | - **ALL** -                                  |     :warning:      |         :x:          |               **Error Object**               | :warning: |           :x:           |        :x:         |
| [429<br/>Too Many Requests](client-error/statuscode-429.md)        | - **ALL** -                                  |     :warning:      |  :white_check_mark:  |                     :x:                      | :warning: |  :information_source:   |        :x:         |
| [500<br/>Internal Server Error](server-error/statuscode-500.md)    | - **ALL** -                                  | :white_check_mark: |  :white_check_mark:  |               **Error Object**               |    :x:    |           :x:           |        :x:         |
| [501<br/>Not Implemented](server-error/statuscode-501.md)          | ---                                          |        :x:         |         :x:          |                     ---                      |    :x:    |           ---           | :white_check_mark: |
| [502<br/>Bad Gateway](server-error/statuscode-502.md)              | ---                                          |        :x:         |  :white_check_mark:  |               **Error Object**               |    :x:    |           :x:           |        :x:         |
| [503<br/>Service Unavailable](server-error/statuscode-503.md)      | - **ALL** -                                  |     :warning:      |  :white_check_mark:  |               **Error Object**               | :warning: |  :information_source:   |        :x:         |
| [504<br/>Gateway Timeout](server-error/statuscode-504.md)          | - **ALL** -                                  |     :warning:      |  :white_check_mark:  |               **Error Object**               |    :x:    |  :information_source:   |        :x:         |

::::

## Other HTTP Status Codes

For a full list of all official HTTP Status Codes, see the authoritative [Iana HTTP Status Code Registry](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml).

Other HTTP Status codes not listed in the tables above\
**MUST NOT** be used by API Providers and\
**MUST NOT** be specified by API Providers in specifications.

## Status Codes Relevant in Special Use Cases

### Expect Header Use Case

A client expects certain set of behaviors (expectations) that need to be supported by the server in order to properly handle this request.\
A server allows the client to specify certain expectations how the server should act, by using the [`Expect`](../http-headers/standard-headers/expect.md) header in the client request.

- [`100 Continue`](informational/statuscode-100.md)
- [`201 Created`](success/statuscode-201.md)[^3]
- [`202 Accepted`](success/statuscode-202.md)[^3]
- [`417 Expectation Failed`](client-error/statuscode-417.md)

### Queries that Do Not Find Anything

When a search request (`GET` with query parameters) does not find any resource matching the search criteria,
this is not an error, but the empty set is a valid result.\
Therefore rejecting the response with a `404 Not Found` status code is wrong;\
instead, respond with an empty result array and the following status code:

- [`200 OK`](success/statuscode-200.md)

### Requests that Address a Specific Single Resource

The following status code must be used when a request that addresses a specific single resource - usually by including the resource's `id` in the URL - cannot find or is not authorized to access the addressed resource:

- [`404 Not Found`](client-error/statuscode-404.md)

### Authentication & Authorization

The following status codes are specifically relevant when implementing authentication/authorization:

- [`401 Unauthorized`](client-error/statuscode-401.md)
- [`403 Forbidden`](client-error/statuscode-403.md)

### Business Error

The following status code must be used when conveying a [business error](../../basics/definitions.md#business-error)
that prevents the successful fulfillment of the request:

- [`409 Conflict`](client-error/statuscode-409.md)

### Avoid Lost-Updates / Optimistic Locking

The following status codes are specifically relevant when managing concurrent updates with optimistic locking to prevent the [Lost Update Problem](../../technical/lost-updates.md):

- [`412 Precondition Failed`](client-error/statuscode-412.md)
- [`428 Precondition Needed`](client-error/statuscode-428.md)

### Special Cases

The following status codes are somewhat special in their implementation. For details see the corresponding description:

- [`405 Method Not Allowed`](client-error/statuscode-405.md)

[^1]: may change in future, for details see the concerned status code's detail page.

[^2]: only for retrievals of a sub-resource

[^3]: see TMF630 API Design Guideline V5, Part 1; published in Preview (December 2025)

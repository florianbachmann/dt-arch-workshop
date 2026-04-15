---
title: Pagination
---

# Pagination and Its Use

## Statement

For each operation of an endpoint of an API that returns a list of entities, API Consumer and API Provider **MUST** use pagination.

**Offset-based Paging** **MUST** be applied as described in the [Implementation](#implementation) section.\
Other methods - Cursor-based or Time-based Paging - **MAY** only be applied when the below described criteria make it necessary.\
For a given endpoint and operation, only one method **MAY** be implemented.\
The chosen method **MUST** be mentioned in the operation's `description` in the API Specification.

The result, depending on the method chosen, **MUST** also contain pagination information and links according to HATEOAS, as defined in the [Implementation](#implementation) section.

:::warning Careful

Offset-based Paging is record-based, not page-based, i.e. the `offset` denotes the 0-based index of the result entity, not the number of the page!

:::

## Rationale

Request to APIs that return large of data items can take long, reducing user experience or even seriously impacting stability of the provider or the network, and can also exceed timeouts, thus not leading to the desired results.

As countermeasure, pagination, i.e. slicing the returned data into several "pages" each containing only part of the data records, must be applied to anticipate future growth.

Even if at the time of initial implementation the API can be expected to provide only relatively small data volumes, it must be anticipated that at later times the volume might significantly increase. Pagination may only be omitted if unanticipated growth can absolutely be excluded.

There are also limits in place in the infrastructure (proxies, gateways, etc.) that protect themselves against overload and actively cut-off or reject large messages (typically payloads > 1 MB, by default).

Even if we support Content-Encoding to enable data Compression, it still makes sense to implement pagination to support even the largest result lists.

All in all, pagination supports stability of the infrastructure. Without pagination, you might tie whole process chains and earn some IBI points.

There are various strategies to implement pagination, e.g.:

<Tabs>
  <TabItem value="offset-based" label="Offset-based paging (recommended)">

    * enables easy navigation to the first, previous, next or last page
    * enables consumer-defined sorting
    * assumes a stable and limited result set
    * no server-side state

  </TabItem>
  <TabItem value="cursor-based" label="Cursor-based paging">

    * enables page-by-page forward-iteration only
    * enables consumer-defined sorting
    * appropriate if the result set is volatile, growing, or "unlimited"
    * requires server-side state

  </TabItem>
  <TabItem value="time-based" label="Time-based paging">

    * enables page-by-page forward-iteration only
    * requires result objects having a timestamp
    * only supports sorting by that timestamp
    * appropriate if the result set is growing by adding "newer" objects
    * no server-side state

  </TabItem>
</Tabs>

In most cases, the Offset-based method, being comparably simple to implement on provider and consumer side, is the appropriate one.\
It is also the method promoted by TM Forum, see the [TMF REST API Design Guidelines Part 1, Version 4.0.2, Chapter 4.5.1: Paging](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/).

All these methods

- require to distribute the actual data retrieval across a sequence of requests:
  - the first request initiates the retrieval of data and returns one page of data (usually the first page, depending on request parameters)
  - for any other page, successive requests are needed
- are based on a set of parameters specific to that method, that need to be provided in the first and subsequent requests
- in each response return metadata on the returned page that inform on the contained data objects (see the `paging` structure defined in the [Implementation section](#implementation))

### Advantages of Offset-Based Paging

- easy to implement
- provides sorting features
- especially beneficial if data is mainly static during multiple paging-requests and if the data can be considered finite.
- enables the use of HATEOAS implementation, returning in each response links to the first, previous, next and last page (see [RFC5005: Feed Paging and Archiving, section 3: Paged Feeds](https://www.rfc-editor.org/rfc/rfc5005#section-3)), which can be used by user interfaces to enable easy navigation through the pages.

It is therefore **RECOMMENDED** to apply **Offset-based** paging;\
the other methods **MAY** only by applied when the actual conditions significantly deviate from the criteria that describe when offset-based paging is best suited:

Offset-based paging is best suited when:

- There is a concept or an idea of the total number of pages or results in the set.
- There is a requirement to navigate or skip pages of result pages.
- The dataset can be assumed to be stable over the time of retrieving the whole result set (individual records in the set are not added/edited/deleted → this can lead to inconsistencies in results of pages and counts).

### Deviation From Header-Based Linking

When applying Offset-based paging, links to specific pages should be provided in the responses.\
TM Forum in Part 1 of their [REST API Design Guidelines](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) uses the Link header to convey such references, as defined in RFC5988, meanwhile replaced by [RFC8288: Web Linking](https://www.rfc-editor.org/rfc/rfc8288.html). Taking into account the security considerations described in [section 5 of this RFC](https://www.rfc-editor.org/rfc/rfc8288.html#section-5): "_The content of the Link header field is not secure, private, or integrity-guaranteed_" suggests not to apply that solution.\

Noting that the header of requests/responses may be stored unencrypted in log files, whereas the message's body won't. Therefore, the links **MUST** be provided in a specific `_link` structure as part of the payload, additional to the above-mentioned `paging` metadata.

:::info

Even if your data might be stable or nearly static and very limited in amount, you must implement pagination,
just to make your API future-proof and to be prepared for changes in the frame conditions of your data.
Also, consumers therefore can expect that all APIs implement pagination.

:::

## Implementation

When implementing paging then

- prefer [offset-based paging](#offset-based-paging),
- choose the parameters corresponding to the chosen method,
- meet the requirements response headers and paging information,
- in case of offset-based paging, provide the `_links` links to enable HATEOAS,
- use a named array of your resource when you return the list of the resources,
- use the correct response codes, and
- document all these details in the API specification.

Also, have a look at the below API Specification, Example and API Flow sections of the supported methods.

Note that REST demands the communication between consumer and provider be stateless, so that subsequent requests are not bound to be processed by the same service instance as the previous one. For pagination, this means that the individual requests are not processed in the same session, the provider must not determine the complete result-set upon the initial request and store it internally for the following requests; instead, each page request must be processed independently of the other requests of the overall data retrieval.

### Offset-Based Paging

Using offsets to paginate data is one of the most widely used techniques for pagination.
It's a really simple approach using the parameters offset and limit, which are well-known from paging in databases:

<Tabs>
  <TabItem value="parameters" label="Parameters" default>
    * `offset`:\
        numeric zero-based offset of the first element provided on a page representing a collection request;
        optional, defaults to 0.
    * `limit`:\
        client suggested limit to restrict the number of entries on a page;\
        optional, defaults to a **default value** to be defined by the provider;\
        the value must not exceed a fixed maximum value for the page size that the provider must specify in the API Specification and implement in the service
    * `sort`:\
        comma-separated list of fields to define the sort order. To indicate sorting direction, fields can be prefixed with + (ascending) or - (descending), e.g. /orders?sort=+id;\
        optional; the provider should define and document in the API Specification the default sorting;\
        the fields/combinations of fields that can be used for sorting should be described in the API Specification (e.g. if not all sort parameter combinations and sort sequences are supported by database indices)

    It is recommended, but not required to use the same `limit` value for all requests of an overall data retrieval sequence.

  </TabItem>
  <TabItem value="response-headers-offset-based" label="Response Headers">
    * `X-Result-Count`:\
       The number of result objects returned on this page;
       mandatory
    * `X-Total-Count`:\
       The total number of result objects found;\
       mandatory, except when the computation of this value is a complex process that might exceed response timeouts.

    :::info

        * The use of `X-Total-Count` header, `X-Result-Count` header and `total` seems to be redundant, but it is not, especially when using HEAD instead of GET. The `X-Total-Count` header contains the total count of _all the data_, whereas `X-Result-Count` header contains the total count of the with pagination requested part.
        * The determination of `X-Total-Count` might be a very time-consuming process. To prevent a time-out in case of large datasets, provide some default value which represent at scale the amount of the data to expect; not of the partial response but of all the data.
        * _See also [X-Total-Count header](../../http-details/http-headers/proprietary-headers/x-total-count.md) and [X-Result-Count header](../../http-details/http-headers/proprietary-headers/x-result-count.md)_

    :::

  </TabItem>
  <TabItem value="response-body-offset-based" label="Response Body">

    The response body in case of success comprises the following three mandatory elements:
    * `paging`:\
       a structure informing on the number of the returned page, assuming that all previous calls used the same value for the `limit` parameter;
       the structure comprises the following mandatory attributes:
        * `total` - non-negative integer with the total count of results in the set.
        * `page` - the 1-based number of the current page of results.
        * `last_page` - the index of the last page of results, based on the `limit` parameter provided with the current request.
    * `_links`:\
       a structure providing hyperlinks to easily navigate forwards and backwards through the sequence of pages,
       assuming that all pages have the size given by the `limit` parameter provided with the current request;
       this structure comprises the following attributes, each being the URI or URI-reference with query and paging parameters to the respective page,
       and being mandatory with the mentioned exceptions:
        * `self`  - the current page of results.
        * `first` - the first page of results.
        * `prev`  - the previous page of results; if the current page is the first page, this attribute must be omitted.
        * `next`  - the next page of results; if the current page is the last page, this attribute must be omitted.
        * `last`  - the last page of results.
    * a named array of the found result objects:\
      the array contains at most as many result objects as requested by the `limit` parameter;
      if the `offset` value provided in the current request is larger than the total number of result sets,
      an `400 Bad Request` error must be returned;
      note that the index to the result set is zero-based, so that in case of an empty result-set,
      the 0-offset usually requested in the initial request is valid, and an empty array must be returned.

  </TabItem>
  <TabItem value="response-codes-offset-based" label="Response Codes">

    [TMF REST API Design Guidelines Part 1, Version 4.0.2](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/), Chapter 4.5.1 (Paging) states to use response code `200 OK` and `206 Partial Content`, whereas [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#name-206-partial-content) states that the `206` response code is to be used for range requests only, especially for byte or multipart content. This is further discussed in the TMF Community: [Use of HTTP Status 206 for pages](https://engage.tmforum.org/communities/community-home/digestviewer/viewthread?GroupId=31&MessageKey=fa3e6f22-cbb7-43b3-a620-d962f03085a3&CommunityKey=d543b8ba-9d3a-4121-85ce-5b68e6c31ce5&tab=digestviewer#bm4b619c91-780d-44f9-b0db-f2f87656cbfc), resulting in the statement that response code `206` is meant to be used for Range-requests specified in [RFC9110 section 14: Range Requests](https://www.rfc-editor.org/rfc/rfc9110.html#name-range-requests) and not if offset-based paging is applied.

    So far, neither TM Forum nor we support Range Request based paging, and consequently, `206` must not be used.

    Instead, for successful requests, `200 OK` is the correct status code that must be used; this corresponds to the fact that a paging was processed with success when it provided the requested results, i.e. the elements of the overall result set starting at the requested `offset` index and not exceeding the page `limit`.

  </TabItem>
  <TabItem value="additional-requirements-offset-based" label="Additional requirements">

    The provider must

    * define a **maximum value** for the `limit` parameter and reject any request trying to retrieve more than this limit; the value must be specified in the API Specification as `maximum` attribute of the parameter.
    * define a **default value** for the `limit` parameter and use it whenever the consumer does not explicitly specify a value; that value must not exceed the maximum value; the value should be specified in the API Specification as `default` attribute of the parameter.
    * define a **default sorting** for the `sort` parameter; that sorting should be documented in the API Specification as part of the description attribute of the parameter.
    * if necessary to avoid slow sorting, document the supported sort parameter combinations (fields, direction, field combination) in the API Specification as part of the description attribute of the parameter.

  </TabItem>
  <TabItem value="example-specification-offset-based" label="Example API Specification">

    The following example API Specification (using the OpenAPI Specification version 3.0.3) demonstrates how the required elements can be specified in a well-structured manner, with elements that can be re-used for all the API's operations that return object lists.

    In the components section, specify:

    * in `components/parameters`:\
        * the `Offset` parameter
        * the `Limit` parameter
    * the `Sort` parameter
        * in `components/schemas`:
    * the `Paging` structure
        * the `Links` structure
    * in `components/headers`:
        * the response header `X-Total-Count
        * the response header `X-Result-Count

    For each operation that possibly returns a list of objects, in the success-response:\

    * a `paging` property referring by `$ref` to the `Paging` schema.
    * a `_links` property referring by `$ref` to the `Links` schema.
    * a named property of type `array` for conveying the actual list of entities; as name you should use the resource name or the default `items`.

    :::tip (collapsed) Example: API Specification with the described parameters and response elements (result array, paging, links, headers)

    ```yaml showLineNumbers {4,20,21,27-30,35,37,43,47,49,57,59,63,67,71,75-78,79,83,87,91,95,99,103-106,108,113,120,129,139,147,154}
    <Snippet src="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-offset-based.oas.yaml"/>
    ```

    :::

  </TabItem>
  <TabItem value="example-requests-responses-offset-based" label="Example Requests & Responses">

    :::tip (collapsed) Example: Return the first page of results for the given search criteria and sorting, limited to 10 items

        *Request:*

        ```http
        GET /account?<search criteria>&sort=<sorting fields>&limit=10   # offset defaults to 0
        ```

        *Response:*

        ```http
        200 OK
        Content-Type: application/json
        X-Result-Count: 10
        X-Total-Results: 45
        ``

        ```json lineNumbers
        {
            "items": [...],
            "paging": {
                "total": 45,
                "page": 1,
                "last_page": 5
            },
            "_links": {
                "first":    "/account?<search criteria>&sort=<sorting fields>&offset=0&limit=10",
                # no "prev", we are on the first page
                "self":     "/account?<search criteria>&sort=<sorting fields>&offset=0&limit=10",
                "next":     "/account?<search criteria>&sort=<sorting fields>&offset=10&limit=10",
                "last":     "/account?<search criteria>&sort=<sorting fields>&offset=40&limit=10"
            }
        }
        ```

    :::

    :::tip (collapsed) Example: Return the second page of results for the given query criteria and sorting, limited to 10 items

        *Request:*

        ```http
        GET /account?<search criteria>&sort=<sorting fields>&offset=10&limit=10
        ```

        *Response:*

        ```http
        200 OK
        Content-Type: application/json
        X-Result-Count: 10
        X-Total-Results: 45
        ``

        ```json lineNumbers
        {
            "items": [...],
            "paging": {
                "total": 45,
                "page": 2,
                "last_page": 5
            },
            "_links": {
                "first":    "/account?<search criteria>&sort=<sorting fields>&offset=0&limit=10",
                "prev":     "/account?<search criteria>&sort=<sorting fields>&offset=0&limit=10",
                "self":     "/account?<search criteria>&sort=<sorting fields>&offset=10&limit=10",
                "next":     "/account?<search criteria>&sort=<sorting fields>&offset=20&limit=10",
                "last":     "/account?<search criteria>&sort=<sorting fields>&offset=40&limit=10"
            }
        ```

    :::

    :::tip (collapsed) Example: Return the last page of results for the given query criteria and sorting, limited to 10 items, but only 5 remaining returned

        *Request:*

        ```http
        GET /account?<search criteria>&sort=<sorting fields>&offset=40&limit=10
        ```

        *Response:*

        ```http
        200 OK
        Content-Type: application/json
        X-Result-Count: 5
        X-Total-Results: 45
        ```

        ```json lineNumbers
        {
            "items": [...],
            "paging": {
                "total": 45,
                "page": 5,
                "last_page": 5
            },
            "_links": {
                "first":    "/account?<search criteria>&sort=<sorting fields>&offset=0&limit=10",
                "prev":     "/account?<search criteria>&sort=<sorting fields>&offset=30&limit=10",
                "self":     "/account?<search criteria>&sort=<sorting fields>&offset=40&limit=10",
                # no "next", we are on the last page
                "last":     "/account?<search criteria>&sort=<sorting fields>&offset=40&limit=10"
            }
        }
        ```

    :::

    :::tip (collapsed) Example: Attempt to navigate beyond the last page

        *Request:*

        ```http
        GET /account?<search criteria>&sort=<sorting fields>&offset=50&limit=10
        ```

        *Response:*

        ```http
        400 Bad Request
        Content-Type: application/json+problem
        ```

        ```json lineNumbers
        {
            # provide an Error object with a type that is defined to indicate the out-of-range error
        }
        ```

    :::

  </TabItem>
  <TabItem value="api-flow-offset-based" label="API Flow">

    :::tip (collapsed) Example: Sequence of API calls for a GET request with offset-based pagination

    <!--
    ```mermaid
    <Snippet src="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-cursor-based.mmd"/>
    ```
    -->

    ![pagination-cursor-based.mmd](/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-cursor-based.svg)

    :::

  </TabItem>
</Tabs>

### Bad Practices

The following use cases show very **Bad Practices** to implement or use of pagination. **DO NOT** do this!

#### Pagination-Bad-Practice Use Case 1: Batch-Calling

An API implements pagination. An API Consumer starts with the first request to determine the `X-Total-Count` header containing the total count of _all the data_. Then the API Consumer calculates the offsets for _all_ pagination requests and prepares in advance _all_ the requests to get all the data. Then the API consumer makes a _Batch call_ (or making parallel calls) firing _all_ the prepared requests within seconds.\
This consumer behavior will overburden the microservice behind the API and such a consumer behavior will also be visible in any Performance monitoring!\
So this kind of API consumer will not get away with such a usage of pagination.

#### Pagination-Bad-Practice Use Case 2: Calling-Once-Only

An API implements pagination. An API Consumer starts with the first request to determine the `X-Total-Count` header containing the total count of _all the data_. Then the API Consumer makes only one request with page size `limit` equal to the `X-Total-Count`, getting _all the data_ within one single request.\
This consumer behavior will overburden the microservice behind the API and such usage will likely fail because of any given limit of data size (of the middleware) or timeout.

#### Pagination-Bad-Practice Use Case 3: Caching-In-Microservice

An API implements pagination. An API Consumer starts with the first request for the first page. Then, for this first request, the API provider (or the microservice behind the API) determines _all the data_ from his database without any limit and writes _all the data_ into an in-memory cache. The next pagination requests for the next pages will be fulfilled with the data from the cache.\
This provider behavior/implementation will overburden the database of the microservice at the first pagination request of the consumer. With this the first request will probably take very long so the API consumer might get impatient and fires again the same first-time-pagination-request, probably starting the caching again and therefore overburdening the microservice even more.\

## Assessment

- Check for the specification of pagination-related headers, query parameters, data structures.
- Determine the pagination method from the specified elements.

## Exceptions

In general, the Offset-based paging must be chosen. Other options may only be chosen when the described criteria make that necessary for the corresponding API.\
An API must not support several different paging methods.

## Additional Information

### Implementation of Cursor-Based Paging

Please see [Cursor-Based paging](cursor-based-paging.md)

### Implementation of Time-Based Paging

Please see [Time-based](time-based-paging.md)

### Links

See also:

- [RFC 3339: Date and Time on the Internet: Timestamps](https://datatracker.ietf.org/doc/html/rfc3339)
- [RFC 5005: Feed Paging and Archiving, section 3: Paged Feeds](https://www.rfc-editor.org/rfc/rfc5005#section-3)
- [RFC 8288: Web Linking](https://www.rfc-editor.org/rfc/rfc8288.html)
- [RFC 9110: HTML Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [TM Forum REST API Design Guidelines Part 1, Version 4.0.2](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)
- [TMF Community: Use of HTTP Status 206 for pages](https://engage.tmforum.org/communities/community-home/digestviewer/viewthread?GroupId=31&MessageKey=fa3e6f22-cbb7-43b3-a620-d962f03085a3&CommunityKey=d543b8ba-9d3a-4121-85ce-5b68e6c31ce5&tab=digestviewer#bm4b619c91-780d-44f9-b0db-f2f87656cbfc)
- [HATEOAS](https://de.wikipedia.org/wiki/HATEOAS)

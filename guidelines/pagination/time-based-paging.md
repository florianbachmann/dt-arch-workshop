---
title: Time-Based
---

<!-- cspell:words toffset -->

# Time-Based Paging

Time-based pagination is a specialization of the Cursor-based approach for time-series queries using timestamps instead of cursors.

In addition to the condition mentioned for cursor-based paging, it is best suited when:

- There is some notion of timestamp for the resource type to be retrieved.
- The result-set has to be anticipated to grow while being iterated, by appending additional, i.e. "newer" objects.

## Parameters

- `toffset`:  
  must hold an [RFC3339](https://datatracker.ietf.org/doc/html/rfc3339) formatted `date` or `date-time` string to denote the first item in the page of results.
  if not provided, a `400 Bad Request` with an appropriate `Error` details object must be returned.
- `limit`:  
  client suggested limit to restrict the number of entries on a page.

Notes:

- Sorting is implicitly defined to by according to the timestamp, with direction from older to younger objects to accommodate the assumed growth by newer objects.
- Iteration has to be accomplished by using the timestamp of the last object of the previous request as starting point of the subsequent request.
- If there are several result objects having the same timestamp value (e.g. because the resolution of the timestamps is limited), and they are assigned to several pages, iteration may become difficult and if not well-implemented might even lead to infinite loops; therefore it is necessary to always return all objects having the same timestamp, even if that exceeds the requested or maximum page size.

It is recommended, but not required to use the same `limit` value for all requests of an overall data retrieval sequence.

## Response Headers

- `X-Result-Count`:  
  The number of result objects returned on this page;
  mandatory

Note:

- `X-Total-Count` is not relevant here, as this method usually is used only in scenarios where this information cannot be determined in advance, before the end of page iteration has been reached.

## Response Body

The response body in case of success comprises the following mandatory element:

- a named array of the found result objects:  
  as name you should use the resource name or the default `items`.
  the array contains at most as many result objects as requested by the `limit` parameter.
  The elements of the array must contain the timestamp used for paging, so that the successive page can be requested by using as `toffset` the timestamp of the last element of the previous page, increased by the resolution of the timestamp values.

Notes:

- the `paging` structure is not relevant here, as this method usually is used only in scenarios where the total number of result objects and thus the number of pages cannot be determined in advance, before the end of page iteration has been reached; the number of the current page can always be determined by the consumer by counting the individual requests.
- the `_list` structure is not relevant here, as this method does not rely on cursors being returned.

## Response Codes

For the same reason as for Offset-based paging, only the `200 OK` status codes may be used for successful responses.

When the total result set does not contain a newer object than the `toffset` value, the response must also respond with `200 OK`, providing an empty page.

## Additional Requirements for the Provider

The provider must

- define a **maximum value** for the `limit` parameter and reject any request trying to retrieve more than this limit; the value must be specified in the API Specification as `maximum` attribute of the parameter.
- define a **default value** for the `limit` parameter and use it whenever the consumer does not explicitly specify a value; that value must not exceed the maximum value; the value should be specified in the API Specification as `default` attribute of the parameter.
- maintain a timestamp property for the resources, and document as part of the request which property is used as timestamp, including its resolution (e.g. 1 sec).

## Example API Specification

The following example API Specification (using the OpenAPI Specification version 3.0.3) demonstrates how the required elements can be specified in a well-structured manner, with elements that can be re-used for all the API's operations that return object lists.

In the components section, specify:

- in `components/parameters`:
  - the `TOffset` parameter
  - the `Limit` parameter
- in `components/headers`:
  - the response header `X-Result-Count

For each operation that possibly returns a list of objects, in the success-response:

- a named property of type `array` for conveying the actual list of entities; as name you should use the resource name.

:::tip (collapsed) Example: API Specification with the described parameters and response elements (result array, links, headers)

```yaml showLineNumbers {4,28,29,31,34,41,51,58,66}
<Snippet src="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-time-based.oas.yaml"/>
```

:::

## Example Requests and Responses

:::tip (collapsed) Example: Return the first page of results for the given query criteria, limited to 10 items

**Request:**

```http
GET /account?q=<criteria>&toffset=2023-01-01T00:00:00Z&limit=10
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 12
```

```json
{
  "items": [
    // ...,
    {
      // ...,
      "someTimeStamp": "2023-01-05T17:23:56Z"
    }
  ]
}
```

:::

In the above, we assume that the "Account" resource contains a property "someTimeStamp" with resolution 1 sec that takes the role of the paging timestamp, and that for the last element of the page that attribute has the value as shown.  
Note that in the above example, 12, i.e. more than the requested 10, objects are returned, because the 10th and 11th object have the same timestamp value.

:::tip (collapsed) Example: Based on that, the second page of results is retrieved as follows

**Request:**

```http
GET /account?toffset=2023-01-05T17:23:57Z&limit=10  # timestamp of last object increased by the 1 sec resolution
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 10
```

```json
{
    "items": [...]
}
```

:::

:::tip (collapsed) Example: Attempt to navigate beyond the last object of the overall result set by using a 'toffset' younger than the newest object

**Request:**

```http
GET /account?toffset=2099-12-31T23:59:59Z&limit=10
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 0
```

```json
{
  "items": [] // empty page returned
}
```

:::

## API Flow

:::tip (collapsed) Example: Sequence of API calls for a GET request with time-based pagination

<!--
```mermaid
<Snippet src="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-time-based.mmd"/>
```
-->

![pagination-time-based.mmd](/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-time-based.svg)

:::

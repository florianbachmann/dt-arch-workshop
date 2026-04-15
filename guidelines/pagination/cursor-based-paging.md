---
title: Cursor-Based
---

# Cursor-Based Pagination

Cursor-based pagination works by returning a pointer to a specific item in the dataset.

It is best suited when:

- There is no concept of the total number of pages or results in the set.
- There is no requirement to navigate or skip pages or result pages, only sequential forward iteration is needed.
- On subsequent requests, the server returns results after the given pointer.

## Parameters

- `cursor`:\
  an opaque pointer to a page, never to be inspected or constructed by clients;\
  it usually encodes (encrypted) the page position, i.e. the identifier of the first or last page element,
  the pagination direction, and the applied query filters and sorting to recreate the collection.
  For the initial request, the cursor has not yet been provided by the service and therefore must not be used;
  for the subsequent requests, the cursor returned by the provider in the previous response must be used;
  the earlier cursors may not be valid anymore and therefore should not be provided by the consumer in an attempt to access a previous page.
- `limit`:\
  client suggested limit to restrict the number of entries on a page.
  optional, defaults to a **default value** to be defined by the provider;\
  the value must not exceed a fixed maximum value for the page size that the provider must specify in the API Specification and implement in the service
- `sort`:\
  comma-separated list of fields to define the sort order. To indicate sorting direction, fields can be prefixed with + (ascending) or - (descending), e.g. /orders?sort=+id;\
  optional; the provider should define and document in the API Specification the default sorting;\
  the fields/combinations of fields that can be used for sorting should be described in the API Specification (e.g. if not all sorting schemes are supported by database indices)

It is recommended, but not required to use the same `limit` value for all requests of an overall data retrieval sequence.

## Response Headers

- `X-Result-Count`:\
  The number of result objects returned on this page;
  mandatory

Note:

- `X-Total-Count` is not relevant here, as this method usually is used only in scenarios where this information cannot be determined in advance, before the end of page iteration has been reached.

## Response Body

The response body in case of success comprises the following two mandatory elements:

- `_links`:\
  a structure providing hyperlinks to easily iterate the sequence of pages;
  this structure comprises the following attributes, each being the opaque cursor for the respective page,
  and being mandatory with the mentioned exceptions:
  - `self` - the current page of results, as provided in the request.
  - `next` - the next page of results; if the current page is the last page, this attribute must be omitted.
- a named array of the found result objects:\
  the array contains at most as many result objects as requested by the `limit` parameter; as name you should use the resource name or the default `items`.

Notes:

- the `paging` structure is not relevant here, as this method usually is used only in scenarios where the total number of result objects and thus the number of pages cannot be determined in advance, before the end of page iteration has been reached; the number of the current page can always be determined by the consumer by counting the individual requests.
- the `first`, `prev`, `last` links are not relevant here, as this method only supports strict sequential forward iteration.

## Response Codes

For the same reason as for Offset-based paging, only the `200 OK` status codes may be used for successful responses.

## Additional Requirements for the Provider

The provider must

- define a **maximum value** for the `limit` parameter and reject any request trying to retrieve more than this limit; the value must be specified in the API Specification as `maximum` attribute of the parameter.
- define a **default value** for the `limit` parameter and use it whenever the consumer does not explicitly specify a value; that value must not exceed the maximum value; the value should be specified in the API Specification as `default` attribute of the parameter.
- define a **default sorting** for the `sort` parameter; that sorting should be documented in the API Specification as part of the description attribute of the parameter.
- if necessary to avoid slow sorting, document the supported sorting schemes (fields, direction, field combination) in the API Specification as part of the description attribute of the parameter.

## Example API Specification

The following example API Specification (using the OpenAPI Specification version 3.0.3) demonstrates how the required elements can be specified in a well-structured manner, with elements that can be re-used for all the API's operations that return object lists.

In the components section, specify:

- in `components/parameters`:
  - the `Cursor` parameter
  - the `Limit` parameter
  - the `Sort` parameter
- in `components/schemas`:
  - the `Links` structure
- in `components/headers`:
  - the response header `X-Result-Count

For each operation that possibly returns a list of objects, in the success-response:

- a `_links` property referring by `$ref` to the `Link` schema.
- a named property of type `array` for conveying the actual list of entities; as name you should use the resource name.

:::tip (collapsed) Example: API Specification with the described parameters and response elements (result array, links, headers)

```yaml showLineNumbers {4,28-30,32,35,42,46,54,58,62,70,77,84,94}
<Snippet srcr="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-cursor-based.oas.yaml"/>
```

:::

## Example Requests and Responses

:::tip (collapsed) Example: Return the first page of results for the given query criteria, limited to 10 items

**Request:**

```http
GET /account?<search criteria>&sort=<list of search fields>&limit=10
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 10
```

```json
{
  "items": [
    // ...
  ],
  "_links": {
    "self": "1374004777531007833", // opaque cursor to the current page
    "next": "2357859690745678238" // opaque cursor to the next page
  }
}
```

:::

:::tip (collapsed) Example: Return the second page of results for the given query criteria, limited to 10 items

**Request:**

```http
GET /account?cursor=2357859690745678238&limit=10  # cursor is the "next" cursor provided with the previous response
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 10
```

```json
{
  "items": [
    // ...
  ],
  "_links": {
    "self": "2357859690745678238", // opaque cursor to the current page
    "next": "3956940097789678966" // opaque cursor to the next page
  }
}
```

:::

:::tip (collapsed) Example: If the to-be-returned page is the last one

**Request:**

```http
GET /account?cursor=48987898759357z8995&limit=10  # cursor is the "next" cursor provided with the previous response
```

**Response:**

```http
200 OK
Content-Type: application/json
X-Result-Count: 5
```

```json
{
  "items": [
    // ...
  ],
  "_links": {
    "self": "48987898759357z8995" // opaque cursor to the current page, which is the last page
    // no "next", as there is no other page
  }
}
```

:::tip (collapsed) Example: Attempt to navigate beyond the last page

... is not possible, no "next" cursor was provided.

:::

## API Flow

:::info (collapsed) Sequence of API calls for a GET request with cursor-based pagination

<!--
```mermaid
<Snippet src="/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-cursor-based.mmd"/>
```
-->

![pagination-cursor-based.mmd](/standards-and-security/api-guidelines/snippets/technical-use-cases/pagination-cursor-based.svg)

:::

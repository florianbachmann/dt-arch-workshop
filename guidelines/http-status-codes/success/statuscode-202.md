---
title: 202 Accepted
---

# 202 Accepted

## Statement

<Tabs>
  <TabItem value="semantics" label="Semantics">
    The `202 Accepted` status code indicates that a request has been received and will be handled asynchronously.

    :::note

      **Fulfillment not guaranteed**

      The `202 Accepted` status code ONLY signals that the request was received and understood,
      it does neither indicate success of performing the requested function,
      nor does it state when the function will be executed, or if it will be executed at all.

    :::

    The `202 Accepted` status code **MUST NOT** be used for any other purpose.

  </TabItem>
  <TabItem value="service" label="Usage by Service">
    **MUST** be used if a request has been received and will be handled asynchronously.
  </TabItem>
  <TabItem value="infrastructure" label="Usage by Infrastructure">
    no
  </TabItem>
  <TabItem value="specification" label="List in API Specification">
    **MUST** be listed for an operation that is able to handle a response asynchronously.

    The provide **MUST** describe in the description of the concerned operation
    in the API Specification and/or API's documentation if and how consumers can
    obtain information on the status and/or result of the requested operation.

  </TabItem>
  <TabItem value="header" label="Related Headers">
    none
  </TabItem>
  <TabItem value="response" label="Response Payload">
    **SHOULD** return the request's current status and point to (or embed) a status monitor that can provide the user with an estimate of when the request will be fulfilled.
  </TabItem>
  <TabItem value="consumer" label="Consumer">
    **SHOULD** consider examination of the result of the asynchronously processed operation,  
    e.g. by checking a status or preparing to receive notifications;  
    note that the way the result is made available by the provider depends on the provider's
    implementation and therefore **MUST** be described in the API's documentation.
  </TabItem>
  <TabItem value="cachable" label="Cacheable">
    no
  </TabItem>
</Tabs>

## Rationale

### Analysis of Existing APIs

The `202` response code is used by quite a number of APIs exposed on TARDIS Production;
the following non-exhaustive list provides some of the found uses:

- indication that a request has been received and will be handled asynchronously
- indication that a `POST` for a task resource has successfully been performed, returning the created task resource
  - this is incorrect, because creating the task resource is a synchronous activity
    and thus must be replied by a `201 Created` response; the ´created task resource must be returned and may either contain the result of the task
    or an ID of the task that can be used for retrieving the status of the task and after its completion the results
- successful response to a `POST` request - only correct if the `POST` will be performed asynchronously, then the to be created resource must not be returned

As defined by the HTTP Semantics section below, this status code is bound to asynchronous processing or requests;
therefore no other use is allowed.

### Synchronous Success Not Excluded

In general, the decision whether a requested operation is executed immediately (i.e. synchronously) or not (i.e. asynchronously) is up to the API's provider, and might be met on a case by case basis, e.g. to shift processing to a period with less load.

Therefore, the provider may specify for the same operation both status codes - `202 Accepted` for asynchronous behavior and one of the other `20x`codes for the synchronous case. Consumers can identify this from the API Specification, and then have to be able to cope with both modes.

Of course the API may also define some means - e.g. a request header or parameter - for consumers to choose between synchronous and asynchronous mode.

## Implementation

The `202 Accepted` status code **MUST** be specified for any operation that is able to handle a response asynchronously.

## Assessment

So far, there is no way for the Linter to decide if an operation implements asynchronous behavior and thus requires the `202 Accepted` status code.  
It must only ensure that if the `202` is not specified, any other status code appropriate for this kind of operation is defined.

## Exceptions

NONE

## Additional Information

The below information is provided only as reference to sources taken into consideration for the guideline.  
It is only provided for those interested in the backgrounds and are not part of these guidelines in any way.

<Tabs>
  <TabItem value="rest" label="REST context">

    There is no specific REST semantics of this HTTP status code.

  </TabItem>
  <TabItem value="http" label="Definition according to HTTP semantics">

    [RFC9110 Section 15.3.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.3) defines:

    The `202 Accepted` status code indicates that the request has been accepted for processing, but the processing has not been completed.

    The request might or might not eventually be acted upon, as it might be disallowed when processing actually takes place. There is no facility in HTTP for re-sending a status code from an asynchronous operation.

    The `202` response is intentionally noncommittal. Its purpose is to allow a server to accept a request for some other process (perhaps a batch-oriented process that is only run once per day) without requiring that the user agent's connection to the server persist until the process is completed. The representation sent with this response ought to describe the request's current status and point to (or embed) a status monitor that can provide the user with an estimate of when the request will be fulfilled.

    Source: [RFC9110: HTTP Semantics, section 15.3.3](https://www.rfc-editor.org/rfc/rfc9110#section-15.3.3)

  </TabItem>
  <TabItem value="tmforum" label="TM Forum Definitions of Use">

    Part 1, section 3.3 of [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/) specifies as condition for using this status code:

     **MUST** be used to indicate successful start of an asynchronous action.

     Source: [TMF630 API Design Guidelines, Version 4.2.0](https://www.tmforum.org/resources/specification/tmf630-rest-api-design-guidelines-4-2-0/)

  </TabItem>
  <TabItem value="camara" label="CAMARA Definitions of Use">

    The [CAMARA API Design Guidelines](https://github.com/camaraproject/Commonalities/blob/main/documentation/CAMARA-API-Design-Guide.md) (as of 29.01.2026) do not explicitly differentiate the 2xx success response codes,
    but they refer to the [CAMARA OpenAPI Linting Rules Implementation Guideline](https://github.com/camaraproject/Commonalities/blob/main/documentation/API-linting-Implementation-Guideline.md) that describes how to use a linter to check CAMARA API Specifications, including the correct use of response codes.

  </TabItem>
  <TabItem value="m-api" label="M-API Definition of Use">

    The [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling) (as of 06.03.2024) define the application of this status code as follows:

    The request has been accepted for processing, but processing is not yet complete.

    Source: [M-API Error Handling](https://wiki.telekom.de/display/HAL/Error+Handling)

  </TabItem>
</Tabs>

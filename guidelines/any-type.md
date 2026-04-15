---
title: The "Any" Type
description: Guidelines for using Any Type in APIs
---

# The "Any" Type

## Statement

The "`Any`" type and similar constructs with `{}` **MUST NOT** be used in any API.

## Rationale

The reason for disallowing the use of the `Any` type and similar constructs is that inputs are not defined in the API and therefore cannot be validated.\
This establishes a serious risk of e.g. code injections and similar, thus it is a PSA violation[^1].

## Implementation

Use only proper schema definitions and data types that clearly define the structure of the data, apply restricting validation properties wherever possible, like e.g. size limitations, patterns, formats, types etc.

There are 4 main categories of constructs that are not allowed, because they have the meaning of `Any`, `whatever` or `none` and thus are a risk for the consumer and the provider of the API:

1. Any type constructs
2. No content constructs
3. Empty definition constructs
4. Empty security constructs

### Any Type Constructs

The following constructs have the meaning of `Any` - that is you could use any schema object you like; it is **NOT** to be validated against a defined Json schema - and are therefore not allowed:

- `type: object` _without any further definition (e.g. properties, additionalProperties, patternProperties, etc.)_
- `properties: {}`
- `myPropertyName: {}` _without any further definition_
- `type: array` _without any further definition (e.g. items, additionalItems, etc.)_
- `item: {}`
- `schema: {}`
- `application/json: {}` _or any other media type_
- `paths: {}`
- `myPath: {}` _without any further definition (e.g. get, post, etc.)_
- `components.schemas: {}`

The use of these constructs means "send me anything you like, I don't care about the structure of the data, and I won't validate it". This is a risk for the consumer and the provider of the API, and thus is not allowed.

### No Content Constructs

The special case of `content: {}`:  
The use of `{}` with the `content` property means that there is no content at all. That is equivalent to not defining the content property at all, which is -technically- a valid case for parameters, headers, requestBodies and responses according to OpenAPI Specification.

But why would you use `content: {}` at all if you could simply drop it?

Even more, there is only one valid case for using `content: {}`, and that is when you want to explicitly state that there is no content in the response.

Using `content: {}` within `parameters` or `headers` is not only wrong, but also misleading, because it suggests that there is content, but it is not defined. And it means that the parameter or header has no content, no data, so why define the parameter/header at all?

Defining a `requestBody` with `content: {}` and using this within a HTTP method like `post`, `patch`, `put`, `delete`, etc. is simply wrong because the HTTP operation works on the content i.e. the payload of the request.

However, if you define the content property, you should also define the content, otherwise it is a risk for the consumer and the provider of the API, and thus is not allowed. So either do not define the content property at all, or define it with a valid media type and schema.

:::danger (collapsed) Bad Examples content: \{\}

```yaml showLineNumbers {5,9,11}
paths:
  /myPath:
    post:
      requestBody:
        content: {} # <-- this is a bad idea. See Comment above.
      responses:
        '201':
          description: Created
          content: # {} # <-- Uuh, well,...
            application/json: # {}  # <-- this is a bad idea. See Comment above.
              schema: # {} # <-- this is a bad idea. See Comment above.
```

:::

:::danger (collapsed) Bad Examples $.components.headers

```yaml showLineNumbers {5,9,14,20,23}
components:
  headers:
    MyDummyHeaderWithContent:
      description: 'Bla Blubb'
      content: {} # <-- this is a bad idea. See Comment above.
    MyOtherHeaderWithContent:
      description: 'Bla Blubb'
      content:
        application/json: {} # <-- this is not allowed
    AnotherHeaderWithContent:
      description: 'Bla Blubb'
      content:
        application/json:
          schema: {} # <-- this is not allowed
    YetAnotherHeaderWithContent:
      description: 'Bla Blubb'
      content:
        application/json:
          schema:
            type: object # <-- or all the other definitions like properties: {}, Any: {}, items: {}
    MyDummyHeaderWithSchema:
      description: 'Bla Blubb'
      schema: {} # <-- or all the other definitions like properties: {}, Any: {}, items: {}
```

:::

:::danger (collapsed) Bad Examples $.components.schemas

```yaml showLineNumbers {4,6,12,16,20,23,33,35,38,42,48}
components:
  schemas:
    Any:
      type: object # <-- this is not allowed

    UndefinedType: {} # <-- this is not allowed

    AnotherAny:
      type: object
      properties:
        any:
          type: object # <-- this is not allowed

    YetAnotherAny:
      type: object
      properties: {} # <-- this is not allowed

    MyEmptySchema:
      anyOf:
        - type: object # <-- this is not allowed
        - type: object
          properties:
            Any: {} # <-- this is not allowed
        - type: object
          properties:
            Any:
              type: object
              properties:
                Any:
                  type: object
                  properties:
                    Any:
                      type: object # <-- this is not allowed
        - type: array
          items: {} # <-- this is not allowed
        - type: array
          items:
            type: object # <-- this is not allowed
        - type: array
          items:
            type: object
            properties: {} # <-- this is not allowed
        - type: array
          items:
            type: object
            properties:
              Any:
                type: object # <-- this is not allowed
```

:::

### Empty Definition Constructs

The following constructs have the meaning of `whatever` - that is you could use any schema object or any path definition you like:

- `paths: {}`
- `myPath: {}`
- `components.schemas: {}`

:::danger (collapsed) More Bad Examples

```yaml showLineNumbers {4,6,12,16,20,23,33,35,38,42,48}
paths: {}

paths:
    /myPath: {}

components:
  schemas: {}
```

:::

### Empty Security Constructs

The use of `{}` with the `security` property means that there is no security at all. That is aquivalent to not defining the security property at all, which is -technically- a valid case for OpenAPI Specification but not in the context of TARDIS.

- `$.security: []`
- `$.security: [ {} ]`
- `$.path.<myPath>.<HTTP method>.security: []`
- `$.path.<myPath>.<HTTP method>.security: [ {} ]`
- `components.securitySchemes: {}`

An empty Security Requirement Object (`security: []` or `security: [{}]`) indicates **_anonymous access_** is supported which is definitely not allowed by PSA because it means there is `none` security.

## Assessment

The linter **MUST** report any definition or use of the `Any` type or of any other object declaring no specific type with severity ERROR.

## Exceptions

NONE

## Additional Information

:::note No schema with undefined type

As shown in the [Swagger 3 description](https://swagger.io/docs/specification/data-models/data-types/) - which is only an explanatory document on OpenAPI 3, not the actual specification - one can define a schema that does not specify any type, under a different name than `Any`; such constructs are also covered by this guideline and thus **MUST NOT** be used to circumvent this rule.

:::

### OpenAPI

OpenAPI specification allows the use of "`Any`" type (see e.g. sections "Free-Form Object" and "Any Type" of the [OpenAPI Guide](https://swagger.io/docs/specification/v3_0/data-models/data-types/), but since this is too unspecific, this type should be avoided. On the part of the consumer, this causes too much effort.

### TMF OpenAPI

In Version 4 of the TMF OpenAPIs, the `Any` type is still used in the Characteristic pattern to enable passing date in any format via the `value` attribute of CharacteristicValue (and its respective specialized variants). The actual data type that must be used is defined by the `valueType` attribute, so that the `Any` is in fact restricted to a more specific type.

In TMF OpenAPIs V5, polymorphism and an abstract object is used instead, to establish type-safe Characteristics. The use of properties with unspecified type is strongly discouraged.

[^1]: Please see PSA requirement ID: 3.02-12/9.0: "All Web Service requests and responses must be validated by the Web Service provider and consumers against a detailed specification."

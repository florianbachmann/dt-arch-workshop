Both RFCs address date-times but use different formats.

In OpenAPI Specification 2.0, 3.0.x, 3.1, properties using `format: date-time` are based on RFC3339, resulting in a format `1985-04-12T23:20:50.52Z` or `1996-12-19T16:39:57-08:00`.

In contrast, headers `Date`, `If-Modified-Since`, `Last-Modified`, and `Expires` specified in RFC9110 are defined based on the date-time format of RFC5322, resulting in a format `Tue, 15 Nov 1994 08:12:31 GMT`.

Therefore these headers **cannot** be validated by `format: date-time`!

To validate the format of the headers `Date`, `If-Modified-Since`, `Last-Modified`, and `Expires`, use the following Regular Expression as `pattern`:

`^(Mon|Tue|Wed|Thu|Fri|Sat|Sun), (0[1-9]|[1-2]\d|3[0-1]) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) ([1-9]\d{3}) ((0|1)\d|2[0-3]):([0-5]\d):([0-5]\d) GMT$`

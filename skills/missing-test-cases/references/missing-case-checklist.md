# Missing-case checklist

Go through every category. For each one, write the case IDs that cover it, or `N/A` with a reason. Skipping a category silently counts as missing it.

These are the cases that agents and people forget most often.

## 1. Values
- [ ] Empty, null, undefined, missing field, missing key
- [ ] Whitespace only; leading or trailing spaces
- [ ] Zero, negative, one, many
- [ ] Minimum and maximum, and one step beyond each (see BVA)
- [ ] Largest value the type can hold, and overflow
- [ ] `NaN`, `Infinity`, `-0`
- [ ] Decimal precision and rounding mode (half-up, half-even, truncation); floating-point error (`0.1 + 0.2`)
- [ ] Leading zeros, scientific notation, thousands separators, decimal comma
- [ ] Wrong type: a string where a number is expected, an array where an object is expected

## 2. Text
- [ ] Very long text; text at exactly the length limit, and one character over
- [ ] Unicode: accents and combining marks (`é` written as one code point or two), emoji, CJK, right-to-left scripts
- [ ] Upper and lower case, and case-insensitive matching
- [ ] Special characters: quotes, backslash, `%`, `_`, `<>`, `&`, newline, tab, NUL
- [ ] Injection: SQL, HTML/script (XSS), command, path traversal (`../`), CSV formula (`=1+1`), template syntax (`{{ }}`)
- [ ] Text that looks like another type: `"true"`, `"null"`, `"0"`, `"1e3"`

## 3. Collections
- [ ] Empty, one item, many items, very many items
- [ ] Duplicates
- [ ] Order: sorted, reverse-sorted, random; stable sorting of equal keys
- [ ] Nested or recursive structures; cycles
- [ ] Pagination: first page, last page, a partial last page, a page beyond the end, a page size of 0 or above the limit, items added or removed between pages

## 4. Files and uploads
- [ ] 0-byte file; a file exactly at the size limit and 1 byte over
- [ ] Extension or declared content type that does not match the real content (magic bytes)
- [ ] Truncated or corrupt file; a decompression bomb; a huge image resolution
- [ ] Metadata that leaks data (EXIF GPS location, author names)
- [ ] File names: length in bytes vs characters, unicode, spaces, `../`, reserved names (`CON`, `.htaccess`), duplicates
- [ ] No file, several files, the same file uploaded twice

## 5. Time and dates
- [ ] Time zones: the user's and the server's differ; UTC offset changes
- [ ] Daylight saving time: the missing hour and the repeated hour
- [ ] Midnight, end of day, end of month, end of year
- [ ] Leap years (Feb 29), 30- and 31-day months
- [ ] Expiry at exactly "now", one second before, one second after
- [ ] Dates in the past and the future; very old and very distant dates
- [ ] Clock skew between client and server; the device clock set wrong
- [ ] Date formats and the user's locale

## 6. Money and units
- [ ] Rounding at every step compared with rounding only at the end
- [ ] Currencies with 0 or 3 decimal places; currency conversion
- [ ] Zero amount, negative amount, refund larger than the payment
- [ ] Unit conversions and mixed units

## 7. State and lifecycle
- [ ] Every invalid event in every state
- [ ] Repeating the same action: double click, double submit, browser back then resubmit
- [ ] Resuming after an interruption: simulated app restart, session expired, network lost halfway through
- [ ] Acting on an entity that was deleted, archived, or changed by someone else (stale data)
- [ ] First use (empty state) compared with long use (lots of history)

## 8. Concurrency and ordering
- [ ] Two users, tabs or devices changing the same record
- [ ] Race conditions: check-then-act, the last remaining unit of stock
- [ ] Idempotency: the same request delivered twice
- [ ] Retries after a timeout when the first attempt actually succeeded
- [ ] Events that arrive out of order, are duplicated, or are lost

## 9. Dependencies and failure
- [ ] Each dependency: down, slow, times out, returns 4xx, returns 5xx, returns malformed data, returns an empty result
- [ ] Partial failure: step 2 of 3 fails. What is rolled back, and what is left behind?
- [ ] Offline, or flaky network
- [ ] Rate limits and quotas reached, at our end or at the provider's
- [ ] Simulated storage and memory errors or slow responses using fakes and a virtual clock

## 10. Security and access
- [ ] Not logged in; expired token; token for a different environment
- [ ] Each role, including a role with no permissions
- [ ] Another user's or another tenant's ID (IDOR)
- [ ] Brute-force attempts and rate limits
- [ ] Error messages that reveal information ("this email does not exist")
- [ ] Secrets or personal data in logs, URLs or analytics

## 11. Environment and platform
- [ ] Browsers, devices, OS versions, screen sizes, orientation, zoom
- [ ] A permission denied: camera, location, notifications, storage
- [ ] Low battery, power saving, app sent to the background
- [ ] Language, locale, text direction, translations missing or longer than the original
- [ ] Accessibility: keyboard only, screen reader labels, contrast, focus order

## 12. Volume and performance
- [ ] An empty database, 1 row, a realistic volume, 10 times the realistic volume
- [ ] Response time at the expected load and at peak load
- [ ] Large files and large payloads; slow uploads
- [ ] Memory and resource leaks over a long session

## 13. Configuration, versions and data migration
- [ ] Each feature flag on and off; a missing or invalid configuration value
- [ ] Existing data created by an older version
- [ ] An old client talking to a new server, and the reverse
- [ ] Upgrade, rollback, and the first run after install

## 14. Observability and user feedback
- [ ] Every failure shows the user a specific, actionable message
- [ ] Every failure is logged with enough context to debug, and without personal data
- [ ] Metrics and alerts fire when they should

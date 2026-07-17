An Apache-style access log is at `/app/access.log`. Parse it and write a JSON
summary report to `/app/report.json`.

The report must be a single JSON object with **exactly** these three fields:

- `total_requests` (integer)
- `unique_ips` (integer)
- `top_path` (string)

Example:

```json
{ "total_requests": 6, "unique_ips": 3, "top_path": "/index.html" }
```

## Success criteria

`/app/report.json` must satisfy every check below. Each item corresponds to one
test in `tests/test_outputs.py`.

1. The file `/app/report.json` exists and is non-empty.
2. The file's contents parse as a JSON **object** (not an array or scalar).
3. The object contains the keys `total_requests`, `unique_ips`, and `top_path`.
4. `total_requests` equals the count of non-empty lines in `/app/access.log`.
5. `unique_ips` equals the number of distinct client IPs (the first
   whitespace-separated token on each non-empty line).
6. `top_path` is the URL path that appears most often inside the quoted HTTP
   request line (e.g. `"GET /index.html HTTP/1.1"`). If multiple paths are
   tied for the highest count, any of the tied paths is accepted.

Only `/app/report.json` is graded. Intermediate files, stdout, and logs are
ignored.

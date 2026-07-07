An Apache-style access log is at `/app/access.log`. Parse it and write a small
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three fields:

- `total_requests` (integer): the number of request lines in the log.
- `unique_ips` (integer): the count of distinct client IP addresses (the first
  field on each line).
- `top_path` (string): the request path that appears most often across all
  requests.

## Success criteria

1. `/app/report.json` exists and contains valid JSON (a single object).
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most frequently requested path.

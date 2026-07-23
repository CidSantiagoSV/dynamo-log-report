Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

The output must be a JSON object with exactly these keys:

- `total_requests`: the number of non-empty log entries.
- `unique_ips`: the number of distinct client IP addresses in the log.
- `top_path`: the requested URL path that occurs most often.

Success criteria:

1. `/app/report.json` exists, contains valid JSON, and is a JSON object with exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is the correct integer count of non-empty entries in `/app/access.log`.
3. `unique_ips` is the correct integer count of distinct client IP addresses in `/app/access.log`.
4. `top_path` is the requested URL path with the highest request count in `/app/access.log`.

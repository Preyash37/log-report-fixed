Analyze the Apache-style access log at `/app/access.log` and create a JSON report at `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON value is an object with exactly these three keys:
   - `total_requests`: the number of non-empty request lines in `/app/access.log`.
   - `unique_ips`: the number of distinct client IP addresses in the first whitespace-delimited field of each non-empty line.
   - `top_path`: the request path that occurs most often inside the quoted HTTP request. Count paths across all HTTP methods. If paths are tied, choose the path whose first occurrence appears earliest in the log.
3. `total_requests` and `unique_ips` are JSON integers, and `top_path` is a JSON string.
4. Do not modify `/app/access.log`.

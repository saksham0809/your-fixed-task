Read the Apache-style access log located at `/app/access.log`.

Generate a JSON file named `report.json` in `/app`.

The JSON output must contain exactly these fields:

1. `total_requests` – total number of requests in the log.
2. `unique_ips` – number of unique client IP addresses.
3. `top_path` – the request path that appears most frequently.

Success criteria:

1. The output file is named `report.json`.
2. The output is valid JSON.
3. The values are computed from the provided log.
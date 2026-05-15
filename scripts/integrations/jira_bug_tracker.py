import requests, time
from requests.auth import HTTPBasicAuth
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

JQL = "project = DEV AND type = Bug AND priority = Blocker AND status != Closed"
url = "https://suaempresa.atlassian.net/rest/api/2/search"
auth = HTTPBasicAuth("email@empresa.com", "api_token_jira")

resp = requests.get(url, params={"jql": JQL, "maxResults": 1}, auth=auth)
bugs_criticos = resp.json().get("total", 0) if resp.status_code == 200 else 0

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.jira.blocker_bugs",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=bugs_criticos)]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))
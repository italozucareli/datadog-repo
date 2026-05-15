import requests, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

GITHUB_TOKEN = "seu_token_aqui"
ORG = "sua_organizacao"

headers = {"Authorization": f"token {GITHUB_TOKEN}", "Accept": "application/vnd.github.v3+json"}
resp = requests.get(f"https://api.github.com/orgs/{ORG}/actions/runners", headers=headers)

if resp.status_code == 200:
    runners = resp.json().get("runners", [])
    busy_count = sum(1 for r in runners if r['busy'])
    idle_count = len(runners) - busy_count

    with ApiClient(Configuration()) as api_client:
        api = MetricsApi(api_client)
        series = [
            MetricSeries(metric="custom.github.runners.busy", type=MetricIntakeType.GAUGE, points=[MetricPoint(timestamp=int(time.time()), value=busy_count)]),
            MetricSeries(metric="custom.github.runners.idle", type=MetricIntakeType.GAUGE, points=[MetricPoint(timestamp=int(time.time()), value=idle_count)])
        ]
        api.submit_metrics(body=MetricPayload(series=series))
        print("Métricas do GitHub Actions enviadas.")
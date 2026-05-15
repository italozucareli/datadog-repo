import subprocess, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

PREFIX = "192.168.1."
hosts_vivos = 0

# Ping simples e rápido do IP 1 ao 254
for i in range(1, 255):
    ip = f"{PREFIX}{i}"
    # Comando ping rápido (Linux: -c 1, Windows: -n 1)
    res = subprocess.call(['ping', '-c', '1', '-W', '1', ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if res == 0:
        hosts_vivos += 1

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.network.alive_hosts",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=hosts_vivos)],
        tags=[f"subnet:{PREFIX}0/24"]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))
    print(f"Rede varrida: {hosts_vivos} hosts ativos.")
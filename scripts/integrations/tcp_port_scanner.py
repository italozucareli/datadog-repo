import socket, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

IP_ALVO = "203.0.113.5"
PORTAS = [22, 3306, 27017] # SSH, MySQL, MongoDB

def is_open(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    return 1 if s.connect_ex((ip, port)) == 0 else 0

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = []
    for p in PORTAS:
        status = is_open(IP_ALVO, p)
        series.append(MetricSeries(
            metric="custom.security.port_exposed",
            type=MetricIntakeType.GAUGE,
            points=[MetricPoint(timestamp=int(time.time()), value=status)],
            tags=[f"ip:{IP_ALVO}", f"port:{p}"]
        ))
    api.submit_metrics(body=MetricPayload(series=series))
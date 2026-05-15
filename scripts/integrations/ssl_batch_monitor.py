import ssl, socket, datetime, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

DOMINIOS = ["cdo-fps—saemcr.app.us.cdo.cisco.com", "google.com", "github.com"]

def get_ssl_days(hostname):
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, 443), timeout=3) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                exp_date = datetime.datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
                return (exp_date - datetime.datetime.utcnow()).days
    except:
        return -1

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = []
    for dom in DOMINIOS:
        dias = get_ssl_days(dom)
        if dias >= 0:
            series.append(MetricSeries(
                metric="custom.security.ssl_days_left",
                type=MetricIntakeType.GAUGE,
                points=[MetricPoint(timestamp=int(time.time()), value=dias)],
                tags=[f"domain:{dom}"]
            ))
    api.submit_metrics(body=MetricPayload(series=series))
    print(f"Enviado status SSL de {len(series)} domínios.")
import ssl
import socket
import datetime
import time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

def get_ssl_expiry_days(hostname):
    """Calcula quantos dias faltam para o certificado SSL expirar."""
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, 443)) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                expiry_date = datetime.datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
                days_remaining = (expiry_date - datetime.datetime.utcnow()).days
                return days_remaining
    except Exception as e:
        print(f"Erro ao obter SSL de {hostname}: {e}")
        return 0

def send_ssl_metric(days, hostname):
    configuration = Configuration()
    with ApiClient(configuration) as api_client:
        api_instance = MetricsApi(api_client)
        series = MetricSeries(
            metric="custom.security.ssl_expiry_days",
            type=MetricIntakeType.GAUGE,
            points=[MetricPoint(timestamp=int(time.time()), value=days)],
            tags=[f"target_domain:{hostname}", "servico:seguranca"]
        )
        api_instance.submit_metrics(body=MetricPayload(series=[series]))

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    dias_restantes = get_ssl_expiry_days(alvo)
    send_ssl_metric(dias_restantes, alvo)
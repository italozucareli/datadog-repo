import time
import socket
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

def check_dns_resolution(domain):
    """Realiza o teste de resolução DNS e retorna o tempo em milissegundos."""
    start_time = time.time()
    try:
        # Tenta resolver o hostname para um IP
        socket.gethostbyname(domain)
        latency = (time.time() - start_time) * 1000
        return True, latency
    except socket.error as e:
        print(f"Erro na resolução DNS: {e}")
        return False, 0

def send_metric_to_datadog(latency, domain):
    """Envia a latência coletada para a API do Datadog."""
    configuration = Configuration()
    with ApiClient(configuration) as api_client:
        api_instance = MetricsApi(api_client)
        
        series = MetricSeries(
            metric="custom.dns.trace.latency",
            type=MetricIntakeType.GAUGE,
            points=[
                MetricPoint(
                    timestamp=int(time.time()),
                    value=latency,
                ),
            ],
            tags=[
                "servico:dns-trace",
                "ambiente:producao",
                f"target_domain:{domain}"
            ],
        )
        
        body = MetricPayload(series=[series])
        api_instance.submit_metrics(body=body)

if __name__ == "__main__":
    # Domínio alvo do nosso teste
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    
    sucesso, latencia_ms = check_dns_resolution(alvo)
    
    if sucesso:
        send_metric_to_datadog(latencia_ms, alvo)
        print(f"Métrica enviada com sucesso! Latência para {alvo}: {latencia_ms:.2f}ms")
    else:
        print("Falha no teste. Nenhuma métrica enviada.")
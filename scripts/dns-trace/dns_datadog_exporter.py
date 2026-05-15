import time
import dns.resolver
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

def measure_latency(domain):
    start = time.time()
    try:
        dns.resolver.resolve(domain, 'A')
        return (time.time() - start) * 1000
    except Exception:
        return -1 # -1 indica falha

def send_metric(latency, domain):
    configuration = Configuration()
    with ApiClient(configuration) as api_client:
        api_instance = MetricsApi(api_client)
        series = MetricSeries(
            metric="custom.dns.trace.response_time",
            type=MetricIntakeType.GAUGE,
            points=[MetricPoint(timestamp=int(time.time()), value=latency)],
            tags=[f"target:{domain}", "env:producao"]
        )
        api_instance.submit_metrics(body=MetricPayload(series=[series]))
        print(f"Métrica enviada: {latency:.2f}ms para {domain}")

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    print("Iniciando exportador DNS contínuo. Pressione Ctrl+C para parar.")
    
    try:
        while True:
            lat = measure_latency(alvo)
            if lat != -1:
                send_metric(lat, alvo)
            else:
                print("Falha na resolução. Métrica ignorada.")
            time.sleep(60) # Roda a cada 1 minuto
    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")
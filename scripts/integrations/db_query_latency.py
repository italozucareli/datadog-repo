import psycopg2, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

QUERY = "SELECT * FROM relatorios_pesados LIMIT 1000;"

try:
    conn = psycopg2.connect("dbname=analytics user=admin host=10.0.0.9")
    cur = conn.cursor()
    
    start = time.time()
    cur.execute(QUERY)
    cur.fetchall()
    latency_ms = (time.time() - start) * 1000
    
    with ApiClient(Configuration()) as api_client:
        api = MetricsApi(api_client)
        series = MetricSeries(
            metric="custom.db.query_latency_ms",
            type=MetricIntakeType.GAUGE,
            points=[MetricPoint(timestamp=int(time.time()), value=latency_ms)],
            tags=["query:relatorio_pesado"]
        )
        api.submit_metrics(body=MetricPayload(series=[series]))
except Exception as e:
    print(f"Falha ao executar query: {e}")
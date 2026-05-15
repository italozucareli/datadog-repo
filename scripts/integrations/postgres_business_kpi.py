import psycopg2, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

try:
    conn = psycopg2.connect("dbname=loja user=admin password=senha host=10.0.0.5")
    cur = conn.cursor()
    cur.execute("SELECT count(*) FROM pedidos WHERE status = 'pendente';")
    pedidos_pendentes = cur.fetchone()[0]
    cur.close()
    conn.close()

    with ApiClient(Configuration()) as api_client:
        api = MetricsApi(api_client)
        series = MetricSeries(
            metric="business.orders.pending",
            type=MetricIntakeType.GAUGE,
            points=[MetricPoint(timestamp=int(time.time()), value=pedidos_pendentes)],
            tags=["env:producao"]
        )
        api.submit_metrics(body=MetricPayload(series=[series]))
        print(f"Métrica de negócios enviada: {pedidos_pendentes} pendentes.")
except Exception as e:
    print(f"Erro no DB: {e}")
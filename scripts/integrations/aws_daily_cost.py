import boto3, datetime, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

client = boto3.client('ce', region_name='us-east-1')
hoje = datetime.date.today()
ontem = hoje - datetime.timedelta(days=1)

response = client.get_cost_and_usage(
    TimePeriod={'Start': ontem.strftime('%Y-%m-%d'), 'End': hoje.strftime('%Y-%m-%d')},
    Granularity='DAILY',
    Metrics=['UnblendedCost']
)

custo = float(response['ResultsByTime'][0]['Total']['UnblendedCost']['Amount'])

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.aws.daily_cost_usd",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=custo)],
    )
    api.submit_metrics(body=MetricPayload(series=[series]))
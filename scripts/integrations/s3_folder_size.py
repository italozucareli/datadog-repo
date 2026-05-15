import boto3, time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.metrics_api import MetricsApi
from datadog_api_client.v2.models import MetricIntakeType, MetricPayload, MetricPoint, MetricSeries

s3 = boto3.resource('s3')
bucket_name = "meu-bucket-de-backups"
bucket = s3.Bucket(bucket_name)

total_size_bytes = sum(obj.size for obj in bucket.objects.all())
total_size_gb = total_size_bytes / (1024 ** 3)

with ApiClient(Configuration()) as api_client:
    api = MetricsApi(api_client)
    series = MetricSeries(
        metric="custom.s3.bucket_size_gb",
        type=MetricIntakeType.GAUGE,
        points=[MetricPoint(timestamp=int(time.time()), value=total_size_gb)],
        tags=[f"bucket:{bucket_name}"]
    )
    api.submit_metrics(body=MetricPayload(series=[series]))
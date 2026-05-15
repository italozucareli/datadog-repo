import time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.events_api import EventsApi
from datadog_api_client.v1.models import EventCreateRequest

body = EventCreateRequest(
    title="🚀 Deploy Concluído: API Principal",
    text="A versão v1.2.4 foi implantada com sucesso no ambiente de produção.",
    tags=["env:producao", "service:api-principal"],
    alert_type="success",
    source_type_name="github_actions"
)

with ApiClient(Configuration()) as api_client:
    api = EventsApi(api_client)
    api.create_event(body=body)
    print("Evento de deploy enviado para o painel de eventos.")
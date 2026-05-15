import time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.downtimes_api import DowntimesApi
from datadog_api_client.v1.models import Downtime

def schedule_downtime():
    """Agenda um período de silenciamento de alertas (Downtime) para manutenções."""
    configuration = Configuration()
    
    # Define o início para agora e fim para daqui a 2 horas (7200 segundos)
    start_time = int(time.time())
    end_time = start_time + 7200

    body = Downtime(
        message="Janela de manutenção programada. Alertas silenciados via automação.",
        start=start_time,
        end=end_time,
        timezone="America/Sao_Paulo",
        scope=[
            "env:producao",       # Silencia tudo que for produção
            "servico:dns-trace"   # Específico para o serviço de DNS
        ],
    )

    with ApiClient(configuration) as api_client:
        api_instance = DowntimesApi(api_client)
        try:
            response = api_instance.create_downtime(body=body)
            print(f"Downtime criado com sucesso! ID: {response.id}")
        except Exception as e:
            print(f"Erro ao agendar downtime: {e}")

if __name__ == "__main__":
    schedule_downtime()
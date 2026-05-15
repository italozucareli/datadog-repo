import time
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.hosts_api import HostsApi
from datadog_api_client.v1.models import HostMuteSettings

# Lista de hosts que serão silenciados
HOSTS_MANUTENCAO = ["webserver-01", "db-principal", "dns-relay-02"]

def mute_hosts():
    with ApiClient(Configuration()) as api_client:
        api = HostsApi(api_client)
        
        # Define o fim do silenciamento para daqui a 3 horas
        end_time = int(time.time()) + (3 * 3600)
        body = HostMuteSettings(
            end=end_time,
            message="Silenciado via automação para patching do SO.",
            override=False
        )

        for hostname in HOSTS_MANUTENCAO:
            try:
                api.mute_host(host_name=hostname, body=body)
                print(f"Host '{hostname}' silenciado com sucesso até {end_time}.")
            except Exception as e:
                print(f"Falha ao silenciar o host {hostname}: {e}")

if __name__ == "__main__":
    mute_hosts()
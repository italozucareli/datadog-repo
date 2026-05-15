import datetime
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.downtimes_api import DowntimesApi

def audit_downtimes():
    with ApiClient(Configuration()) as api_client:
        api = DowntimesApi(api_client)
        
        downtimes = api.list_downtimes()
        ativos_infinitos = []

        for dt in downtimes:
            if dt.active and dt.end is None:
                ativos_infinitos.append(dt)

        print(f"🚨 Atenção! Encontrados {len(ativos_infinitos)} downtimes sem data de expiração:")
        for dt in ativos_infinitos:
            criador = dt.creator_email if dt.creator_email else "Desconhecido"
            escopo = ", ".join(dt.scope)
            print(f"- ID: {dt.id} | Criado por: {criador} | Escopo: {escopo}")

if __name__ == "__main__":
    audit_downtimes()
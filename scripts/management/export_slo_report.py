from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.service_level_objectives_api import ServiceLevelObjectivesApi

def generate_slo_report():
    with ApiClient(Configuration()) as api_client:
        api = ServiceLevelObjectivesApi(api_client)
        
        slos = api.list_slos().data
        print(f"--- Relatório de SLOs ({len(slos)} encontrados) ---")
        
        for slo in slos:
            print(f"\nNome: {slo.name}")
            print(f"Tipo: {slo.type}")
            print(f"Descrição: {slo.description}")
            for threshold in slo.thresholds:
                print(f" - Meta ({threshold.timeframe}): {threshold.target}%")
                
if __name__ == "__main__":
    generate_slo_report()
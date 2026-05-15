import os
import json
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.dashboards_api import DashboardsApi

BACKUP_DIR = "IaC/dashboards_backup"

def backup_all_dashboards():
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)

    with ApiClient(Configuration()) as api_client:
        api = DashboardsApi(api_client)
        try:
            # Lista o resumo de todos os dashboards
            dashboards = api.list_dashboards().dashboards
            print(f"Encontrados {len(dashboards)} dashboards. Iniciando backup...")

            for dash in dashboards:
                # Busca a definição completa de cada dashboard
                dash_detail = api.get_dashboard(dash.id)
                file_path = os.path.join(BACKUP_DIR, f"{dash.id}_{dash_detail.title.replace(' ', '_')}.json")
                
                with open(file_path, "w", encoding="utf-8") as f:
                    # Converte o objeto do modelo para dicionário antes de salvar
                    json.dump(dash_detail.to_dict(), f, indent=2)
                print(f"✅ Backup salvo: {dash_detail.title}")
                
        except Exception as e:
            print(f"Erro ao realizar backup: {e}")

if __name__ == "__main__":
    backup_all_dashboards()
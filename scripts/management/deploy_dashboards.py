import os
import json
from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.dashboards_api import DashboardsApi
from datadog_api_client.v1.models import Dashboard

def deploy_dashboards():
    """Lê os arquivos JSON locais e faz o deploy dos Dashboards no Datadog."""
    # A configuração puxa automaticamente as variáveis de ambiente DD_API_KEY e DD_APP_KEY
    configuration = Configuration()
    dash_dir = "IaC/dashboards"
    
    with ApiClient(configuration) as api_client:
        api_instance = DashboardsApi(api_client)
        
        # Verifica se o diretório existe
        if not os.path.exists(dash_dir):
            print(f"Diretório {dash_dir} não encontrado.")
            return

        # Itera sobre todos os arquivos JSON na pasta
        for filename in os.listdir(dash_dir):
            if filename.endswith(".json"):
                filepath = os.path.join(dash_dir, filename)
                
                with open(filepath, "r", encoding="utf-8") as f:
                    try:
                        dash_data = json.load(f)
                        # Remove chaves que não são aceitas no payload de criação
                        dash_data.pop("id", None) 
                        
                        # Converte o dicionário JSON para o objeto esperado pela API
                        body = Dashboard(**dash_data)
                        
                        # Dispara a requisição de criação
                        response = api_instance.create_dashboard(body=body)
                        print(f"✅ Sucesso: Dashboard '{dash_data.get('title')}' implantado. ID: {response.id}")
                        
                    except Exception as e:
                        print(f"❌ Erro ao fazer o deploy do dashboard {filename}: {e}")

if __name__ == "__main__":
    deploy_dashboards()
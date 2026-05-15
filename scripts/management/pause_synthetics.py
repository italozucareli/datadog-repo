from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.synthetics_api import SyntheticsApi
from datadog_api_client.v1.models import SyntheticsUpdateTestPauseStatusPayload

TAG_ALVO = "servico:dns-trace"
STATUS = "paused" # Use "live" para retomar os testes

def change_synthetics_status():
    with ApiClient(Configuration()) as api_client:
        api = SyntheticsApi(api_client)
        
        # Busca todos os testes
        tests = api.list_tests().tests
        tests_afetados = 0
        
        for test in tests:
            if TAG_ALVO in test.tags:
                body = SyntheticsUpdateTestPauseStatusPayload(new_status=STATUS)
                api.update_test_pause_status(public_id=test.public_id, body=body)
                print(f"Status do teste '{test.name}' alterado para: {STATUS}")
                tests_afetados += 1
                
        print(f"Total de testes afetados: {tests_afetados}")

if __name__ == "__main__":
    change_synthetics_status()
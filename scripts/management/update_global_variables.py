from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v1.api.synthetics_api import SyntheticsApi
from datadog_api_client.v1.models import SyntheticsGlobalVariableValue

# ID da variável global no Datadog (pode ser visto na URL ao editar a variável)
VARIABLE_ID = "abc-123-def"
# O novo token de autenticação gerado pelo seu sistema de segurança
NOVO_TOKEN_SECRETO = "Bearer xyz987tokenSeguro"

def update_global_variable():
    with ApiClient(Configuration()) as api_client:
        api = SyntheticsApi(api_client)
        
        try:
            # Primeiro, buscamos a variável existente para não sobrescrever o nome/tags
            var_atual = api.get_global_variable(variable_id=VARIABLE_ID)
            
            # Atualiza apenas o campo 'value'
            var_atual.value = SyntheticsGlobalVariableValue(
                secure=True, 
                value=NOVO_TOKEN_SECRETO
            )
            
            # Submete a alteração
            api.edit_global_variable(variable_id=VARIABLE_ID, body=var_atual)
            print("Variável Global atualizada com sucesso. Testes sintéticos usarão o novo token.")
            
        except Exception as e:
            print(f"Falha ao atualizar variável global: {e}")

if __name__ == "__main__":
    update_global_variable()
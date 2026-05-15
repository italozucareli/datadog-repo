from datadog_api_client import ApiClient, Configuration
from datadog_api_client.v2.api.users_api import UsersApi
from datadog_api_client.v2.models import UserCreateRequest, UserCreateData, UserCreateAttributes

# E-mails dos novos membros da equipe
NOVOS_USUARIOS = [
    "analista1@suaempresa.com",
    "engenheiro2@suaempresa.com"
]

def invite_users():
    with ApiClient(Configuration()) as api_client:
        api = UsersApi(api_client)
        
        for email in NOVOS_USUARIOS:
            body = UserCreateRequest(
                data=UserCreateData(
                    type="users",
                    attributes=UserCreateAttributes(
                        email=email,
                        title="Engenharia e Operações"
                    )
                )
            )
            try:
                api.create_user(body=body)
                print(f"Convite enviado com sucesso para: {email}")
            except Exception as e:
                print(f"Erro ao convidar {email}: {e}")

if __name__ == "__main__":
    invite_users()
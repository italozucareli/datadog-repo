import dns.resolver

def check_mx(domain):
    root_domain = ".".join(domain.split('.')[-2:])
    print(f"Buscando MX para: {root_domain}")
    try:
        answers = dns.resolver.resolve(root_domain, 'MX')
        # Ordena pela prioridade (preference)
        records = sorted(answers, key=lambda x: x.preference)
        
        for rdata in records:
            print(f"[Prioridade {rdata.preference}] Servidor: {rdata.exchange.to_text()}")
    except Exception as e:
        print(f"Nenhum registro MX encontrado ou erro: {e}")

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    check_mx(alvo)
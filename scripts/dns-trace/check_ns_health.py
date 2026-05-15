import dns.resolver

def check_ns_servers(domain):
    # Pega o domínio raiz (ex: removendo os subdomínios)
    root_domain = ".".join(domain.split('.')[-2:])
    print(f"Verificando Nameservers de: {root_domain}")
    
    try:
        ns_answers = dns.resolver.resolve(root_domain, 'NS')
        for ns in ns_answers:
            ns_target = ns.target.to_text()
            print(f"Testando NS: {ns_target}")
            
            # Testa a resolução usando especificamente este NS
            try:
                ns_ip = dns.resolver.resolve(ns_target, 'A')[0].address
                custom_resolver = dns.resolver.Resolver()
                custom_resolver.nameservers = [ns_ip]
                custom_resolver.resolve(domain, 'A')
                print(f" -> {ns_target} (IP: {ns_ip}) está RESPONDENDO.")
            except Exception as e:
                print(f" -> {ns_target} FALHOU ao resolver {domain}: {e}")
    except Exception as e:
        print(f"Erro ao buscar NS: {e}")

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    check_ns_servers(alvo)
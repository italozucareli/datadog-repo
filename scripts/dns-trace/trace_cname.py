import dns.resolver

def trace_cname(domain):
    print(f"Iniciando trace de CNAME para: {domain}")
    current_domain = domain
    
    while True:
        try:
            answers = dns.resolver.resolve(current_domain, 'CNAME')
            for rdata in answers:
                target = rdata.target.to_text()
                print(f"[CNAME] {current_domain} -> {target}")
                current_domain = target
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
            try:
                # Chegou ao fim da cadeia, tenta buscar o IP (Record A)
                a_records = dns.resolver.resolve(current_domain, 'A')
                for rdata in a_records:
                    print(f"[A RECORD] {current_domain} -> {rdata.address}")
                break
            except Exception as e:
                print(f"Fim da cadeia sem IP resolvido: {e}")
                break

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    trace_cname(alvo)
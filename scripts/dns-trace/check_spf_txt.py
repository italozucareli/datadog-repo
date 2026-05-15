import dns.resolver

def validate_txt_records(domain):
    print(f"Buscando registros TXT para: {domain}")
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        for rdata in answers:
            # Junta as strings do registro TXT
            txt_string = "".join([s.decode() for s in rdata.strings])
            print(f"[TXT Encontrado]: {txt_string}")
            if "v=spf1" in txt_string:
                print(" -> Registro SPF válido detectado.")
    except Exception as e:
        print(f"Erro ao buscar TXT: {e}")

if __name__ == "__main__":
    alvo = "cisco.com" # Exemplo de domínio base
    validate_txt_records(alvo)
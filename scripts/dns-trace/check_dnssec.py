import dns.resolver

def check_dnssec(domain):
    print(f"Verificando assinaturas DNSSEC (RRSIG/DNSKEY) para: {domain}")
    try:
        # Solicita registros com a flag de segurança
        request = dns.message.make_query(domain, dns.rdatatype.A, want_dnssec=True)
        response = dns.query.udp(request, '8.8.8.8', timeout=3)
        
        if response.rcode() == dns.rcode.NOERROR:
            # Verifica se a resposta contém assinaturas
            has_sig = any(answer.rdtype == dns.rdatatype.RRSIG for answer in response.answer)
            if has_sig:
                print("✅ DNSSEC está ATIVO e os registros estão assinados.")
            else:
                print("⚠️ Domínio resolvido, mas NÃO possui assinaturas DNSSEC (RRSIG).")
        else:
            print("Falha na requisição DNS.")
            
    except Exception as e:
        print(f"Erro na verificação DNSSEC: {e}")

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    check_dnssec(alvo)
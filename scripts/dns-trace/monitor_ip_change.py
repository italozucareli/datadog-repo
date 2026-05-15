import dns.resolver
import os

CACHE_FILE = "last_known_ip.txt"

def check_ip_change(domain):
    try:
        current_ip = dns.resolver.resolve(domain, 'A')[0].address
        
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, "r") as f:
                last_ip = f.read().strip()
                
            if current_ip != last_ip:
                print(f"🚨 ALERTA: O IP de {domain} mudou!")
                print(f"Antigo: {last_ip} | Novo: {current_ip}")
                # Aqui entraria o envio de métrica ou evento pro Datadog
            else:
                print(f"✅ IP inalterado: {current_ip}")
                
        # Atualiza o cache
        with open(CACHE_FILE, "w") as f:
            f.write(current_ip)
            
    except Exception as e:
        print(f"Falha na resolução: {e}")

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    check_ip_change(alvo)
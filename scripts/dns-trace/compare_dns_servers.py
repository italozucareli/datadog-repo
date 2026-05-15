import dns.resolver
import time

def check_server_latency(domain, server_ip, server_name):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [server_ip]
    
    start = time.time()
    try:
        resolver.resolve(domain, 'A')
        latency = (time.time() - start) * 1000
        print(f"[{server_name}] Latência: {latency:.2f} ms")
        return latency
    except Exception as e:
        print(f"[{server_name}] Falha: {e}")
        return None

if __name__ == "__main__":
    alvo = "cdo-fps—saemcr.app.us.cdo.cisco.com"
    servers = {
        "Google": "8.8.8.8",
        "Cloudflare": "1.1.1.1",
        "Quad9": "9.9.9.9",
        "OpenDNS": "208.67.222.222"
    }
    
    for name, ip in servers.items():
        check_server_latency(alvo, ip, name)
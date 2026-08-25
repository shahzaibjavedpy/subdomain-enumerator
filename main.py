import requests

def enumerate_subdomains(domain, wordlist):
    print(f"\n[*] Scanning target domain: {domain}\n")
    
    for sub in wordlist:
        url = f"http://{sub}.{domain}"
        
        try:
            response = requests.get(url, timeout=2)
            if response.status_code:
                print(f"[+] Discovered Subdomain: {url} (Status: {response.status_code})")
                
        except requests.ConnectionError:
            pass
        except requests.Timeout:
            pass

if __name__ == "__main__":
    target_domain = input("Enter target domain (e.g., example.com): ").strip()
    common_subdomains = ["admin", "test", "api", "login", "mail", "dev", "shop", "portal", "dashboard"]
    enumerate_subdomains(target_domain, common_subdomains)
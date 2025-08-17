## 1. Foundation: Python Basics for Recon
# import requests

# try:
#     response = requests.get('https://quickyearning.com')

#     print(response.text)
#     print(response.status_code)
# except Exception as e:
#     print("Error: ",e)

## 2. Networking & DNS Recon
## DNS Lookup
# import dns.resolver as drs

# domain = "quickyearning.com"
# result = drs.resolve(domain, 'A')
# for ip in result:
#     print(f"{domain} has IP: {ip}")

## WHOIS
# import whois

# domain = "quickyearning.com"
# w = whois.whois(domain)
# print(f"Domain: {w}")

## 3. Web Recon & Crawling
# Useful for:
#     -Discovering hidden endpoints
#     -Extracting email addresses
#     -Mapping site structure 
    
# Tools & Libraries:
#     -requests + BeautifulSoup for HTML parsing
#     -re for regex extraction

# Example: Extract Emails

# import re
# import requests

# url = "https://quickyearning.com"
# html = requests.get(url).text

# emails = re.findall(r"[A-Za-z0-9._%+-]+\.[A-Za-z]{2,}", html)
# print(set(emails))

## 4. Subdomain Enumeration

# Find extra attack surfaces.

# Example: Bruteforce Subdomains

import requests
domain = "example.com"
# List of common subdomains to check
subdomains = ["test","mail","dev","staging"]

for subdomain in subdomains:
    url = f"http://{subdomain}.{domain}"
    try:
        r = requests.get(url, timeout=2)
        if r.status_code < 400:
            print("[+] Found subdomain:", url)
    except requests.RequestException:
        pass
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

# import requests
# domain = "example.com"
# # List of common subdomains to check
# subdomains = ["test","mail","dev","staging"]

# for subdomain in subdomains:
#     url = f"http://{subdomain}.{domain}"
#     try:
#         r = requests.get(url, timeout=2)
#         if r.status_code < 400:
#             print("[+] Found subdomain:", url)
#     except requests.RequestException:
#         pass

# 5. API Recon

# Many services have APIs you can query for intelligence:

# Shodan API – Find devices, open ports

# Hunter.io API – Find emails

# Censys API – Search internet assets

# Example: Shodan Query
# import shodan

# API_KEY = os.getenv("SHODAN_API_KEY")
# shodan_client = shodan.Shodan(API_KEY)

# results = shodan_client.search('apache')
# for service in results['matches'][:5]: 
#     print(service['ip_str'], service.get(
#         'org',
#         'n/a'
#     ))

# 6. Automating OSINT

# You can integrate:

# Google Search scraping (using googlesearch-python)

# Social media scraping (snscrape)

# Public breach DBs (like HaveIBeenPwned API)

# 7. Putting It Together – Mini Recon Tool

# Here’s a basic skeleton:

import requests
import dns.resolver
import re

def get_dns(domain):
    try:
        result = dns.resolver.resolve(domain, 'A')
        return [str(ip) for ip in result]
    except:
        return []

def get_emails(url):
    try:
        html = requests.get(url, timeout=5).text
        return re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", html)
    except:
        return []

if __name__ == "__main__":
    target = "google.com"
    print("[*] DNS:", get_dns(target))
    print("[*] Emails:", get_emails(f"http://{target}"))

# 8. Ethics & Safety

# ⚠ Only run recon on:

# Targets you own

# Targets you have written permission to test

# Public data gathering (OSINT)

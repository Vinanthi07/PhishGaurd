from urllib.parse import urlparse

# Ask the user for a URL
url = input("Enter a complete URL (e.g., https://amazon.com): ").strip()
 # Parse the URL
parsed = urlparse(url)
# Check if the URL starts with http:// or https://
if parsed.scheme == "https":
    print("[SAFE] HTTPS detected")
    
else:
    print("[WARNING] HTTP detected")
if not url.startswith(("http://", "https://")):
    print("Error: Please enter a complete URL including http:// or https://")
else:
    print("\nURL Analysis")
    print("-" * 20)
    print("Scheme :", parsed.scheme)
    print("Domain :", parsed.netloc)
    print("Path   :", parsed.path)
suspicious_keywords = [
    "login",
    "verify",
    "password",
    "update",
    "secure",
    "account"
]  
for word in suspicious_keywords:
    if word in url:
        print("Suspicious keyword found: ",word)
risk_score=0
if parsed.scheme == "http":
    risk_score+=20
for word in suspicious_keywords:
    if word in url:
        risk_score+=10
print(risk_score)
if risk_score <= 10:
    print("LOW RISK")
elif risk_score <= 30:
    print("MEDIUM RISK")
else:
    print("HIGH RISK")   
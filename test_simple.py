# Quick test without MongoDB
import sys
sys.path.insert(0, '.')

# Import only the function we need, avoiding MongoDB
from url_detector import suggest_real_url, detect_homograph_attack, LEGITIMATE_URLS

# Test various fake URLs
test_urls = [
    'sb1.com/login',
    'paypa1-verify.com',
    'sbi-verify.xyz',
    'hdfc-bank.top',
    'icici-login.com',
    'amazon-orders.net',
]

print('Testing suggest_real_url function:')
print('=' * 60)
for url in test_urls:
    result = suggest_real_url('http://' + url)
    homograph = detect_homograph_attack('http://' + url)
    
    print(f'Fake URL: {url}')
    print(f'  Homograph findings: {homograph.get("findings", [])}')
    if result:
        print(f'  -> Real URL: {result["brand"]} - {result["real_url"]}')
    else:
        print(f'  -> No suggestion found')
    print()

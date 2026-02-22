import sys
sys.path.insert(0, '.')

# Import the function directly without MongoDB
from url_detector import suggest_real_url, LEGITIMATE_URLS

# Test various fake URLs directly
test_urls = [
    'sb1.com/login',
    'paypa1-verify.com',
    'fake-ldbi.com',
    'arnazon.com',
    'sbi-verify.xyz',
    'hdfc-bank.top',
    'icici-login.com',
    'amazon-orders.net',
    'paytm-offer.xyz',
    'flipkart-deals.xyz',
    'instagram-verify.net',
    'gst-portal.xyz',
]

print('Testing enhanced suggest_real_url function:')
print('=' * 60)
for url in test_urls:
    result = suggest_real_url('http://' + url)
    if result:
        print(f'Fake: {url}')
        print(f'  -> Real: {result["brand"]} -> {result["real_url"]}')
    else:
        print(f'Fake: {url}')
        print(f'  -> No suggestion found')
    print()

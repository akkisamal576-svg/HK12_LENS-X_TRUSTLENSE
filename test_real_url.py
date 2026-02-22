import url_detector

# Test various fake URLs
test_urls = [
    'http://sb1.com/login',
    'http://paypa1-verify.com',
    'http://fake-ldbi.com',
    'http://arnazon.com',
    'http://sbi-verify.xyz',
    'http://hdfc-bank.top',
    'http://icici-login.com',
    'http://amazon-orders.net',
    'http://paytm-offer.xyz',
]

print('Testing enhanced suggest_real_url function:')
print('=' * 60)
for url in test_urls:
    result = url_detector.detect_url(url)
    if result['real_url']:
        print(f'URL: {url}')
        print(f'  -> Real URL: {result["real_url"]}')
        print()

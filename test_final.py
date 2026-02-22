import url_detector

# Test various fake URLs and check if they return reasons and real URL
test_urls = [
    'http://sb1.com/login',
    'http://paypa1-verify.com',
    'http://sbi-verify.xyz',
    'http://hdfc-bank.top',
]

print('Testing URL Detection with reasons and real URL:')
print('=' * 60)
for url in test_urls:
    result = url_detector.detect_url(url)
    print(f'URL: {url}')
    if result['is_scam']:
        print('  Result: SCAM')
    else:
        print('  Result: SAFE')
    print(f'  Reasons: {result["explanations"]["en"]["reasons"]}')
    if result['real_url']:
        print(f'  Real URL: {result["real_url"]}')
    print()

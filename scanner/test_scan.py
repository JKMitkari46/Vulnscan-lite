from scanner.headers import check_headers
from scanner.ssl_check import check_ssl
from scanner.cms_detector import detect_cms
from scanner.main import run_scan

result = run_scan("https://example.com")

import json
print(json.dumps(result, indent=4))
print(detect_cms("https://wordpress.com"))

print(check_ssl("example.com"))

print(check_headers("https://example.com"))

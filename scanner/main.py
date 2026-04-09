from urllib.parse import urlparse
from scanner.headers import check_headers
from scanner.ssl_check import check_ssl
from scanner.cms_detector import detect_cms

def extract_domain(url):
    parsed = urlparse(url)
    return parsed.netloc if parsed.netloc else parsed.path

def run_scan(url):
    domain = extract_domain(url)

    header_result = check_headers(url)
    ssl_result = check_ssl(domain)
    cms_result = detect_cms(url)

    return {
        "url": url,
        "headers": header_result,
        "ssl": ssl_result,
        "cms": cms_result
    }
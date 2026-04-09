import requests

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security"
]

def check_headers(url):
    try:
        response = requests.get(url, timeout=10)

        headers = response.headers
        results = {}
        score = 0

        for header in SECURITY_HEADERS:
            if header in headers:
                results[header] = "Present"
                score += 10
            else:
                results[header] = "Missing"
                score -= 10

        return {
            "status": "success",
            "data": results,
            "score": score
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "message": str(e)
        }
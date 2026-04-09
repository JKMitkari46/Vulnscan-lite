import requests
from bs4 import BeautifulSoup

def detect_cms(url):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # Meta tag detection
        meta = soup.find("meta", attrs={"name": "generator"})
        if meta:
            return {
                "status": "success",
                "cms": meta.get("content")
            }

        # Pattern detection
        html = response.text.lower()

        if "wp-content" in html:
            return {"status": "success", "cms": "WordPress (suspected)"}

        if "drupal" in html:
            return {"status": "success", "cms": "Drupal (suspected)"}

        return {"status": "success", "cms": "Unknown"}

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
import ssl
import socket
from datetime import datetime

def check_ssl(domain):
    context = ssl.create_default_context()

    try:
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                
                cert = ssock.getpeercert()

                expiry_date = datetime.strptime(
                    cert['notAfter'], "%b %d %H:%M:%S %Y %Z"
                )

                is_valid = expiry_date > datetime.utcnow()

                return {
                    "status": "success",
                    "valid": is_valid,
                    "expires_on": expiry_date.strftime("%Y-%m-%d"),
                    "issuer": cert.get("issuer")
                }

    except Exception as e:
        return {
            "status": "error",
            "valid": False,
            "message": str(e)
        }
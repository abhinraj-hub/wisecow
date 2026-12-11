import sys
import ssl
import urllib.request
import urllib.error

url = "http://localhost:4499"
if len(sys.argv) > 1:
    url = sys.argv[1]

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

try:
    r = urllib.request.urlopen(url, timeout=5, context=ctx)
    code = r.getcode()
except urllib.error.HTTPError as e:
    code = e.code
except Exception:
    print(url, "is DOWN (no response)")
    sys.exit(1)

if code >= 200 and code < 400:
    print(url, "is UP, status code", code)
else:
    print(url, "is DOWN, status code", code)
    sys.exit(1)
"""Generate a small amount of local demo traffic, including expected errors."""
import time
from urllib.request import urlopen
from urllib.error import HTTPError
for i in range(60):
    path = ['/products', '/products/1', '/products/999', '/demo/error', '/health'][i % 5]
    try:
        with urlopen('http://127.0.0.1:8000' + path, timeout=3) as response:
            print(response.status, path)
    except HTTPError as e:
        print(e.code, path)
        e.close()
    time.sleep(1)

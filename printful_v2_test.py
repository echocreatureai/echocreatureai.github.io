#!/usr/bin/env python3
"""Test Printful API v2-beta endpoints"""
import json
import os
import urllib.request
import urllib.error

# Load token
with open(os.path.expanduser("~/.printful/token"), "r") as f:
    token = f.read().strip()

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
    "X-PF-Language": "en_US"  # Force English responses
}

# Try v2-beta endpoints
v2_endpoints = [
    {"method": "GET", "url": "https://api.printful.com/v2-beta/users/me"},
    {"method": "GET", "url": "https://api.printful.com/v2-beta/products"},
    {"method": "GET", "url": "https://api.printful.com/v2-beta/products/71"},  # Known product ID
]

print("Testing Printful API v2-beta endpoints:\n")
for endpoint in v2_endpoints:
    url = endpoint['url']
    method = endpoint['method']
    
    print(f"[{method}] {url}")
    
    try:
        req = urllib.request.Request(url)
        for key, value in headers.items():
            req.add_header(key, value)
        
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode())
            print(f"     ✅ Status: {response.status}")
            if isinstance(data, dict):
                print(f"     Result keys: {list(data.keys())[:5]}")
                print(f"     Preview: {json.dumps(data)[:300]}...")
            elif isinstance(data, list):
                print(f"     Items count: {len(data)}")
                if len(data) > 0:
                    print(f"     First item keys: {list(data[0].keys())[:5] if isinstance(data[0], dict) else 'N/A'}")
        
    except urllib.error.HTTPError as e:
        error_data = json.loads(e.read().decode()) if e.fp else {"error": str(e)}
        print(f"     ❌ Error {e.code}: {json.dumps(error_data, indent=2)[:500]}")
    except Exception as e:
        print(f"     ❌ Exception: {str(e)}")
    print()

print("\nDone.\n")

#!/usr/bin/env python3
"""Test various Printful API endpoints"""
import json
import os

# Load token
with open(os.path.expanduser("~/.printful/token"), "r") as f:
    token = f.read().strip()

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

endpoints_to_test = [
    # List products for a store (this was returning 404)
    {"method": "GET", "url": "https://api.printful.com/v1/stores/19144398/products"},
    
    # Get store info
    {"method": "GET", "url": "https://api.printful.com/v1/stores/19144398"},
    
    # Create a product (maybe we need to create one first)
    {"method": "POST", "url": "https://api.printful.com/v1/stores/19144398/products", 
     "body": {"name": "Test Product", "sku": "TEST-001"}},
    
    # List available product templates (not tied to a specific store)
    {"method": "GET", "url": "https://api.printful.com/v1/products"},
    
    # Get my user info to check account status
    {"method": "GET", "url": "https://api.printful.com/v1/user"},
]

print("Testing Printful API endpoints:\n")
for i, endpoint in enumerate(endpoints_to_test, 1):
    print(f"[{i}] {endpoint['method']} {endpoint['url']}")
    if endpoint.get('body'):
        print(f"     Body: {json.dumps(endpoint['body'], indent=8)}")
    
import urllib.request
import urllib.error

for i, endpoint in enumerate(endpoints_to_test, 1):
    url = endpoint['url']
    method = endpoint['method']
    body = endpoint.get('body')
    
    try:
        if method == "GET":
            req = urllib.request.Request(url)
            req.add_header("Authorization", f"Bearer {token}")
            with urllib.request.urlopen(req, timeout=30) as response:
                data = json.loads(response.read().decode())
                print(f"     ✅ Response status: {response.status}")
                print(f"     Response preview: {json.dumps(data)[:500]}...")
        elif method == "POST":
            if body:
                data = json.dumps(body).encode()
                req = urllib.request.Request(url, data=data)
                req.add_header("Authorization", f"Bearer {token}")
                req.add_header("Content-Type", "application/json")
                with urllib.request.urlopen(req, timeout=30) as response:
                    result = json.loads(response.read().decode())
                    print(f"     ✅ Response status: {response.status}")
                    print(f"     Created ID: {result.get('id', 'N/A')}")
            else:
                print(f"     ⚠️ No body provided for POST")
        
    except urllib.error.HTTPError as e:
        error_data = json.loads(e.read().decode()) if e.fp else {"error": str(e)}
        print(f"     ❌ Error {e.code}: {error_data}")
    except Exception as e:
        print(f"     ❌ Exception: {str(e)}")
    print()

print("\nDone testing endpoints.\n")

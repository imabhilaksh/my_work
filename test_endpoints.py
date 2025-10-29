import requests

BASE_URL = "http://localhost:8000/tools"

def test_create_user():
    resp = requests.post(f"{BASE_URL}/create_user", json={
        "name": "Abhilaksh",
        "email": "abhi@example.com"
    })
    print("🧍 create_user:", resp.json())

def test_list_users():
    resp = requests.get(f"{BASE_URL}/list_users")
    print("👥 list_users:", resp.json())

def test_add_product():
    resp = requests.post(f"{BASE_URL}/add_product", json={
        "name": "Laptop",
        "price": 999
    })
    print("💻 add_product:", resp.json())

def test_list_products():
    resp = requests.get(f"{BASE_URL}/list_products")
    print("📦 list_products:", resp.json())

if __name__ == "__main__":
    print("\n=== Testing FastMCP Endpoints ===\n")
    test_create_user()
    test_list_users()
    test_add_product()
    test_list_products()

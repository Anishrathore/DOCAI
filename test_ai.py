import requests

# 🔴 Yahan apni NAYI API Key dalein
MY_NEW_KEY = "AIzaSyCwngei8ygMQj-ziQtmxEO4PD-cQSnQsu8"

url = f"https://generativelanguage.googleapis.com/v1beta/models?key={MY_NEW_KEY}"

print(f"Testing Key: {MY_NEW_KEY[:10]}...")

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("\n✅ SUCCESS! Key is Working. Available Models:")
    for model in data.get('models', []):
        # Sirf generateContent wale models dikhao
        if "generateContent" in model.get('supportedGenerationMethods', []):
            print(f" - {model['name']}")
else:
    print(f"\n❌ FAILED. Status: {response.status_code}")
    print(f"Error: {response.text}")
import google.generativeai as genai

# ⚠️ Yahan apni wahi API Key paste karein jo main.py mein hai
MY_API_KEY = "AIzaSyBbQejxlYB04dxUO8uxLrJ_pxtAC_40OXw"

genai.configure(api_key=MY_API_KEY)

print("🔍 Google se models dhoondh raha hoon...\n")

try:
    available_models = []
    for m in genai.list_models():
        # Hum sirf wo models chahte hain jo 'generateContent' (chat) kar sakein
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Available: {m.name}")
            available_models.append(m.name)

    if not available_models:
        print("\n❌ Koi model nahi mila! API Key check karein.")
    else:
        print(f"\n👉 Recommendation: '{available_models[0]}' use karein.")

except Exception as e:
    print(f"\n❌ Error: {e}")
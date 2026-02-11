import os
import shutil
import subprocess

# Aapka current path
tesseract_path = r"C:\DOCAI\Tesseract-OCR\tesseract.exe"

print(f"🔍 Checking path: {tesseract_path}")

# 1. Check agar path exist karta hai
if os.path.exists(tesseract_path):
    print("✅ Path maujood hai.")
    
    # 2. Check agar ye File hai ya Folder
    if os.path.isfile(tesseract_path):
        print("✅ Ye ek FILE hai (Sahi hai).")
    elif os.path.isdir(tesseract_path):
        print("❌ ARE BAAP RE! Ye ek FOLDER hai. (Galti yahan hai)")
        print("👉 Solution: Path mein folder select mat karo, uske andar 'tesseract.exe' file select karo.")
    
    # 3. Check agar ye chalta hai
    try:
        print("\n🧪 Running Tesseract Version Check...")
        result = subprocess.run([tesseract_path, "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Tesseract bilkul fit hai! Version info:")
            print(result.stdout.splitlines()[0])
        else:
            print("❌ Tesseract chala toh sahi, par error diya.")
    except Exception as e:
        print(f"❌ Permission Error: {e}")
        print("💡 Shayad file blocked hai ya corrupt hai.")

else:
    print("❌ Path galat hai! Wahan kuch nahi hai.")
    print(f"Checking Parent Folder: {os.path.dirname(tesseract_path)}")
    if os.path.exists(os.path.dirname(tesseract_path)):
        print("📂 Parent folder mil gaya. Iske andar ye files hain:")
        print(os.listdir(os.path.dirname(tesseract_path)))
    else:
        print("❌ Parent folder bhi nahi mila.")
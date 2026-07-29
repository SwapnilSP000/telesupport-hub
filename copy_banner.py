import shutil
import os

# Source path of the generated banner image in the brain artifacts directory
src = r"C:\Users\Swapnil Patil\.gemini\antigravity-ide\brain\910b8e54-1c86-4718-82f4-e0835ec23e8a\telesupport_hub_banner_1785346062645.png"

# Target path inside the project static assets directory
dst_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app', 'static', 'images')
os.makedirs(dst_dir, exist_ok=True)
dst = os.path.join(dst_dir, 'telesupport_hub_banner.png')

if os.path.exists(src):
    try:
        shutil.copy(src, dst)
        print("✅ Banner image successfully copied to app/static/images/telesupport_hub_banner.png")
    except Exception as e:
        print(f"❌ Error copying file: {e}")
else:
    print(f"❌ Source image not found at {src}")

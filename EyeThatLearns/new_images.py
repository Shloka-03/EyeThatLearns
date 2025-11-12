from ddgs import DDGS
import requests, os ,uuid

queries = {
    "new_images": "",
}

os.makedirs("data/new_images", exist_ok=True)

for label, query in queries.items():
    folder = f"data/{label}"
    os.makedirs(folder, exist_ok=True)
    with DDGS() as ddgs:
        results = ddgs.images(query, max_results=20)
        for i, r in enumerate(results):
            try:
                img_data = requests.get(r["image"], timeout=60).content
                random_name = f"img_{uuid.uuid4().hex}.jpg"  # unique random name
                save_path = os.path.join(folder, random_name)
                
                with open(save_path, "wb") as f:
                    f.write(img_data)
                    
                print(f"✅ Saved: {save_path}")
            except Exception as e:
                continue

from ddgs import DDGS
import requests, os ,uuid

queries = {
    # "smoking": "person smoking cigarette",
    "not_smoking": "person not smoking cigarette",
    # "mobile_in_hand": "person holding mobile phone",
    # "mobile_not_in_hand": "person doing some activity without phone"
}

os.makedirs("data/test", exist_ok=True)

for label, query in queries.items():
    folder = f"data/test/{label}"
    os.makedirs(folder, exist_ok=True)
    with DDGS() as ddgs:
        results = ddgs.images(query, max_results=160)
        for i, r in enumerate(results):
            try:
                img_data = requests.get(r["image"], timeout=5).content
                random_name = f"img_{uuid.uuid4().hex}.jpg"  # unique random name
                save_path = os.path.join(folder, random_name)
                
                with open(save_path, "wb") as f:
                    f.write(img_data)
                    
                print(f"✅ Saved: {save_path}")
            except Exception as e:
                continue

import os
import numpy as np
import faiss
import json
from PIL import Image
from model.extractor import get_embedding

DATASET_PATH = "dataset"
SAVE_PATH = "data"

os.makedirs(SAVE_PATH, exist_ok=True)

for category in os.listdir(DATASET_PATH):

    embeddings = []
    metadata = []

    category_path = os.path.join(DATASET_PATH, category)

    for die in os.listdir(category_path):
        die_path = os.path.join(category_path, die)

        for img_name in os.listdir(die_path):
            img_path = os.path.join(die_path, img_name)

            try:
                # 🔥 Always convert to RGB
                img = Image.open(img_path).convert("RGB")

                emb = get_embedding(img)

                if emb is None:
                    continue

                emb = np.array(emb).astype("float32")

                # 🔥 IMPORTANT: normalize embedding
                emb = emb / np.linalg.norm(emb)

                embeddings.append(emb)

                metadata.append({
                    "die": die,
                    "image": img_name
                })

            except Exception as e:
                print(f"❌ Error processing {img_path}: {e}")

    embeddings = np.array(embeddings).astype("float32")

    # 🔥 CRITICAL CHANGE: use cosine similarity (Inner Product)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)

    # 🔥 normalize again (safe for FAISS)
    faiss.normalize_L2(embeddings)

    index.add(embeddings)

    faiss.write_index(index, f"{SAVE_PATH}/{category}.index")

    with open(f"{SAVE_PATH}/{category}_meta.json", "w") as f:
        json.dump(metadata, f)

    print(f"✅ Built index for {category}")
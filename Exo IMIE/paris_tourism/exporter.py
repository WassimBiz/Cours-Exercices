import pandas as pd
import json

def export_to_json(documents, filename="premiers_documents.json", limit=40):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(documents[:limit], f, ensure_ascii=False, indent=2)
    print(f"{min(len(documents), limit)} documents exportés vers {filename}")

def export_to_excel(documents, filename="restaurants_notredame.xlsx"):
    df = pd.DataFrame(documents)
    df.to_excel(filename, index=False)
    print(f"{len(documents)} documents exportés vers {filename}")

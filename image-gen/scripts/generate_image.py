#!/usr/bin/env python3
"""Génère une image avec l'API OpenAI Images et l'enregistre sur disque."""
import argparse, base64, json, os, sys, time, urllib.request, urllib.error

API_URL = "https://api.openai.com/v1/images/generations"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("prompt", help="Description de l'image")
    p.add_argument("--model", default=os.environ.get("IMAGE_GEN_MODEL", "gpt-image-1"))
    p.add_argument("--size", default="1024x1024", help="1024x1024, 1536x1024, 1024x1536 ou auto")
    p.add_argument("--quality", default="auto", help="low, medium, high ou auto")
    p.add_argument("--n", type=int, default=1, help="Nombre d'images")
    p.add_argument("--out", default="generated-images", help="Dossier de sortie")
    a = p.parse_args()

    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        sys.exit("Erreur : la variable d'environnement OPENAI_API_KEY est absente.")

    body = {"model": a.model, "prompt": a.prompt, "size": a.size, "n": a.n}
    if a.model.startswith("gpt-image"):
        body["quality"] = a.quality
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erreur API {e.code} : {e.read().decode(errors='replace')}")

    os.makedirs(a.out, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    for i, item in enumerate(data["data"], 1):
        path = os.path.join(a.out, f"image-{stamp}-{i}.png")
        if "b64_json" in item:
            raw = base64.b64decode(item["b64_json"])
        else:
            with urllib.request.urlopen(item["url"]) as r:
                raw = r.read()
        with open(path, "wb") as f:
            f.write(raw)
        print(path)


if __name__ == "__main__":
    main()

---
name: generate-image
description: Génère une image à partir d'une description textuelle via l'API OpenAI Images. À utiliser quand l'utilisateur demande de créer, générer ou dessiner une image, illustration, logo ou visuel.
---

# Génération d'image

1. Reformule la demande de l'utilisateur en un prompt précis (sujet, style, composition, lumière, format). Si elle est trop vague, pose une question courte.
2. Choisis la taille : `1024x1024` (carré), `1536x1024` (paysage), `1024x1536` (portrait).
3. Lance :

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/generate_image.py" "<prompt>" --size 1024x1024 --quality auto --out generated-images
```

4. Le script affiche le chemin de chaque image créée. Indique-les à l'utilisateur et propose des variantes ou ajustements.

Prérequis : variable d'environnement `OPENAI_API_KEY`. Modèle modifiable via `--model` ou `IMAGE_GEN_MODEL`.
Si la clé manque, demande à l'utilisateur de la définir ; ne la demande jamais dans le chat.

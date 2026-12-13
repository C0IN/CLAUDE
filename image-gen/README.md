# image-gen

Plugin Claude Code de génération d'images (API OpenAI Images).

## Installation (locale)
```bash
export OPENAI_API_KEY=sk-...
claude --plugin-dir ./image-gen
```
Puis demandez « génère une image de … » ou utilisez `/image-gen:generate-image`.

## Test direct du script
```bash
python3 image-gen/scripts/generate_image.py "un chat astronaute, style aquarelle" --size 1024x1024
```

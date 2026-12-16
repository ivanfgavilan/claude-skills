# claude-skills

Skills de Claude Code de Ivan.

## editor-pro

Edición de videos verticales (Reels/TikTok/Shorts) con HyperFrames + GSAP + ffmpeg:
- **Talking-heads** con zooms, stock de Pexels, subtítulos palabra por palabra, sonidos y música.
- **Videos de fotos** (collage o línea de tiempo con antes/después) que cierran con el logo del cliente.

### Instalar en otra PC

```bash
git clone https://github.com/ivanfgavilan/claude-skills.git ~/Documents/claude-skills
mkdir -p ~/.claude/skills && ln -s ~/Documents/claude-skills/editor-pro ~/.claude/skills/editor-pro
```

Requisitos: `ffmpeg`, Python 3 (con Pillow para detectar fotos duplicadas), Node (`npx hyperframes`).

**No incluido (crealo a mano):**
- `~/Documents/Editor-Pro/sonidos/`: la biblioteca de sonidos y música no viaja en el repo. Copiala desde la otra PC, o tirá
  tus mp3 en `sonidos/entrada/` y corré `herramientas/catalogar.py`.
- `~/.config/editor-pro/pexels.key`: tu clave de Pexels (solo para stock de talking-heads).
- Fotos, videos y logos de clientes: viven en `~/Documents/Editor-Pro/proyectos/`, nunca en este repo.

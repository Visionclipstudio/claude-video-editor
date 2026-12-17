# ArtCraft in this workflow (tested versions, 2026-10-15)

Launcher: `%LOCALAPPDATA%\Programs\ArtCraft Launcher\artcraft-launcher.exe` (0.4.1, signed by Learning Machines Inc).
Apps: `C:\Program Files\<App>\<app>.exe` (GUI) and `<app>-cli.exe` (headless + MCP).

| App | Version | Used for | CLI |
|---|---|---|---|
| PhotoCraft | 0.9.0 | image editing (PSD, PNG, EXR …) | `photocraft-cli convert / info / run / batch / mcp / serve` |
| VectorCraft | 0.11.0 | vectors, logos | `vectorcraft-cli` |
| FilmCraft | 0.8.0 | editing, colour, sound | `filmcraft-cli exec / run / import / export / render / probe / mcp` |
| LightCraft | 0.8.0 | photo library, RAW | `lightcraft-cli` |
| PdfCraft | 0.8.0 | PDF | `pdfcraft-cli` |
| EffectCraft | 0.10.0 | motion graphics (After Effects-style, JSX scripts) | `effectcraft-cli render / render-frame / script / set / mcp` |
| DesignCraft | 0.8.0 | layout, print | `designcraft-cli` |
| WordCraft | 0.7.0 | documents | `wordcraft-cli` |
| DeckCraft | 0.7.0 | presentations | `deckcraft-cli` |
| GridCraft | 0.7.0 | spreadsheets | `gridcraft-cli` |
| CADCraft | 0.7.0 | CAD | `cadcraft-cli` |
| SoundCraft | 0.7.0 | recording, audio mix | `soundcraft-cli convert / run / script / mcp` |
| FigCraft | 0.6.0 | UI design, prototypes | `figcraft-cli` |

## MCP
Every `<app>-cli.exe mcp` is an MCP server over stdio (headless; with `--bridge`/`--connect` it connects to the open app).
Always limit file access: `--automation-read-root "<your project folder>" --automation-write-root "<your project folder>"`.

## Use in editing
- **EffectCraft**: intro/outro animations, lower thirds, logo reveal (`script anim.jsx` → `render --out x.mov --prores 4444` with alpha).
- **FilmCraft**: `probe` for footage info, `export --list-presets`, colour correction.
- **SoundCraft**: `convert IN OUT --normalize`, mix and bounce of music/SFX.
- **PhotoCraft**: `batch` for thumbnails, `convert` PSD → PNG.

## Known issue
The launcher can return Windows Installer error 1619 when installing. The MSI in `%LOCALAPPDATA%\ArtCraft Launcher\downloads` is fine: copy it to a folder of your own, check the signature (Learning Machines Inc) and run `msiexec /i <msi> /passive`.

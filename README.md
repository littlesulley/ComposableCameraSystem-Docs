# ComposableCameraSystem Documentation

Edit the Markdown in `docs/` and the navigation in `mkdocs.yml`. GitHub Actions builds the site with MkDocs and the Shadcn theme, then deploys it to GitHub Pages on pushes to `main`. [Read the public docs](https://sulley.cc/ComposableCameraSystem-Docs/).

## Local preview

```bash
python -m venv .venv
source .venv/bin/activate    # .venv\Scripts\activate on Windows
pip install -r requirements.txt
mkdocs serve
```

Open [the local preview](http://localhost:8000). Run `mkdocs build --strict` before pushing.

## Authoring conventions

- Link to other pages with relative `.md` links.
- Put screenshots beside the pages that use them, in an `assets/images/` subfolder. Use relative image paths. The MkDocs hook also renders Obsidian image embeds.
- Use `$x$` for inline math, `$$ ... $$` for display math, and a `mermaid` code fence for diagrams.

## Obsidian setup for contributors

Open this folder as an Obsidian vault and configure:

- *Settings → Files & Links → Use [[Wikilinks]]* — **off**
- *New link format* — **Relative path to file**
- *Default location for new attachments* — **In subfolder under current folder** → `assets/images`

## Auto-generated C++ API reference

The site publishes the checked-in reference. When public runtime headers change, regenerate it with Doxygen and moxygen (`npm install -g moxygen`). The example assumes the desired plugin checkout is in `plugin-src/` under this repository.

```bash
(cd plugin-src && doxygen ../Doxyfile)
moxygen --anchors --output api.md plugin-src/doxygen-out/xml
python tools/split_api.py
python tools/build_api_nav.py
```

The splitter replaces `docs/reference/api/`. Review the diff for hand-written additions, paste the new C++ API Reference navigation into `mkdocs.yml`, and commit both together.

## License

The documentation content is authored by Sulley (littlesulley). License TBD.

from datetime import date
import sys
import time
import markdown
import shutil
from pathlib import Path

class Color:
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    RESET = "\033[0m"

def processMarkdown(markdown_path: Path, template_path: Path, public_path: Path):
    md = markdown.Markdown(
            extensions=[
                "extra",
                "codehilite",
                "meta",
                "markdown_del_ins",
                "markdown_katex",
            ],
            extension_configs={
                    'markdown_katex': {
                        'no_inline_svg': True,      # fix for WeasyPrint
                        'insert_fonts_css': True,
                    },
                }
    )
    # Links
    links: str = ''
    # Load template
    with open(f'{template_path}/template.html', "r", encoding="utf-8") as file:
        template = file.read()

    # Read each markdown files in assets
    public_path.mkdir(parents=True, exist_ok=True)
    for file_path in sorted(markdown_path.glob("*.md"), reverse=True):
        md.reset()
        result: str = template

        with open(file_path, "r", encoding="utf-8") as f:
            meta_keys: list = ["title", "date", "summary", "image-banner"]
            result = result.replace('## content ##', md.convert(f.read()))
            metadata = md.Meta # type: ignore[attr-defined]

            for item in meta_keys:
                value = " ".join(metadata.get(item, []))
                result = result.replace(f'## {item} ##', value)

        with open(f'{public_path}/{file_path.stem}.html', "w", encoding="utf-8") as file:
            file.write(result)
            print(f"{Color.GREEN}[ OK ]{Color.RESET} : Finished generating {file_path.stem} ")

        links += f'<li><a href="{file_path.stem}.html">{"".join(metadata.get("title", file_path.stem))}</a> <span class="post-date">{"".join(metadata.get("date", []))}</span></li>\n'

    with open(f'{template_path}/index.html', "r", encoding="utf-8") as file:
        index_result = file.read()
        index_result = index_result.replace(f'## links ##', f'<ul>{links}</ul>')

    with open(f'{public_path}/index.html', "w", encoding="utf-8") as file:
        file.write(index_result)

def copyAssets(assets_path: Path, public_path: Path):
    if assets_path.exists():
        shutil.copytree(
            assets_path,
            public_path,
            ignore=shutil.ignore_patterns("*.md"),
                dirs_exist_ok=True,
        )
        print(f"{Color.CYAN}[ -> ]{Color.RESET} : Finished copying assets")



if __name__ == "__main__":
    conf: str = './site.conf'
    assets: Path = Path('./assets/')
    public: Path = Path('./public/')
    template: Path = Path('./template/')
    args: list[str] = list(sys.argv)

    # Parsing args
    for index, item in enumerate(args):
        if item.startswith("-g"):
            start = time.perf_counter()
            processMarkdown(assets, template, public)
            copyAssets(assets, public)
            elapsed = (time.perf_counter() - start) * 1000
            print(f"[ T* ] : Done in {elapsed:.2f} ms")

        if item.startswith("--create"):
            assets.mkdir(parents=True, exist_ok=True)
            existing = [int(p.stem) for p in assets.glob("*.md") if p.stem.isdigit()]
            next_num = max(existing, default=0) + 1
            with open(assets / f"{next_num:03d}.md", "w", encoding="utf-8") as file:
                file.write(f'Title: \nDate: {date.today().strftime("%B %d, %Y")}\nSummary: \nImage-Banner: \n')

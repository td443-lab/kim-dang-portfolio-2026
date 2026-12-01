"""Keep the static portfolio portable under a GitHub Pages project path."""
from pathlib import Path
import os
import re


def prepare_pages(directory):
    directory = Path(directory)
    for path in directory.rglob('*'):
        if path.suffix not in ('.html', '.css'):
            continue
        prefix = Path(os.path.relpath(directory, path.parent)).as_posix() + '/'
        text = path.read_text()
        text = re.sub(r'\b(href|src|poster)=(\"|\')/(?!/)', lambda m: m[1] + '=' + m[2] + prefix, text)
        text = re.sub(r'url\((\"|\')?/(?!/)', lambda m: 'url(' + (m[1] or '') + prefix, text)
        text = text.replace("window.location.replace('/' +", "window.location.replace('./' +")
        text = text.replace('content="0;url=/"', 'content="0;url=./"')
        path.write_text(text)
    (directory / '.nojekyll').touch()


if __name__ == '__main__':
    prepare_pages(Path(__file__).parent / 'docs')

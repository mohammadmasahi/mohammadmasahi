"""Validate the bilingual profile's project links and local image before publication."""
from pathlib import Path
import re

PROJECTS = {'Engineering-Macros-Kaveh', 'Academic-Tools-Farhang', 'Engineering-Software-Arash'}
LINKS = {'https://github.com/mohammadmasahi/' + name for name in PROJECTS}

def validate(text, gif):
    errors = []
    en, divider, fa = text.partition('\n## فارسی\n')
    if not divider or text.count('\n## فارسی\n') != 1 or not en.startswith('<p align="right"><a href="#فارسی">'):
        errors.append('Check language navigation')
    if '<div dir="rtl" lang="fa">' not in fa or not fa.rstrip().endswith('</div>'):
        errors.append('Check Persian section direction')
    if text.count('src="./river.gif"') != 1 or gif[:6] not in (b'GIF87a', b'GIF89a'):
        errors.append('Check river.gif reference and header')
    for lang, section in [('en', en), ('fa', fa)]:
        urls = re.findall(r'https?://github\.com/[^\s)"<>]+', section, re.I)
        if set(urls) != LINKS or len(urls) != len(LINKS):
            errors.append('Check public GitHub links in ' + lang)
    return errors

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    errors = validate((root/'README.md').read_text('utf-8'), (root/'river.gif').read_bytes()[:6])
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Profile checks passed.')

from pathlib import Path
import markdown

files = [
    'README.md',
    'profile.md',
    'skills.md',
    'projects/README.md',
    'samples/platform_strategy.md',
    'samples/ci_cd_pipeline_example.md',
    'resume.md'
]

out_dir = Path('docs')
out_dir.mkdir(exist_ok=True)

for path in files:
    src = Path(path)
    if not src.exists():
        continue
    html = markdown.markdown(src.read_text(encoding='utf-8'))
    dest = out_dir / f'{src.stem}.html'
    dest.write_text(f'<html><body>{html}</body></html>', encoding='utf-8')

links = '\n'.join(
    f"<li><a href='{Path(p).stem}.html'>{Path(p).stem}</a></li>" for p in files if Path(p).exists()
)
out_dir.joinpath('index.html').write_text(
    f'<html><body><h1>Resume Docs</h1><ul>{links}</ul></body></html>',
    encoding='utf-8'
)
print('docs generated', [f.name for f in out_dir.iterdir()])

"""Package the site only. Verify the archive against every local asset."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
site = root / "app"
zip_path = root / "tissues-netlify.zip"
files = {p.relative_to(site).as_posix(): p for p in site.rglob("*") if p.is_file()}
assert "index.html" in files and "media/tissues.mp4" in files
with ZipFile(zip_path, "w", compression=ZIP_DEFLATED, compresslevel=2) as archive:
    for name, path in sorted(files.items()):
        archive.write(path, name)
with ZipFile(zip_path) as archive:
    assert set(archive.namelist()) == files.keys()
    for name, path in files.items():
        assert archive.read(name) == path.read_bytes()
print(f"Verified {len(files)} files in {zip_path.name}")

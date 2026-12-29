"""Assemble the local demo from two separately obtained PSD2Live dependencies."""
from pathlib import Path
import hashlib, shutil, sys
local = Path(__file__).resolve().parents[1]
if len(sys.argv) != 2:
    raise SystemExit("Supply the path to the PSD2Live source checkout")
web = Path(sys.argv[1]) / "targets/web/src/main/resources/io/github/psd2live/targets/web"
deps = {
    "p2l.js": "ecd8aa4ce453b088ce92c73abcfb5246e12d246b385a27a4f557d8052a73a835",
    "p2l_runtime.wasm": "395f9e7228d22bb15f16b8278d4a16fb71493b79ee11218cc782d0373686519b"
}
for name, expected in deps.items():
    if hashlib.sha256((web/name).read_bytes()).hexdigest() != expected:
        raise SystemExit("Unexpected dependency version for " + name)
out = Path.cwd() / 'Preview'
out.mkdir(exist_ok=False)
shutil.copyfile(local / 'Start viewer.py', out / 'Start viewer.py')
shutil.copytree(local / 'Viewer', out / 'Viewer')
for name in deps:
    shutil.copyfile(web/name, out/'Viewer'/name)
print('Run python "Preview/Start viewer.py" to open the local viewer.')

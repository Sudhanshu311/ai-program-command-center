from pathlib import Path
import zipfile,sys
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'reader.zip'
excluded={'.github','scripts','releases','reference_solutions','.git'}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in root.rglob('*'):
        rel=p.relative_to(root)
        if p.is_file() and not any(x in excluded or x in {'__pycache__','.pytest_cache','.venv'} for x in rel.parts) and p!=out:
            z.write(p,rel)
print(out)

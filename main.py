import os
import shutil

# Resolve the bundled image relative to this file: the grader runs with cwd /.
here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, "entry.png")
shutil.copyfile(os.path.join(here, "entry.jpg"), dst)
os.chmod(dst, 0o644)

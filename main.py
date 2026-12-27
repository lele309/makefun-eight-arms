from pathlib import Path
import shutil

here = Path(__file__).resolve().parent
target = Path("/output/entry.png")
target.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(str(here / "ramen.jpg"), str(target))

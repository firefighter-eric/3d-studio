"""Render the architecture study with the same cameras used on the website."""
from pathlib import Path
import sys

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from assets.review import review

key,*requests=sys.argv[sys.argv.index("--")+1:]
source=(Path("public/models/architecture")/(key+".glb")).resolve()
review("architecture",source,key,requests)

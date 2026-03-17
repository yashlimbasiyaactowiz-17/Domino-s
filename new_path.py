from util import read_html_file
from lxml import html
import sys
from parsel import Selector
import json


path = r"C:\Users\yash.limbasiya\Desktop\Projects\restaurent\domino's\domino's.html"
path = r"path.json"
sys.stdout.reconfigure(encoding='utf-8')
tabel = 'dominos_restaurants'

with open(path, "r", encoding="utf-8") as f:
    data = f.read()
    
    data = json.loads(data)
    print(json.dumps(data["path"]["Cost_path"], indent=4, sort_keys=True))


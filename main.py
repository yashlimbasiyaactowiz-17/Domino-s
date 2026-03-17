from util import read_html_file
from lxml import html
import json
from db_config import create_dominos_table, insert_into_db
import sys 

path = r"C:\Users\yash.limbasiya\Desktop\Projects\restaurent\domino's\domino's.html"
sys.stdout.reconfigure(encoding='utf-8')
tabel = 'dominos_restaurants'


def path_json(filename:str):
    with open(filename, "r", encoding="utf-8") as f:
        data = f.read()
        
        data = json.loads(data)
        return data

def parse(raw_html: str, config: dict):

    tree = html.fromstring(raw_html)
    path_xml = config["path"]

    restaurent_data = []

    for node in tree.xpath(".//div[@class='panel panel-default custom-panel']"):
        item = {}

        item['Name'] = node.xpath(path_xml["Name_path"])
        item['City'] = node.xpath(path_xml["City_path"]).split(",")[-1]
        item['Brand_name'] = node.xpath(path_xml["Brand_name_path"])
        item['Full_address'] = node.xpath(path_xml["Full_address_path"])
        item['Delivery_time'] = node.xpath(path_xml["Delivery_time_path"])
        item['Cost'] = node.xpath(path_xml["Cost_path"])
        item['Hours'] = node.xpath(path_xml["Hours_path"])
        item['Good_for'] = node.xpath(path_xml["Good_for_path"])
        item['Phone_number'] = node.xpath(path_xml["Phone_number_path"])

        baselink = "https://pizzaonline.dominos.co.in"

        store_href = node.xpath(path_xml["Store_raw_url_path"])
        item['store_url'] = baselink + store_href[0] if store_href else None

        menu_href = node.xpath(path_xml["Menu_raw_url_path"])
        item['menu_url'] = menu_href[0] if menu_href else None

        restaurent_data.append(item)

        print(item)

    return restaurent_data
    

def main():
    filename = "path.json"
    create_dominos_table()
    raw = read_html_file(path)
    config = path_json(filename)   
    data = parse(raw, config)
    for row in data:
        insert_into_db(tabel, row)
    
    

if __name__ == "__main__":
    main()
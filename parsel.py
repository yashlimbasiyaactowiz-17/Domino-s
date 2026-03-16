from util import read_html_file
from lxml import html
from db_config import create_dominos_table, insert_into_db
import sys 

path = r"C:\Users\yash.limbasiya\Desktop\Projects\restaurent\domino's\domino's.html"
sys.stdout.reconfigure(encoding='utf-8')
tabel = 'dominos_restaurants'
def parse(path:str):
    tree = html.fromstring(path)
    
    restaurent_data = []
    for data in tree.xpath(".//div[@class='panel panel-default custom-panel']"):
        dominos_restaurants = {}

        dominos_restaurants['Name'] = data.xpath('normalize-space(string(.//div[@class="media-body"]//h2))')
        dominos_restaurants['City'] = data.xpath('normalize-space(string(.//div[@class="media-body"]//p[@class="city-main-sub-title"]))').split(",")[-1]
        dominos_restaurants['Brand_name'] = data.xpath('normalize-space(string(.//div[@class="media-body"]//p[@class="city-main-sub-title"]))')
        dominos_restaurants['Full_address'] = data.xpath('normalize-space(string(.//div[@class="media-body"]//p[@class="grey-text mb-0"]))')
        dominos_restaurants['Delivery_time'] = data.xpath('normalize-space(string(.//div[@class="media-body"]//p[@class="red-text mb-0"]))')
        dominos_restaurants['Cost'] = data.xpath('normalize-space(string(.//div[contains(@class,"res-cost")]//span[contains(text(),"₹")]))')
        dominos_restaurants['Hours'] = data.xpath('normalize-space(string(.//div[contains(@class,"res-timing")]//div[contains(@class,"search-grid-right-text")]))')
        dominos_restaurants['Good_for'] = data.xpath('normalize-space(string(.//div[@class="clearfix mt-5"]//p[@class="mb-0"]))')
        dominos_restaurants['Phone_number'] = data.xpath('normalize-space(string(.//div[contains(@class,"modal-body")]//p[@class="fontsize2 bold zred"]))')
        baselink = "https://pizzaonline.dominos.co.in"
        store_href = data.xpath(".//a[contains(@href, '/store-location')]/@href")
        dominos_restaurants['store_url'] = baselink + store_href[0] if store_href else None
 
        menu_hrefs = data.xpath(".//a[contains(@class,'menu-color')]/@href")
        dominos_restaurants['menu_url']  = menu_hrefs[0] if menu_hrefs else None


        restaurent_data.append(dominos_restaurants)
        
        # print(dominos_restaurants)

    return restaurent_data
    

def main():
    create_dominos_table()
    raw = read_html_file(path)
    data = parse(raw)
    for row in data:
        insert_into_db(tabel, row)
    
    

if __name__ == "__main__":
    main()
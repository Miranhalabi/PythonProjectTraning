'''city_1 = 'Dalia'
city_2 = 'Isfiya'
print(len(city_1))
print(len(city_2)) '''
from keremD.string import index

price = "128$"
price_int = price.replace("$","")
price_int_update = int(price_int)
print(price_int)



'''text =  "The price is 28 ILS including tax"
index_start = text.index("is")+3
index_end = text.index("ILS")
price_text =text[index_start:index_end]
price_text_int = int(price_text)
last_price = price_text_int + 4
print(price_text)'''


price_1 = "28$"
price_2 = "12$"
new_price_1 = price_1.replace("$"," ")
new_price_2 = price_2.replace("$"," ")
final_price_1 = int(new_price_1)
final_price_2 = int(new_price_2)
print(final_price_1 + final_price_2, "$")


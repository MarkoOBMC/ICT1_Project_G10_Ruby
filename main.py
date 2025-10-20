from pyscript import document, display


restaurant_name="Marko's Kalye Food"
owner="Bapang Marko"


year_since= 2010


tax_rate= 0.08


delivery= True 
dine_in= True
TakeOut= False


product_name= ["Kwek-kwek", "Balut", "Squidball", "Hotdog on stick", "Bananaque", "Turon", "Taho", "Manggang hilaw", "Mais con butter and cheese", "Sorbetes", "Siomai", "Puto", "Puto bumbong", "Bibingka", "Sisig", "Takoyaki", "Fishball", "Kikiam", "Isaw", "Choco drink"
]


business_hours= ("11:00AM", "10:00PM")

menu= {
"Kwek-kwek": 25,
"Balut": 20,
"Squidball": 20,
"Hotdog on stick": 20,
"Bananaque": 30,
"Turon": 30,
"Taho": 20,
"Manggang hilaw": 30,
"Mais con butter and cheese": 25,
"Sorbetes": 25,
"Siomai": 25,
"Puto": 10,
"Puto bumbong": 60,
"Bibingka": 45,
"Sisig": 60,
"Takoyaki": 45,
"Fishball": 20,
"Kikiam": 20,
"Isaw": 20,
"Choco drink": 20
}


common_allergens= {"egg", "dairy", "coconut"}

display (restaurant_name, target="name1")
display (f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target ="heading1")

display(product_name[0], target="prod1")
display(f"P{menu [product_name[0]]:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"P{menu [product_name[1]]:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"P{menu [product_name[2]]:.2f}", target="price3")

display(product_name[3], target="prod4")
display(f"P{menu [product_name[3]]:.2f}", target="price4")

display(product_name[4], target="prod5")
display(f"P{menu [product_name[4]]:.2f}", target="price5")

display(product_name[5], target="prod6")
display(f"P{menu [product_name[5]]:.2f}", target="price6")

display(product_name[6], target="prod7")
display(f"P{menu [product_name[6]]:.2f}", target="price7")

display(product_name[7], target="prod8")
display(f"P{menu [product_name[7]]:.2f}", target="price8")

display(product_name[8], target="prod9")
display(f"P{menu [product_name[8]]:.2f}", target="price9")

display(product_name[9], target="prod10")
display(f"P{menu [product_name[9]]:.2f}", target="price10")

display(product_name[10], target="prod11")
display(f"P{menu [product_name[10]]:.2f}", target="price11")

display(product_name[11], target="prod12")
display(f"P{menu [product_name[11]]:.2f}", target="price12")

display(product_name[12], target="prod13")
display(f"P{menu [product_name[12]]:.2f}", target="price13")

display(product_name[13], target="prod14")
display(f"P{menu [product_name[13]]:.2f}", target="price14")

display(product_name[14], target="prod15")
display(f"P{menu [product_name[14]]:.2f}", target="price15")

display(product_name[15], target="prod16")
display(f"P{menu [product_name[15]]:.2f}", target="price16")

display(product_name[16], target="prod17")
display(f"P{menu [product_name[16]]:.2f}", target="price17")

display(product_name[17], target="prod18")
display(f"P{menu [product_name[17]]:.2f}", target="price18")

display(product_name[18], target="prod19")
display(f"P{menu [product_name[18]]:.2f}", target="price19")

display(product_name[19], target="prod20")
display(f"P{menu [product_name[19]]:.2f}", target="price20")

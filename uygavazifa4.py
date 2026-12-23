# # 1-masala
# cars = {
#     "Malibu": 35000,
#     "Spark": 12000,
#     "Cobalt": 18000,
#     "Tracker": 28000
# }

# eng_qimmat = max(cars, key=cars.get)
# eng_arzon = min(cars, key=cars.get)
# ortacha = sum(cars.values()) / len(cars)

# print("Eng qimmat avtomobil:", eng_qimmat, cars[eng_qimmat])
# print("Eng arzon avtomobil:", eng_arzon, cars[eng_arzon])
# print("O'rtacha qiymat:", ortacha)

# # 2-maslal
# movies = {
#     "Titanic": 1997,
#     "Avatar": 2009,
#     "Inception": 2010,
#     "Interstellar": 2014
# }

# for movie, year in movies.items():
#     if year > 2000:
#         print(movie)

# # 3-masala
# speed = {
#     "Tesla": 250,
#     "BMW": 240,
#     "Mercedes": 260,
#     "Audi": 230
# }

# for car, tezlik in sorted(speed.items(), key=lambda x: x[1], reverse=True):
#     print(car, "-", tezlik, "km/soat")

# # 4-masala
# professions = {
#     "Bill Gates": "Dasturchi",
#     "Cristiano Ronaldo": "Futbolchi",
#     "Elon Musk": "Tadbirkor",
#     "Messi": "Futbolchi"
# }

# ism = input("Shaxs ismini kiriting: ")

# if ism in professions:
#     print("Kasbi:", professions[ism])
# else:
#     print("Bunday shaxs topilmadi")

# # 5-masala
# car_count = {
#     "Chevrolet": 120,
#     "Toyota": 95,
#     "BMW": 60,
#     "Kia": 75
# }

# eng_kop = max(car_count, key=car_count.get)
# eng_kam = min(car_count, key=car_count.get)

# print("Eng ko'p sotilgan mashina:", eng_kop, car_count[eng_kop])
# print("Eng kam sotilgan mashina:", eng_kam, car_count[eng_kam])

# # 6-masala
# books = {
#     "O'tkan kunlar": {
#         "muallifi": "Abdulla Qodiriy",
#         "janri": "Roman",
#         "chop etilgan yili": 1926,
#         "tarjimalar soni": 5
#     },
#     "Mehrobdan chayon": {
#         "muallifi": "Abdulla Qodiriy",
#         "janri": "Roman",
#         "chop etilgan yili": 1929,
#         "tarjimalar soni": 3
#     },
#     "Kecha va kunduz": {
#         "muallifi": "Cho'lpon",
#         "janri": "Roman",
#         "chop etilgan yili": 1934,
#         "tarjimalar soni": 4
#     },
#     "Sarob": {
#         "muallifi": "Abdulla Qahhor",
#         "janri": "Roman",
#         "chop etilgan yili": 1935,
#         "tarjimalar soni": 2
#     },
#     "Ulug'bek xazinasi": {
#         "muallifi": "Odil Yoqubov",
#         "janri": "Tarixiy roman",
#         "chop etilgan yili": 1974,
#         "tarjimalar soni": 6
#     },
#     "Don Kixot": {
#         "muallifi": "Migel de Servantes",
#         "janri": "Roman",
#         "chop etilgan yili": 1605,
#         "tarjimalar soni": 50
#     },
#     "Urush va tinchlik": {
#         "muallifi": "Lev Tolstoy",
#         "janri": "Tarixiy roman",
#         "chop etilgan yili": 1869,
#         "tarjimalar soni": 45
#     },
#     "Alkimyogar": {
#         "muallifi": "Paulo Koelyo",
#         "janri": "Falsafiy roman",
#         "chop etilgan yili": 1988,
#         "tarjimalar soni": 80
#     },
#     "1984": {
#         "muallifi": "Jorj Oruell",
#         "janri": "Antiutopik roman",
#         "chop etilgan yili": 1949,
#         "tarjimalar soni": 65
#     },
#     "Kichkina shahzoda": {
#         "muallifi": "Antuan de Sent-Ekzyuperi",
#         "janri": "Falsafiy ertak",
#         "chop etilgan yili": 1943,
#         "tarjimalar soni": 300
#     }
# }

# kitob_nomi = input("Kitob nomini kiriting: ")

# if kitob_nomi in books:
#     print(books[kitob_nomi])
# else:
#     print("Kitob topilmadi")
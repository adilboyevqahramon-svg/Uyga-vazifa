# # 1-masala.
# def nollarni_oxiriga_otkazish(sonlar):
#     natija = []

#     natija = list(filter(lambda son: son != 0, sonlar))

#     natija.extend([0] * sonlar.count(0))
#     return natija


# sonlar_1 = [3, 4, 0, 0, 0, 6, 2, 0, 6, 7, 6, 0, 0, 0, 9, 10, 7, 4, 4, 5, 3, 0, 0, 2, 9, 7, 1]
# print(nollarni_oxiriga_otkazish(sonlar_1))

# # 2-masala. 
# def dublikatlarni_ochirish(listlar):
#     natija = []

#     for element in listlar:
#         if element not in natija:
#             natija.append(element)

#     return natija


# listlar_2 = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
# print(dublikatlarni_ochirish(listlar_2))


# # 3-masala.
# def listlarni_birlashtirish(list1, list2):
#     list3 = []

#     for i in range(max(len(list1), len(list2))):
#         if i < len(list1):
#             list3.append(list1[i])
#         if i < len(list2):
#             list3.append(list2[i])

#     return list3


# print(listlarni_birlashtirish([1, 2, 3], [11, 22, 33]))
# print(listlarni_birlashtirish([1, 2, 3, 4, 5], [11, 22, 33]))
# print(listlarni_birlashtirish([1, 2], [11, 22, 33, 44, 55]))


# # 4-masala.
# def umumiy_sonlar(a, b):
#     natija = []

#     for son in a:
#         if son in b and son not in natija:
#             natija.append(son)

#     return natija


# a_4 = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
# b_4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
# print(umumiy_sonlar(a_4, b_4))


# # 5-masala.
# def takrorlangan_sonlar(sonlar):
#     return [son for son in sonlar if sonlar.count(son) > 1]


# n = int(input("5-masala uchun N = "))
# sonlar_5 = list(map(int, input(f"{n} ta sonni kiriting: ").split()))
# print(takrorlangan_sonlar(sonlar_5))


# # 6-masala.
# def sonlar_kvadrati(sonlar):
#     kvadrat = lambda son: son ** 2
#     return list(map(kvadrat, sonlar))


# sonlar_6 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(sonlar_kvadrati(sonlar_6))


# # 7-masala.
# def belgilar_soni(matn):
#     natija = {}

#     for belgi in matn:
#         natija[belgi] = natija.get(belgi, 0) + 1

#     return natija


# matn_7 = input("7-masala uchun string kiriting: ")
# print(belgilar_soni(matn_7))
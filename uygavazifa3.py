# # 1-masala
# set1 = {1, 2, 3, 4, 5, 6}
# set2 = {4, 5, 6, 7, 8, 9}

# umumiy = set1.intersection(set2)
# faqat_birinchi = set1.difference(set2)

# natija = sum(umumiy) - sum(faqat_birinchi)
# print(natija)


# # 2-masala
# set1 = {'olma', 'anor', 'youtube', 'instagram', 'gilos'}
# set2 = {'youtube', 'gilos', 'anor', 'BMW', 'Tesla', 'Nissan'}
# set3 = {'gilos', 'olma', 'instagram', 'Tesla', 'Nissan'}

# natija = set1.intersection(set2).difference(set3)
# print(natija)


# # 3-masala
# set1 = {1, 2, 3, 4, 5, 6}
# set2 = {4, 5, 6, 7, 8, 9}

# natija = set1.symmetric_difference(set2)
# print(*sorted(natija, reverse=True))


# # 4-masala
# ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
# vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

# umumiy = ali.intersection(vali)
# faqat_ali = ali.difference(vali)

# print("Ikkalasi borgan:", umumiy)
# print("Faqat Ali borgan:", faqat_ali)


# # 5-masala
# soz1 = input("1-so'zni kiriting: ")
# soz2 = input("2-so'zni kiriting: ")

# if sorted(soz1) == sorted(soz2):
#     print(True)
# else:
#     print(False)


# # 6-masala
# set1 = {4, 5, 6, 7, 8, 9}
# set2 = {5, 6, 7, 10, 11}

# umumiy_bolmagan = set1.symmetric_difference(set2)
# umumiy = set1.intersection(set2)

# natija = sum(umumiy_bolmagan) - sum(umumiy)
# print(natija)
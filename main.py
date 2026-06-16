def qatorlar_soni(fayl_nomi):
    try:
        with open(fayl_nomi, 'r') as f:
            qatorlar = f.readlines()
            return len(qatorlar)
    except FileNotFoundError:
        return "Fayl topilmadi"

print(qatorlar_soni("fayl.txt"))

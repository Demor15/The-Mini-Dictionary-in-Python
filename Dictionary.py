sozluk = {
    "AGGRO" :  "agresifleşmek",
    "LOL" :  "komik bir şeye verilen cevap"
    ""
}

word = input("bilmediğiniz bir kelimeyi büyük harfle yazın")
if word in sozluk.keys:
    print(sozluk[word])
else:
    print("Unfortunately, such a word does not exist in our dictionary.". =( ")

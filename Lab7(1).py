try:
    f1 = open("TF16_1.txt", "w", encoding="utf-8")
    f1.write(
        "Оля пішла в сад. Антон грав біля ставка. Ігор спостерігав за пташками. "
        "Єва читала книгу під деревом."
    )
    f1.close()
except:
    print("Помилка при створенні TF16_1.txt")

try:
    f1 = open("TF16_1.txt", "r", encoding="utf-8")
    text = f1.read()
    f1.close()

    words = text.replace(".", "").replace(",", "").replace("–", "").split()
    vowels = "аеєиіїоуюяАЕЄИІЇОУЮЯ"
    vowel_words = []

    for word in words:
        if word[0] in vowels:
            vowel_words.append(word)

    f2 = open("TF16_2.txt", "w", encoding="utf-8")
    if vowel_words:
        for w in vowel_words:
            f2.write(w + "\n")
    else:
        f2.write("Слів, що починаються на голосну, немає.")
    f2.close()
except:
    print("Помилка при обробці файлів")

try:
    print("\nВміст TF16_1.txt:")
    f1 = open("TF16_1.txt", "r", encoding="utf-8")
    for line in f1:
        print(line, end="")
    f1.close()
except:
    print("Помилка при читанні TF16_1.txt")

try:
    print("\n\nВміст TF16_2.txt:")
    f2 = open("TF16_2.txt", "r", encoding="utf-8")
    for line in f2:
        print(line, end="")
    f2.close()
except:
    print("Помилка при читанні TF16_2.txt")

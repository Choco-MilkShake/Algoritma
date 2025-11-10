VOWELS = "aeiouAIUEO"

paragraph = [
    "Twinkle, twinkle, little star,",
    "How I wonder what you are!",
    "Up above the world so high,",
    "Like a diamond in the sky."
]
#Jumlah Huruf Vokal
def hitung_vokal(daftar_kalimat, huruf_vokal):
    total_vokal = 0

    for kalimat in daftar_kalimat:
        for huruf in kalimat:
            if huruf in huruf_vokal:
                total_vokal += 1

    return total_vokal

jumlah_vokal = hitung_vokal(paragraph, VOWELS)
print(f"Jumlah total huruf vokal yang ditemukan adalah: {jumlah_vokal}")





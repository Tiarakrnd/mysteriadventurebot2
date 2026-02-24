import time
import random

# helper to print with dramatic delay

def print_delay(text, delay=0.5):
    for line in text.split("\n"):
        print(line)
        time.sleep(delay)

# ascii art for win/lose
SWORD = r"""
  /\
 ||||
 ||||
 ||||
 ||||
 ||||
 ||||
 ||||
 ||||
 ||||
/____\
"""

SKULL = r"""
   ____
  /    \
 |      |
 |  0 0 |
 |   >  |
 | \__/ |
  \____/
"""


def game_utama():
    while True:  # replay loop
        print_delay("--- MEMULAI PETUALANGAN DIGITAL ---")
        nama = input("Siapa namamu? ")
        print_delay(f"Selamat datang, {nama}! Petualanganmu dimulai...\n")

        nyawa = 100

        # langkah 1 - jalur
        print_delay("Di depanmu terbentang dua jalan misterius:\n1. Lembah Coding\n2. Gunung Bug")
        pilihan = input("Pilih 1 atau 2: ")

        # ada elemen keberuntungan untuk menentukan apakah pilihan benar
        if pilihan == "1":
            hasil = random.choice([True, False])
            if hasil:
                print_delay("Kamu melewati Lembah Coding dengan selamat.\n")
            else:
                print_delay("Ternyata Lembah Coding penuh jebakan! Nyawamu berkurang.")
                nyawa -= 20
        elif pilihan == "2":
            hasil = random.choice([True, False])
            if hasil:
                print_delay("Gunung Bug ternyata penuh harta karun!")
            else:
                print_delay("Gunung Bug meruntuhkan batu besar! Nyawamu berkurang.")
                nyawa -= 20
        else:
            print_delay("Pilihan tidak dikenali, kamu tersesat dan kehilangan energi.")
            nyawa -= 20

        # cek nyawa
        if nyawa <= 0:
            print_delay("Nyawamu habis... Kamu kalah.")
            print(SKULL)
        else:
            print_delay(f"Nyawa tersisa: {nyawa}. Kamu berhasil melewati ujian pertama!")
            print(SWORD)

        # akhir permainan
        lagi = input("Main lagi? (y/n): ").strip().lower()
        if lagi != "y":
            print_delay("Terima kasih sudah bermain. Sampai jumpa!")
            break


if __name__ == "__main__":
    game_utama()
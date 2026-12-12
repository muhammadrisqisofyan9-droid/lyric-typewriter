import sys
import time

lirik = [
    ("Oh, my God, who is she?", 0.08, 0.5),
    ("I get drunk on jealousy", 0.08, 0.5),
    ("But you ll come back each time you leave", 0.08, 0.5),
    ("Cause, darling, I'm a nightmare dressed like a daydream", 0.08, 0.5),
    ("So it's gonna be forever", 0.08, 0.5),
    ("Or it's gonna go down in flames", 0.08, 0.5),
    ("You can tell me when it's over, mm", 0.08, 0.5),
    ("If the high was worth the pain", 0.08, 0.8),
    ("Got a long list of ex-lovers", 0.08, 0.4),
    ("They'll tell you I'm insane", 0.08, 0.5),
    ("'Cause you know I love the players", 0.08, 0.4),
    ("And you love the game", 0.08, 1.0),
]


def tampilkan_lirik():
    print("--- Blank Space - Taylor Swift ---\n")
    for baris, kecepatan_ketik, jeda_baris in lirik:
        for karakter in baris:
            sys.stdout.write(karakter)
            sys.stdout.flush()
            time.sleep(kecepatan_ketik)
        print()
        time.sleep(jeda_baris)


if __name__ == "__main__":
    tampilkan_lirik()
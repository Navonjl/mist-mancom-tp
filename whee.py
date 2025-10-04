import requests
from collections import Counter

url = "https://gist.githubusercontent.com/evilpacket/5973230/raw/045e0ecc34c6362728a9bce62d5cd2e41d29ad9a/letter_freq.json"

response = requests.get(url)
data: dict = response.json()

data_sorted = "ETAOINSHRLDUMCGFWYPBKVJXQZ".lower()

with open("/home/magni/Downloads/book.txt", "r") as f:
    Countery = Counter(f.read())
    Countery_sorted = [ i[0] for i in sorted(Countery.items(), key=lambda x: x[1], reverse=True)]
    k = 0
    for i in Countery_sorted:
        if r"\U000" in  ascii(i):
            print(i, ascii(i))
            k += 1

    Countery_filtered = [i for i in Countery_sorted if r"\U000" in ascii(i)]

with open("/home/magni/Downloads/output.txt", "w") as out:
    for i in open("/home/magni/Downloads/book.txt", "r").read():
        if i in Countery_filtered:
            out.write(data_sorted[Countery_filtered.index(i)])
        else:
            out.write(i)

# Ulysses, https://npsig.wordpress.com/ulysses-in-english-text-1/
import re
import unicodedata
import pandas as pd


# word normalization dictionary
word_normalization = {
    # slot variants
    "sl0t": "slot",
    "sloi": "slot",
    "slolt": "slot",
    "slote": "slot",
    "sllt": "slot",
    "8lot": "slot",
    "stot": "slot",
    "syot": "slot",

    # gacor variants
    "cacor": "gacor",
    "gacorri": "gacor",
    "gacop": "gacor",
    "gacob": "gacor",
    "gacdr": "gacor",
    "gacol": "gacor",
    "gacoe": "gacor",
    "qacor": "gacor",

    # jackpot variants
    "jackpoi": "jackpot",
    "jackpor": "jackpot",
    "jackpoti": "jackpot",
    "jachpot": "jackpot",
    "jacrpot": "jackpot",

    # maxwin variants
    "maxwn": "maxwin",
    "maxwinl": "maxwin",
    "maxwln": "maxwin",
    "maxwon": "maxwin",
    "maxuin": "maxwin",

    # bonus variants
    "bomus": "bonus",
    "b0nus": "bonus",
    "bon0s": "bonus",
    "bonu": "bonus",
    "bcnus": "bonus",

    # deposit variants
    "deposlt": "deposit",
    "deposif": "deposit",
    "depdsit": "deposit",
    "dcposit": "deposit",
    "doposit": "deposit",

    # member variants
    "membe": "member",
    "memeer": "member",
    "menber": "member",
    "meber": "member",

    # situs variants
    "siius": "situs",
    "sitvs": "situs",
    "situs5": "situs",
    "sittus": "situs",

    # online variants
    "onlne": "online",
    "onllne": "online",
    "onlime": "online",
    "onlinne": "online",

    # olympus variants
    "qlympus": "olympus",
    "olympu": "olympus",
    "olyhpus": "olympus",
    "olympg": "olympus",

    # scatter variants
    "scaiter": "scatter",
    "scatier": "scatter",
    "scattcr": "scatter",
    "sgatter": "scatter",

    # terpercaya variants
    "terpercay": "terpercaya",
    "terperchya": "terpercaya",
    "terpercayo": "terpercaya",
    "tprrcaya": "terpercaya",

    # daftar variants
    "dafiar": "daftar",
    "daftae": "daftar",
    "dafta": "daftar",

    # menang variants
    "menanc": "menang",
    "menarg": "menang",
    "memenang": "menang",

    # mahjong variants
    "mahjonc": "mahjong",
    "maiong": "mahjong",
    "mahjongi": "mahjong",

    # pragmatic variants
    "pragmaiic": "pragmatic",
    "pragmatig": "pragmatic",
    "pragmanc": "pragmatic",

    # cashback variants
    "cashbagk": "cashback",
    "cfshback": "cashback",
    "caxhback": "cashback",

    # qris variants
    "0ris": "qris",
    "4ris": "qris",

    # thailand variants
    "thailanz": "thailand",
    "thalland": "thailand",
    "thaiiland": "thailand"
}


def clean_text(text):
    # handle missing values
    if pd.isna(text):
        return ""

    # unicode normalization
    text = unicodedata.normalize("NFKC", text)

    # case folding
    text = text.lower()

    # remove URLs and domain names
    text = re.sub(
        r"(http\S+|www\.\S+|\b\S+\.(com|net|org|win|xyz|id)\b)",
        " ",
        text
    )

    # remove non-alphanumeric characters
    text = re.sub(r"[^a-z0-9 ]+", " ", text)

    # space normalization
    text = re.sub(r"\s+", " ", text).strip()

    # remove noisy tokens and apply word normalization
    tokens = []
    for token in text.split():
        if len(token) <= 1:
            continue

        digit_ratio = sum(c.isdigit() for c in token) / len(token)
        if digit_ratio > 0.5:
            continue

        # apply word normalization
        token = word_normalization.get(token, token)

        tokens.append(token)

    return " ".join(tokens)
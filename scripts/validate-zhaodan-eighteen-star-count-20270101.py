"""Count the 1607 received-text auxiliary-star inventory; descriptive only."""
PALACE_STARS = ["紫微", "天虚", "天贵", "天印", "天寿", "天空", "红鸾", "天库", "天贯", "文昌", "天福", "天禄"]
FOUR_GROUP = ["天杖", "天异", "毛头", "天刃"]
ADDITIONAL = ["天姚", "天刑", "天哭"]

def inventory():
    return PALACE_STARS[1:] + FOUR_GROUP + ADDITIONAL

def validate():
    assert len(PALACE_STARS) == 12
    assert len(FOUR_GROUP) == 4
    assert len(ADDITIONAL) == 3
    aux = inventory()
    assert len(aux) == 18
    assert len(set(aux)) == 18
    assert "紫微" not in aux
    assert len(set(PALACE_STARS + FOUR_GROUP + ADDITIONAL)) == 19
    print("PASS: 11 + 4 + 3 = 18 auxiliary stars; 19 named stars including Ziwei.")
    print("Interpretation remains a structural hypothesis, not title identity proof.")

if __name__ == "__main__":
    validate()

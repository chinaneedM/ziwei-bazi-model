"""Validate the 1607 received-text star count; descriptive, not a historical proof."""
PALACE_STARS = ["紫微", "天虚", "天贵", "天印", "天寿", "天空", "红鸾", "天库", "天贯", "文昌", "天福", "天禄"]
FOUR_GROUP = ["天杖", "天异", "毛头", "天刃"]  # Preserve the received-text reading; 旄头 is a secondary variant.
ADDITIONAL = ["天姚", "天刑", "天哭"]

ELEVEN_ZHENGYAO = PALACE_STARS[1:]
SEVEN_FUYAO = FOUR_GROUP + ADDITIONAL

def inventory():
    return ELEVEN_ZHENGYAO + SEVEN_FUYAO

def validate():
    assert len(PALACE_STARS) == 12
    assert len(ELEVEN_ZHENGYAO) == 11
    assert len(FOUR_GROUP) == 4
    assert len(ADDITIONAL) == 3
    assert len(SEVEN_FUYAO) == 7
    stars = inventory()
    assert len(stars) == 18
    assert len(set(stars)) == 18
    assert "紫微" not in stars
    assert len(set(PALACE_STARS + FOUR_GROUP + ADDITIONAL)) == 19
    print("PASS: 11 正曜 + 7 副曜 = 18 stars excluding central 紫微.")
    print("The count is descriptive; it does not prove title identity or transmission.")

if __name__ == "__main__":
    validate()

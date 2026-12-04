"""Entry for make.fun: Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story (786 characters, under the
1000-character cap) to /output/entry.txt. Standard library only,
deterministic, no network access.
"""

import os
import sys

STORY = (
    "Di ujung pasar malam, ada kios tanpa nama yang menjual kemarin dalam "
    "botol kaca. Penjaganya nenek berambut perak, yang menimbang setiap "
    "botol seperti menimbang rindu. Raka, sembilan tahun, menukar celengan "
    "ayamnya dengan botol berlabel hari ibunya pergi.\n"
    "\n"
    "Malam itu, di bawah selimut, Raka membuka tutupnya. Uap biru mengepul, "
    "dan kamarnya berubah: aroma sayur lodeh, suara radio tua, dan Ibu di "
    "ambang pintu, melambaikan tangan sambil tersenyum.\n"
    "\n"
    '"Ibu pulang sebentar saja," bisik Raka.\n'
    "\n"
    "Ibu berjongkok, mengusap rambutnya. \"Ibu tidak pernah benar-benar "
    "pergi, Nak. Ibu tinggal di setiap masakan yang kau cium baunya, di "
    "setiap lagu yang kau hafal nadanya.\"\n"
    "\n"
    "Uap itu menipis. Botolnya kosong. Raka memeluk botol itu erat-erat, "
    "lalu tersenyum\u2014besok, ia akan memasak sayur lodeh sendiri."
)


def main() -> None:
    assert 1 <= len(STORY) <= 1000, f"story is {len(STORY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    # Local sanity log: the gate counts characters, so show the count.
    print(f"story: {len(STORY)} characters (cap 1000)", file=sys.stderr)


if __name__ == "__main__":
    main()

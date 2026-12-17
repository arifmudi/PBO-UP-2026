from src.model.alat_tani import AlatTani
from src.model.traktor import Traktor
from src.model.pompa_air import PompaAir
from src.model.perontok import Perontok

def main() -> None:
    alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]

    for item in alat:
        print(item)
        print(
            f"    1 hari: {AlatTani.format_rupiah(item.biaya_sewa(1))}  "
            f"3 hari: {AlatTani.format_rupiah(item.biaya_sewa(3))}"
        )


if __name__ == "__main__":
    main()

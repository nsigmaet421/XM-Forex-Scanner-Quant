import sys
from pathlib import Path
import MetaTrader5 as mt5
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

KEYWORDS_SECTORES = [
    "SILVER", "COPPER", "PLATINUM", "PALLADIUM",
    "NGAS", "BRENT", "WHEAT", "CORN", "COFFEE", "SUGAR", "COCOA",
    "GER40", "UK100", "JP225", "FRA40", "EU50", "AUS200", "HK50",
    "USTNOTE", "BUND", "GILT"
]

def descargar_catalogo_profundo(max_velas: int = 25000) -> None:
    if not mt5.initialize():
        print("[ERROR] MetaTrader 5 no esta abierto o conectado.")
        return

    cache_dir = Path("quant_lab/data_cache")
    cache_dir.mkdir(parents=True, exist_ok=True)

    todos = mt5.symbols_get()
    candidatos = []
    for s in todos:
        nom_up = s.name.upper()
        if any(k in nom_up for k in KEYWORDS_SECTORES):
            # Preferir contratos Cash / spot con # si existen
            if s.name.endswith("#") or not any(x in nom_up for x in ["-", "_"]):
                candidatos.append(s.name)

    candidatos = sorted(list(set(candidatos)))
    print("=" * 102)
    print(f" DESCARGA MASIVA CATALOGO XM (H1) | CANDIDATOS ENCONTRADOS: {len(candidatos)}")
    print("=" * 102)

    descargados = 0
    for sym in candidatos:
        mt5.symbol_select(sym, True)
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_H1, 0, max_velas)
        if rates is None or len(rates) < 1000:
            continue
        df = pd.DataFrame(rates)
        clean_name = sym.replace("#", "")
        out_path = cache_dir / f"{clean_name}_H1.csv"
        df.to_csv(out_path, index=False)
        descargados += 1
        print(f"  [OK] {sym:<14} -> {len(df):6,d} velas H1 guardadas en {out_path.name}")

    print("=" * 102)
    print(f" RESUMEN: {descargados} nuevos activos descargados en quant_lab/data_cache/")
    print("=" * 102)
    mt5.shutdown()

if __name__ == "__main__":
    descargar_catalogo_profundo()

import math
import pandas as pd
from sqlalchemy import text             # 🔴 ÖNEMLİ
from app.database import SessionLocal
from app.models import Onlisans_Plant

EXCEL_PATH = "Elektrik_Uretim_Onlisanslar.xlsx"  # dosyanı buraya koy

def to_float(x, default=0.0):
    if x is None:
        return default
    try:
        if isinstance(x, float) and math.isnan(x):
            return default
    except Exception:
        pass
    try:
        s = str(x).strip().replace(" ", "").replace(",", ".")
        if s.count(".") > 1:
            parts = s.split(".")
            s = "".join(parts[:-1]) + "." + parts[-1]
        return float(s)
    except Exception:
        return default

def to_str(x):
    if x is None:
        return ""
    try:
        if isinstance(x, float) and math.isnan(x):
            return ""
    except Exception:
        pass
    return str(x)

def main():
    df = pd.read_excel(EXCEL_PATH, engine="openpyxl")

    db = SessionLocal()
    try:
        # tabloyu temizle (ID’yi de sıfırlar)
        db.execute(text("TRUNCATE TABLE onlisans_plants RESTART IDENTITY CASCADE;"))
        db.commit()

        records = []
        for _, row in df.iterrows():
            records.append(Onlisans_Plant(
                license_owner               = to_str(row.get("Lisans Sahibi")),
                contact_address             = to_str(row.get("İletişim Adresi")),
                phone                       = to_str(row.get("Telefon")),
                license_status              = to_str(row.get("Lisans Durumu")),
                cancel_date                 = to_str(row.get("İptal/Sona Erdirme Tarihi")),
                cancel_reason               = to_str(row.get("İptal/Sona Erdirme Açıklaması")),
                license_number              = to_str(row.get("Lisans No")),
                license_start               = to_str(row.get("Başlangıç Tarihi")),
                license_end                 = to_str(row.get("Bitiş Tarihi")),
                name                        = to_str(row.get("Tesis Adı")),
                city                        = to_str(row.get("İl")),
                district                    = to_str(row.get("İlçe")),
                fuel_type                   = to_str(row.get("Termik Üretim Tesisi Yakıt Türü")),
                plant_type                  = to_str(row.get("Tesis Türü")),
                source                      = to_str(row.get("Kaynak Türü")),
                capacity_mwm                = to_float(row.get("Kurulu Güç (MWm)")),
                capacity_mwe                = to_float(row.get("Kurulu Güç (MWe)")),
                operating_mwm               = to_float(row.get("İşletmedeki Kapasite (MWm)")),
                operating_mwe               = to_float(row.get("İşletmedeki Kapasite (MWe)")),
                storage_capacity_mwh        = to_float(row.get("Toplam Depolama Kapasitesi (MWh)")),
                storage_installed_power_mwe = to_float(row.get("Toplam Depolama Kurulu Gücü (MWe)")),
                lat                         = to_float(row.get("enlem")),
                lng                         = to_float(row.get("boylam")),
            ))

        db.add_all(records)
        db.commit()
        print(f"✅ onlisans_plants tablosuna {len(records)} kayıt yazıldı.")
    finally:
        db.close()

if __name__ == "__main__":
    main()

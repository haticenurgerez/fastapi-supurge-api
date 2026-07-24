from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Bellekte tutacagimiz basit bir veritabani (Model)
supurge_durumu = {
    "cihaz_id": 1,
    "pil_seviyesi": 100,
    "durum": "sarjda", # Secenekler: 'sarjda', 'temizliyor', 'bekliyor'
    "son_temizlenen_oda": "salon"
}

# Disaridan gelecek veri icin bir taslak olusturuyoruz (Type Hinting)
class GuncellemeTalebi(BaseModel):
    yeni_durum: str
    kalan_pil: int

# 1. Supurgenin durumunu getiren uc nokta (GET istegi)
@app.get("/durum")
def durumu_getir():
    return supurge_durumu

# 2. Supurgenin durumunu guncelleyen uc nokta (POST istegi)
@app.post("/durum-guncelle")
def durumu_guncelle(talep: GuncellemeTalebi):
    supurge_durumu["durum"] = talep.yeni_durum
    supurge_durumu["pil_seviyesi"] = talep.kalan_pil
    
    return {
        "mesaj": "Supurge basariyla guncellendi!", 
        "guncel_durum": supurge_durumu
    }
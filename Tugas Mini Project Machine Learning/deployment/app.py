"""Jalankan dari folder proyek: streamlit run deployment/app.py"""
from pathlib import Path
import hashlib
import json
import sys
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from telco_pipeline import RAW, positive_score
from telco_validation import INTERNET_ADDONS

st.set_page_config(page_title="Telco | Risiko berhenti berlangganan",page_icon="📶",layout="centered")

@st.cache_resource
def load_model():
    path = ROOT/"model"/"best_model.joblib"
    meta = json.loads((path.parent/"metadata.json").read_text(encoding="utf-8"))
    if hashlib.sha256(path.read_bytes()).hexdigest() != meta["sha256"]:
        raise ValueError("Integritas model tidak sesuai dengan metadata.")
    return joblib.load(path), meta

pipe, meta = load_model()
LABELS = {"Female":"Perempuan","Male":"Laki-laki","No":"Tidak","Yes":"Ya","DSL":"DSL",
          "Fiber optic":"Serat optik","Month-to-month":"Bulanan","One year":"Satu tahun",
          "Two year":"Dua tahun","Bank transfer (automatic)":"Transfer bank otomatis",
          "Credit card (automatic)":"Kartu kredit otomatis","Electronic check":"Cek elektronik",
          "Mailed check":"Cek melalui pos","No phone service":"Tanpa layanan telepon",
          "No internet service":"Tanpa layanan internet"}
def choose(label,options,key):
    return st.selectbox(label,options,format_func=lambda x: LABELS.get(x,x),key=key)
def fmt(x): return f"{x:.3f}".replace(".",",")

st.title("Risiko berhenti berlangganan")
st.write("Gunakan profil pelanggan sintetis untuk mencoba model retensi telekomunikasi.")
prediction, comparison = st.tabs(["Prediksi pelanggan","Hasil eksperimen"])
with prediction:
    st.subheader("Kontrak dan tagihan")
    a,b=st.columns(2)
    with a:
        tenure=st.number_input("Lama berlangganan (bulan)",min_value=0,value=6,step=1)
        contract=choose("Kontrak",["Month-to-month","One year","Two year"],"contract")
        payment=choose("Pembayaran",["Electronic check","Mailed check","Bank transfer (automatic)",
                                     "Credit card (automatic)"],"payment")
    with b:
        monthly=st.number_input("Tagihan bulanan",min_value=0.0,value=80.0,step=1.0)
        total=st.text_input("Total tagihan",value="480",help="Boleh kosong. Desimal dapat ditulis dengan koma.")
        paper=choose("Tagihan tanpa kertas",["Yes","No"],"paper")
    st.subheader("Layanan dan profil")
    a,b=st.columns(2)
    with a:
        internet=choose("Jenis internet",["Fiber optic","DSL","No"],"internet")
        phone=choose("Telepon",["Yes","No"],"phone")
        lines=choose("Beberapa saluran",["No","Yes"] if phone=="Yes" else ["No phone service"],"lines")
    with b:
        gender=choose("Jenis kelamin",["Female","Male"],"gender")
        senior=st.checkbox("Pelanggan lansia")
        partner=st.checkbox("Memiliki pasangan")
        deps=st.checkbox("Memiliki tanggungan")
    addon_labels=["Keamanan daring","Pencadangan daring","Perlindungan perangkat","Dukungan teknis",
                  "Televisi streaming","Film streaming"]
    active=st.multiselect("Layanan internet tambahan",addon_labels,disabled=internet=="No",
                          help="Pilih setiap layanan yang aktif.")
    addon_values={key:("No internet service" if internet=="No" else "Yes" if name in active else "No")
                  for key,name in zip(INTERNET_ADDONS,addon_labels)}
    profile={"gender":gender,"SeniorCitizen":int(senior),"Partner":"Yes" if partner else "No",
             "Dependents":"Yes" if deps else "No","tenure":tenure,"PhoneService":phone,
             "MultipleLines":lines,"InternetService":internet,"Contract":contract,
             "PaperlessBilling":paper,"PaymentMethod":payment,"MonthlyCharges":monthly,
             "TotalCharges":total.strip().replace(",","."),**addon_values}
    if st.button("Hitung prediksi",type="primary"):
        try:
            frame=pd.DataFrame([profile],columns=RAW)
            label=int(pipe.predict(frame)[0])
            value=float(positive_score(pipe,frame)[0])
            st.subheader("Hasil prediksi")
            st.metric("Kelas prediksi","Berpotensi berhenti" if label else "Tetap berlangganan")
            if meta["score_type"]=="signed_margin":
                st.write("Margin keputusan kelas churn",fmt(value))
                st.caption("Margin positif mendukung kelas churn. Besarnya margin belum dikalibrasi sebagai peluang.")
            else:
                st.write("Skor kelas churn",fmt(value))
                st.caption("Skor berasal dari pengklasifikasi. Kalibrasi probabilitas pada pelanggan nyata belum diuji.")
            if not profile["TotalCharges"]:
                st.info("Total tagihan kosong diproses menggunakan aturan imputasi pada pipeline.")
            if profile["TotalCharges"] and ((tenure==0 and float(profile["TotalCharges"])>0) or
                                           (tenure>0 and float(profile["TotalCharges"])==0)):
                st.warning("Periksa kesesuaian lama berlangganan dan total tagihan.")
        except (ValueError,TypeError) as exc:
            st.error("Periksa isian profil. "+str(exc))
with comparison:
    st.subheader("Perbandingan pada data latih")
    st.write("Rerata F1 kelas churn dari lima lipatan yang sama. A memakai 19 fitur asli; B menambahkan lima fitur.")
    cv=pd.read_csv(ROOT/"results/metrics/cv_summary.csv")
    table=cv.pivot(index=["model","scenario"],columns="stage",values="f1").round(4)
    st.dataframe(table, width="stretch")
    st.subheader("Hasil model terpilih")
    st.write(f'{meta["model"]} · Skenario {meta["scenario"]} · 1.409 pelanggan data uji')
    cols=st.columns(3)
    for col,m,label in zip(cols,["f1","recall","precision"],["F1 churn","Sensitivitas","Presisi"]):
        col.metric(label,fmt(meta["holdout"][m]))
st.caption("Prototipe akademik • IBM Telco Customer Churn • Gunakan hasil sebagai pendukung analisis retensi.")

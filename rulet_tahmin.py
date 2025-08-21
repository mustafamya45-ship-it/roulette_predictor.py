
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Rulet Tahmin Uygulamasi")

st.title("Rulet Tahmin Uygulamasi")
st.write("Son cikan sayilari girin; uygulama basit trend analizi yapar.\n"
         "Uyari: Rulet sans oyunudur; bu uygulama sonuc garantilemez.")

def parse_numbers(s: str):
    out = []
    for x in s.split(","):
        x = x.strip()
        if x == "":
            continue
        if not x.lstrip("-").isdigit():
            continue
        n = int(x)
        if 0 <= n <= 36:
            out.append(n)
    return out

with st.form("girdi_formu"):
    default_input = "26, 16, 9, 28, 35, 25, 19, 32, 20, 6"
    numbers = st.text_area("Son sayilar (virgulle ayirin, en az 5, ideal 10-20):", default_input, height=80)
    submitted = st.form_submit_button("Tahmin Et")

if submitted:
    nums = parse_numbers(numbers)
    if len(nums) < 5:
        st.warning("En az 5 gecerli sayi girin.")
    else:
        reds = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
        blacks = {2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35}

        renkler = ["Kirmizi" if n in reds else "Siyah" if n in blacks else "Yesil" for n in nums]
        tek_cift = ["Tek" if n % 2 == 1 else ("Cift" if n != 0 else "0") for n in nums]
        bolge = ["1-18" if 1 <= n <= 18 else ("19-36" if 19 <= n <= 36 else "0") for n in nums]

        df = pd.DataFrame({"Sayi": nums, "Renk": renkler, "Tek/Cift": tek_cift, "Bolge": bolge})
        st.subheader("Analiz Tablosu")
        st.table(df)  # static table to reduce DOM churn

        renk_say = pd.Series(renkler).value_counts()
        tc_say = pd.Series(tek_cift).value_counts()
        bolge_say = pd.Series(bolge).value_counts()

        en_cok_renk = renk_say.idxmax()
        en_cok_tc = tc_say.idxmax()
        en_cok_bolge = bolge_say.idxmax()

        hot_numbers = pd.Series(nums).value_counts().nlargest(3).index.tolist()

        st.subheader("Ozet ve Oneri")
        st.write(f"Renk trendi: {en_cok_renk} ({int(renk_say[en_cok_renk])} / {len(nums)})")
        st.write(f"Tek/Cift: {en_cok_tc} ({int(tc_say[en_cok_tc])} / {len(nums)})")
        st.write(f"Bolge: {en_cok_bolge} ({int(bolge_say[en_cok_bolge])} / {len(nums)})")
        st.write(f"Hot numbers: {hot_numbers}")
        st.success(f"Oneri: {en_cok_bolge} + {en_cok_tc}; ozel sayilar -> {hot_numbers}")

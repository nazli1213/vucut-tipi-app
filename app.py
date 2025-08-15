import streamlit as st

st.set_page_config(page_title="Vücut Tipi Hesaplama", page_icon="🧮", layout="centered")
st.title("Vücut Tipi Hesaplama")
st.caption("Ölçüleri cm cinsinden girin. Min–maks kontrolleri otomatik uygulanır.")

with st.form("inputs", border=True):
    bel   = st.number_input("Bel çevresi (cm)",   min_value=40.0, max_value=200.0, step=0.5, format="%.1f")
    kalca = st.number_input("Kalça çevresi (cm)", min_value=40.0, max_value=300.0, step=0.5, format="%.1f")
    omuz  = st.number_input("Omuz çevresi (cm)",  min_value=40.0, max_value=200.0, step=0.5, format="%.1f")
    boy   = st.number_input("Boy (cm)",           min_value=100.0, max_value=220.0, step=0.5, format="%.1f")
    submitted = st.form_submit_button("Hesapla")

def classify(whr, shr, whtr):
    # Öncelik sırası:
    if shr >= 1.05 and whtr < 0.51:
        return "Ters Üçgen", "Omuzlar kalçadan geniş; üst gövde baskın."
    if whtr >= 0.51:
        return "Elma", "Göbek çevresi belirgin; üst gövde ağırlıklı."
    if whr <= 0.80 and (1.00 <= shr <= 1.04) and whtr <= 0.50:
        return "Kum Saati", "Bel belirgin, omuz ve kalça dengeli."
    if whr <= 0.80 and shr <= 0.99 and whtr <= 0.50:
        return "Armut", "Kalça omuzdan belirgin, bel de nispeten belirgin."
    return "Dikdörtgen", "Bel hattı orta belirgin; omuz-kalça dengesi düz."

if submitted:
    # HESAPLAMA (görünmüyor, sadece içeride kullanılıyor)
    whr  = round(bel / kalca, 2)
    shr  = round(omuz / kalca, 2)
    whtr = round(bel / boy, 2)

    # SADECE SONUÇ GÖRÜNSÜN
    tip, aciklama = classify(whr, shr, whtr)
    st.success(f"Vücut Tipin: **{tip}**")
    st.write(aciklama)

    # (Opsiyonel) Detayları gizli tut ama istenirse açılabilsin
    with st.expander("Detayları göster (oranlar ve eşikler)", expanded=False):
        st.markdown("**Oranlar**")
        st.write(f"- Bel/Kalça (WHR): **{whr}**")
        st.write(f"- Omuz/Kalça (SHR): **{shr}**")
        st.write(f"- Bel/Boy (WhtR): **{whtr}**")
        st.caption("Eşikler — WHR: ≤0.80 | 0.81–0.85 | ≥0.86 • SHR: ≤0.99 | 1.00–1.04 | ≥1.05 • WhtR: ≤0.45 | 0.46–0.50 | ≥0.51")

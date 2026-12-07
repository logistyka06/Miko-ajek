# Zapisujemy kod aplikacji do pliku app.py, aby można go było łatwo uruchomić w Streamlit
with open('app.py', 'w', encoding='utf-8') as f:
    f.write('''import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
import random

# --- KONFIGURACJA STRONY STREAMLIT ---
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")
st.title("🎅 Interaktywny Święty Mikołaj")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego po lewej stronie!")

# --- PANEL BOCZNY (st.sidebar) ---
st.sidebar.header("Ustawienia Mikołaja")

# 1. Kolor ubrania
kolor_stroju = st.sidebar.color_picker("Kolor ubrania (płaszcza i czapki)", "#D62828")

# 2. Styl/Rozmiar worka
styl_worka = st.sidebar.selectbox("Styl worka na prezenty", ["mały", "średni", "duży"], index=1)

# 3. Kolor brody i futerka
kolor_brody = st.sidebar.color_picker("Kolor brody i futerka", "#FFFFFF")

# 4. Rozmiar brody
rozmiar_brody_mnoznik = st.sidebar.slider("Rozmiar brody", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

# 5. Włosy
pokaz_wlosy = st.sidebar.checkbox("Dodaj włosy wychodzące spod czapki", value=True)

# Stałe parametry grafiki
kolor_tla = '#87CEFA'      # Jasnoniebieski
kolor_skory = '#FFE5D9'    # Beżowy
liczba_platkow = 70

# --- FUNKCJE RYSOWANIA ---
def narysuj_platek(ax, x, y, rozmiar):
    # Rysujemy płatek tylko poza obszarem twarzy i czapki
    if not (-2.6 < x < 2.6 and 0.2 < y < 4.8):
        ax.plot(x, y, marker='*', color='white', markersize=rozmiar, linestyle='none', zorder=1)

def narysuj_kolo(ax, x, y, promien, kolor, warstwa):
    kolo = plt.Circle((x, y), promien, color=kolor, zorder=warstwa)
    ax.add_patch(kolo)

# --- GENEROWANIE WYKRESU MATPLOTLIB ---
fig, ax = plt.subplots(figsize=(8, 8))

# 1. Tło
tlo = plt.Rectangle((-10, -10), 20, 20, color=kolor_tla, zorder=0)
ax.add_patch(tlo)

# 2. Płatki śniegu
random.seed(12)
for i in range(liczba_platkow):
    los_x = random.uniform(-9.5, 9.5)
    los_y = random.uniform(-9.5, 9.5)
    los_rozmiar = random.uniform(4, 12)
    narysuj_platek(ax, los_x, los_y, los_rozmiar)

# 3. Worek (promień zależny od wybranego stylu)
promien_worka = 1.2 if styl_worka == "mały" else (2.0 if styl_worka == "średni" else 2.8)
narysuj_kolo(ax, -3.4, -3.2, promien_worka, '#8B4513', 2)
wiazanie = plt.Polygon([[-4.0, -1.3], [-2.8, -1.3], [-3.4, -0.5]], color='#8B4513', zorder=2)
ax.add_patch(wiazanie)
ax.plot([-3.9, -2.9], [-1.3, -1.3], color='gold', linewidth=4, zorder=3)

# 4. Nogi i buty
ax.add_patch(plt.Rectangle((-1.8, -6.2), 1.1, 1.5, color=kolor_stroju, zorder=2))
ax.add_patch(plt.Rectangle((0.7, -6.2), 1.1, 1.5, color=kolor_stroju, zorder=2))
ax.add_patch(plt.Rectangle((-2.1, -7.0), 1.4, 0.9, color='black', zorder=3))
ax.add_patch(plt.Rectangle((0.7, -7.0), 1.4, 0.9, color='black', zorder=3))

# 5. Gruby brzuch
narysuj_kolo(ax, 0, -2.2, 3.6, kolor_stroju, 3)

# Ręce i mankiety
lewa_reka = plt.Polygon([[-2.8, -0.8], [-4.8, -2.6], [-4.0, -3.4], [-2.2, -1.8]], color=kolor_stroju, zorder=2)
prawa_reka = plt.Polygon([[2.8, -0.8], [4.8, -2.6], [4.0, -3.4], [2.2, -1.8]], color=kolor_stroju, zorder=2)
ax.add_patch(lewa_reka)
ax.add_patch(prawa_reka)
narysuj_kolo(ax, -4.4, -3.0, 0.65, kolor_brody, 3) # Mankiet lewy z kolorem futerka
narysuj_kolo(ax, 4.4, -3.0, 0.65, kolor_brody, 3)  # Mankiet prawy z kolorem futerka

# 6. Czarny pasek ze złotą klamrą
pasek = plt.Rectangle((-3.55, -2.7), 7.1, 0.9, color='black', zorder=4)
ax.add_patch(pasek)

klamra_zlota = plt.Rectangle((-0.8, -2.9), 1.6, 1.3, color='gold', zorder=5)
klamra_srodek = plt.Rectangle((-0.45, -2.55), 0.9, 0.6, color='black', zorder=6)
ax.add_patch(klamra_zlota)
ax.add_patch(klamra_srodek)

# 7. Duża biała broda (skalowana suwakiem)
base_promien_brody = 1.25 * rozmiar_brody_mnoznik
broda_wspolrzedne = [
    (-1.8, 0.5), (1.8, 0.5),
    (-1.9, -0.4), (1.9, -0.4),
    (-1.3, -1.3), (1.3, -1.3),
    (0.0, -1.8), (0.0, -0.6)
]
for bx, by in broda_wspolrzedne:
    narysuj_kolo(ax, bx, by, base_promien_brody, kolor_brody, 5)

# Włosy wychodzące spod czapki (opcjonalnie)
if pokaz_wlosy:
    # Rysujemy proste białe/szare koła jako bujne włosy po bokach głowy
    narysuj_kolo(ax, -1.6, 2.0, 0.7, kolor_brody, 3.8)
    narysuj_kolo(ax, 1.6, 2.0, 0.7, kolor_brody, 3.8)

# Twarz
twarz = Ellipse((0, 1.55), width=4.3, height=3.2, color=kolor_skory, zorder=4)
ax.add_patch(twarz)

# 8. Rumieńce, oczy i nos
narysuj_kolo(ax, -1.3, 1.15, 0.45, '#FF8FA3', 6)
narysuj_kolo(ax, 1.3, 1.15, 0.45, '#FF8FA3', 6)
narysuj_kolo(ax, -0.75, 1.9, 0.16, 'black', 6)
narysuj_kolo(ax, 0.75, 1.9, 0.16, 'black', 6)
narysuj_kolo(ax, 0, 1.45, 0.32, '#D62828', 6)

# 9. Czapka z białym otokiem i pomponem
czapka_trojkat = plt.Polygon([[-2.0, 2.7], [2.0, 2.7], [0.2, 5.3]], color=kolor_stroju, zorder=6)
ax.add_patch(czapka_trojkat)
otok_czapki = plt.Rectangle((-2.15, 2.35), 4.3, 0.7, color=kolor_brody, zorder=7) # Otok ma kolor futerka
ax.add_patch(otok_czapki)
narysuj_kolo(ax, 0.2, 5.4, 0.48, kolor_brody, 7) # Pompon ma kolor futerka

# Ustawienia wykresu
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
ax.axis('off')

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
''')
print("Plik app.py został pomyślnie wygenerowany!")

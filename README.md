# Analizator Date CSV cu PyQt5 📊

O aplicație desktop dezvoltată în **Python** pentru importul, vizualizarea și analiza seturilor de date CSV. Aplicația este construită folosind **PyQt5** pentru interfața grafică (GUI) și integrează **Pandas** pentru manipularea datelor, alături de **Matplotlib** pentru vizualizarea grafică a distribuțiilor.

Acest proiect a fost testat și optimizat pentru lucrul cu celebrul set de date *Iris Dataset*.

## ✨ Funcționalități Principale

* 📁 **Import CSV:** Încărcarea fișierelor CSV locale direct în aplicație prin intermediul unui dialog nativ al sistemului de operare.
* 📋 **Pre-vizualizare Date:** Afișarea primelor 15 rânduri din setul de date într-un tabel interactiv (`QTableWidget`).
* 📈 **Analiză Statistică:** Calcularea automată și afișarea metodelor statistice de bază pentru un atribut selectat (Medie, Minim, Maxim, Mediană).
* 📉 **Reprezentare Vizuală:** Generarea dinamică a unei histograme folosind `FigureCanvasQTAgg` din Matplotlib, care arată distribuția frecvențelor pentru coloana selectată.

## 🛠️ Tehnologii Utilizate

* **Python 3.x**
* **PyQt5** (pentru GUI)
* **Pandas** (pentru data frames și statistici)
* **Matplotlib** (pentru plotarea graficelor)

## 🚀 Instalare și Rulare

1. Clonează acest repository pe calculatorul tău.
2. Asigură-te că ai instalate dependențele necesare. Poți face acest lucru rulând:
   ```bash
   pip install pandas matplotlib PyQt5

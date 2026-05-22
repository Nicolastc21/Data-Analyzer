import sys
import pandas as pd

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from PyQt5.QtWidgets import (QApplication, QMainWindow, QFileDialog, 
                             QTableWidgetItem, QHeaderView, QVBoxLayout, QTableWidget)

from ui_mainwindow import Ui_MainWindow


class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = self.fig.add_subplot(111)
        super(MplCanvas, self).__init__(self.fig)
        self.setParent(parent)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.df = None

        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ui.tableWidget.setEditTriggers(QTableWidget.NoEditTriggers)

        self.canvas = MplCanvas(self, width=5, height=4, dpi=100)
        layout_grafic = QVBoxLayout(self.ui.groupBox_5)
        layout_grafic.addWidget(self.canvas)

        self.ui.import_btn.clicked.connect(self.incarca_fisier_csv)
        self.ui.calc_stats_btn.clicked.connect(self.analizeaza_si_ploteaza)

    def incarca_fisier_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Selectează un fișier CSV", "", 
            "Fișiere CSV (*.csv);;Fișiere Text (*.txt);;Toate fișierele (*)"
        )

        if file_path:
            try:
                nume_coloane = ["sepal length", "sepal width", "petal length", "petal width", "species"]
                self.df = pd.read_csv(file_path, header=None, names=nume_coloane)
                
                nume_fisier = file_path.split("/")[-1]
                self.ui.file_path_lbl.setText(f"Fișier: {nume_fisier}")
                self.ui.file_path_lbl.setStyleSheet("color: #4CAF50; font-weight: bold;")

                self.afiseaza_date_in_tabel()
                self.populeaza_combobox()

            except Exception as e:
                self.ui.file_path_lbl.setText("Eroare la citire fișier!")
                self.ui.file_path_lbl.setStyleSheet("color: red; font-weight: bold;")
                print(f"Eroare: {e}")

    def populeaza_combobox(self):
        self.ui.feature_cb.clear()
        
        feature_uri_iris = [
            "sepal length", 
            "sepal width", 
            "petal length", 
            "petal width",
            "species"
        ]
        
        self.ui.feature_cb.addItems(feature_uri_iris)

    def afiseaza_date_in_tabel(self):
        df_preview = self.df.head(15)
        
        self.ui.tableWidget.setColumnCount(len(df_preview.columns))
        self.ui.tableWidget.setRowCount(len(df_preview.index))
        self.ui.tableWidget.setHorizontalHeaderLabels(df_preview.columns)

        for i in range(len(df_preview.index)):
            for j in range(len(df_preview.columns)):
                valoare = str(df_preview.iloc[i, j])
                self.ui.tableWidget.setItem(i, j, QTableWidgetItem(valoare))

    def analizeaza_si_ploteaza(self):
        if self.df is None:
            self.ui.stats_lbl.setText("Te rog să imporți un fișier mai întâi!")
            return

        feature = self.ui.feature_cb.currentText()
        if not feature:
            return

        date_feature = self.df[feature].dropna()
        medie = date_feature.mean()
        minim = date_feature.min()
        maxim = date_feature.max()
        mediana = date_feature.median()

        rezultat_text = (f"Feature: {feature}\n"
                         f"------------------------\n"
                         f"Medie: {medie:.2f}\n"
                         f"Minim: {minim}\n"
                         f"Maxim: {maxim}\n"
                         f"Mediană: {mediana:.2f}")
        self.ui.stats_lbl.setText(rezultat_text)

        self.canvas.axes.cla() 
        self.canvas.axes.hist(date_feature, bins=20, color='#2196F3', edgecolor='black', alpha=0.8)
        self.canvas.axes.set_title(f'Distribuția valorilor: {feature}')
        self.canvas.axes.set_xlabel(feature)
        self.canvas.axes.set_ylabel('Frecvență')
        self.canvas.axes.grid(axis='y', linestyle='--', alpha=0.5) 
        
        self.canvas.draw() 

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
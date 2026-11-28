from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox, QPushButton
from PySide6.QtCore import Qt
from about_window import AboutWindow

class MainWidow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle('Heat Transfer')
        self.setGeometry(200, 200, 700, 420)

        self.about_window = AboutWindow()
   # Body 1
        self.title1 = QLabel('Body 1', self)
        self.title1.setGeometry(20, 20, 300, 30)
        self.title1.setObjectName('title')

        self.mass1_label = QLabel('Mass [kg]:', self)
        self.mass1_label.setGeometry(20, 60, 120, 30)
        self.mass1_input = QDoubleSpinBox(self)
        self.mass1_input.setGeometry(150, 60, 170, 30)
        self.mass1_input.setRange(0.01, 100000)
        self.mass1_input.setValue(100)

        self.c1_label = QLabel('Heat capacity [J/kg°C]:', self)
        self.c1_label.setGeometry(20, 100, 120, 30)
        self.c1_input = QDoubleSpinBox(self)
        self.c1_input.setGeometry(150, 100, 170, 30)
        self.c1_input.setRange(0.01, 100000)
        self.c1_input.setValue(0.15)

        self.temp1_label = QLabel('Temperature [°C]:', self)
        self.temp1_label.setGeometry(20, 140, 120, 30)
        self.temp1_slider = QSlider(Qt.Horizontal, self)
        self.temp1_slider.setGeometry(20, 175, 300, 30)
        self.temp1_slider.setRange(0, 500)
        self.temp1_slider.setValue(200)
        self.temp1_value = QDoubleSpinBox(self)
        self.temp1_value.setGeometry(150, 140, 170, 30)
        self.temp1_value.setReadOnly(True)
        self.temp1_value.setRange(0, 500)
        self.temp1_value.setValue(200)

        # Body 2
        self.title2 = QLabel('Body 2', self)
        self.title2.setGeometry(380, 20, 300, 30)
        self.title2.setObjectName('title')

        self.mass2_label = QLabel('Mass [kg]:', self)
        self.mass2_label.setGeometry(380, 60, 120, 30)
        self.mass2_input = QDoubleSpinBox(self)
        self.mass2_input.setGeometry(510, 60, 170, 30)
        self.mass2_input.setRange(0.01, 100000)
        self.mass2_input.setValue(100)

        self.c2_label = QLabel('Heat cap.:', self)
        self.c2_label.setGeometry(380, 100, 120, 30)
        self.c2_input = QDoubleSpinBox(self)
        self.c2_input.setGeometry(510, 100, 170, 30)
        self.c2_input.setRange(0.01, 100000)
        self.c2_input.setValue(0.15)

        self.temp2_label = QLabel('Temp [°C]:', self)
        self.temp2_label.setGeometry(380, 140, 120, 30)
        self.temp2_value = QDoubleSpinBox(self)
        self.temp2_value.setGeometry(510, 140, 170, 30)
        self.temp2_value.setReadOnly(True)
        self.temp2_value.setRange(0, 500)
        self.temp2_value.setValue(50)
        self.temp2_slider = QSlider(Qt.Horizontal, self)
        self.temp2_slider.setGeometry(380, 175, 300, 30)
        self.temp2_slider.setRange(0, 500)
        self.temp2_slider.setValue(50)







if __name__ == '__main__':
    app = QApplication()
    window = MainWidow()
    window.show()
    app.exec()
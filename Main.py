from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox, QPushButton
from PySide6.QtCore import Qt, QTimer
from about_window import AboutWindow
from graph_window import GraphWidow
from body import Body

class MainWidow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle('Heat Transfer')
        self.setGeometry(200, 200, 700, 420)

        self.about_window = AboutWindow()
        self.graph_window = GraphWidow(self)

        self.body1 = Body(100, 0.15, 200)
        self.body2 = Body(100, 0.15, 50)

        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.step)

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

        self.c1_label = QLabel('Heat cap.:', self)
        self.c1_label.setGeometry(20, 100, 120, 30)
        self.c1_input = QDoubleSpinBox(self)
        self.c1_input.setGeometry(150, 100, 170, 30)
        self.c1_input.setRange(0.01, 100000)
        self.c1_input.setValue(0.15)

        self.temp1_label = QLabel('Temp [°C]:', self)
        self.temp1_label.setGeometry(20, 140, 120, 30)
        self.temp1_value = QDoubleSpinBox(self)
        self.temp1_value.setGeometry(150, 140, 170, 30)
        self.temp1_value.setReadOnly(True)
        self.temp1_value.setRange(0, 200)
        self.temp1_slider = QSlider(Qt.Horizontal, self)
        self.temp1_slider.setGeometry(20, 175, 300, 30)
        self.temp1_slider.setRange(0, 200)
        self.temp1_slider.valueChanged.connect(self.slider1_moved)

        self.color1 = QLabel(self)
        self.color1.setGeometry(20, 208, 300, 22)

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
        self.temp2_value.setRange(0, 200)
        self.temp2_slider = QSlider(Qt.Horizontal, self)
        self.temp2_slider.setGeometry(380, 175, 300, 30)
        self.temp2_slider.setRange(0, 200)
        self.temp2_slider.valueChanged.connect(self.slider2_moved)

        self.color2 = QLabel(self)
        self.color2.setGeometry(380, 208, 300, 22)

        # Settings
        self.sigma_label = QLabel('Sigma:', self)
        self.sigma_label.setGeometry(20, 250, 120, 30)
        self.sigma_input = QDoubleSpinBox(self)
        self.sigma_input.setGeometry(150, 250, 170, 30)
        self.sigma_input.setDecimals(3)
        self.sigma_input.setValue(0.1)

        self.dt_label = QLabel('Time step [s]:', self)
        self.dt_label.setGeometry(380, 250, 120, 30)
        self.dt_input = QDoubleSpinBox(self)
        self.dt_input.setGeometry(510, 250, 170, 30)
        self.dt_input.setValue(1)

        # Buttons
        self.play_button = QPushButton('Play', self)
        self.play_button.setGeometry(20, 320, 200, 40)
        self.play_button.setCheckable(True)
        self.play_button.setObjectName('playButton')
        self.play_button.toggled.connect(self.toggle_simulation)

        self.graph_button = QPushButton('Graph', self)
        self.graph_button.setGeometry(250, 320, 200, 40)
        self.graph_button.clicked.connect(self.show_graph)

        self.about_button = QPushButton('ABOUT', self)
        self.about_button.setGeometry(480, 320, 200, 40)
        self.about_button.clicked.connect(self.show_about)

        self.temp1_slider.setValue(200)
        self.temp2_slider.setValue(50)

    def get_color(self, temp):
        if temp < 0:
            temp = 0
        if temp > 200:
            temp = 200
        red = int(temp / 200 * 255)
        blue = 255 - red
        return f'background-color: rgb({red}, 0, {blue}); border-radius: 6px;'

    def update_display(self):
        self.temp1_value.setValue(self.body1.temp)
        self.temp2_value.setValue(self.body2.temp)
        self.color1.setStyleSheet(self.get_color(self.body1.temp))
        self.color2.setStyleSheet(self.get_color(self.body2.temp))
    
    
    def slider1_moved(self, value):
            self.body1.temp = value
            self.update_display()

    def slider2_moved(self, value):
        self.body2.temp = value
        self.update_display()

    def read_inputs(self):
        self.body1.mass = self.mass1_input.value()
        self.body1.heatcap = self.c1_input.value()
        self.body2.mass = self.mass2_input.value()
        self.body2.heatcap = self.c2_input.value()


    def step(self):
        self.read_inputs()
        sigma = self.sigma_input.value()
        dt = self.dt_input.value()

        I1 = sigma * (self.body2.temp - self.body1.temp)
        I2 = sigma * (self.body1.temp - self.body2.temp)

        dQ1 = I1 * dt
        dQ2 = I2 * dt

        self.body1.add_heat(dQ1)
        self.body2.add_heat(dQ2)

        self.temp1_slider.blockSignals(True)
        self.temp2_slider.blockSignals(True)
        self.temp1_slider.setValue(round(self.body1.temp))
        self.temp2_slider.setValue(round(self.body2.temp))
        self.temp1_slider.blockSignals(False)
        self.temp2_slider.blockSignals(False)

        self.update_display()


    def toggle_simulation(self, checked):
        if checked:
            self.play_button.setText('Pause')
            self.timer.start()
        else:
            self.play_button.setText('Play')
            self.timer.stop()
    def show_about(self):
        self.about_window.show()

    def show_graph(self):
        self.graph_window.show()


if __name__ == '__main__':
    app = QApplication()
    with open('style.qss') as f:
        app.setStyleSheet(f.read())
    window = MainWidow()
    window.show()
    app.exec()
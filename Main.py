from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox, QPushButton
from PySide6.QtCore import Qt, QTimer
from about_window import AboutWindow
from graph_window import GraphWidow
from body import Body

class MainWidow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle('Heat Transfer')
        self.setGeometry(200, 200, 800, 520)

        self.about_window = AboutWindow()
        self.graph_window = GraphWidow(self)

        self.body1 = Body(100, 0.15, 200)
        self.body2 = Body(100, 0.15, 50)

        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self.step)

        self.time = 0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        # Body 1
        self.title1 = QLabel('Body 1', self)
        self.title1.setGeometry(90, 5, 170, 30)
        self.title1.setObjectName('title')

        self.temp1_slider = QSlider(Qt.Vertical, self)
        self.temp1_slider.setGeometry(40, 40, 30, 250)
        self.temp1_slider.setRange(0, 200)
        self.temp1_slider.valueChanged.connect(self.slider1_moved)

        self.body1_view = QLabel(self)
        self.body1_view.setGeometry(90, 40, 170, 250)
        self.body1_view.setAlignment(Qt.AlignCenter)

        self.mass1_label = QLabel('Mass [kg]:', self)
        self.mass1_label.setGeometry(90, 310, 80, 30)
        self.mass1_input = QDoubleSpinBox(self)
        self.mass1_input.setGeometry(175, 310, 125, 30)
        self.mass1_input.setRange(0.01, 100000)
        self.mass1_input.setValue(100)
        self.mass1_input.setValue(100)
        self.mass1_input.setSuffix(' kg')

        self.c1_label = QLabel('Heat cap.:', self)
        self.c1_label.setGeometry(90, 350, 80, 30)
        self.c1_input = QDoubleSpinBox(self)
        self.c1_input.setGeometry(175, 350, 125, 30)
        self.c1_input.setRange(0.01, 100000)
        self.c1_input.setValue(0.15)
        self.c1_input.setValue(0.15)
        self.c1_input.setSuffix(' J/kg°C')


        # Rod between the bodies
        self.rod = QLabel(self)
        self.rod.setGeometry(260, 150, 300, 40)
        self.rod.setStyleSheet('background-color: #9ca3af;')
        
        self.sigma_label = QLabel('Conductivity', self)
        self.sigma_label.setGeometry(340, 75, 140, 30)
        self.sigma_label.setAlignment(Qt.AlignCenter)
        self.sigma_input = QDoubleSpinBox(self)
        self.sigma_input.setGeometry(340, 120, 140, 30)
        self.sigma_input.setRange(0, 1000)
        self.sigma_input.setDecimals(2)
        self.sigma_input.setSuffix(' J/s°C')
        self.sigma_input.setValue(1)

        self.dt_label = QLabel('Time step [s]:', self)
        self.dt_label.setGeometry(340, 310, 140, 30)
        self.dt_label.setAlignment(Qt.AlignCenter)
        self.dt_input = QDoubleSpinBox(self)
        self.dt_input.setGeometry(340, 345, 140, 30)
        self.dt_input.setValue(1)

         # Body 2
        self.title2 = QLabel('Body 2', self)
        self.title2.setGeometry(560, 5, 170, 30)
        self.title2.setObjectName('title')

        self.body2_view = QLabel(self)
        self.body2_view.setGeometry(560, 40, 170, 250)
        self.body2_view.setAlignment(Qt.AlignCenter)

        self.temp2_slider = QSlider(Qt.Vertical, self)
        self.temp2_slider.setGeometry(750, 40, 30, 250)
        self.temp2_slider.setRange(0, 200)
        self.temp2_slider.valueChanged.connect(self.slider2_moved)

        self.mass2_label = QLabel('Mass [kg]:', self)
        self.mass2_label.setGeometry(560, 310, 80, 30)
        self.mass2_input = QDoubleSpinBox(self)
        self.mass2_input.setGeometry(645, 310, 120, 30)
        self.mass2_input.setRange(0.01, 100000)
        self.mass2_input.setValue(100)
        self.mass2_input.setValue(100)
        self.mass2_input.setSuffix(' kg')


        self.c2_label = QLabel('Heat cap.:', self)
        self.c2_label.setGeometry(560, 350, 80, 30)
        self.c2_input = QDoubleSpinBox(self)
        self.c2_input.setGeometry(645, 350, 125, 30)
        self.c2_input.setRange(0.01, 100000)
        self.c2_input.setValue(0.15)
        self.c2_input.setValue(0.15)
        self.c2_input.setSuffix(' J/kg°C')


        # Buttons
        self.play_button = QPushButton('Play', self)
        self.play_button.setGeometry(90, 440, 170, 40)
        self.play_button.setCheckable(True)
        self.play_button.setObjectName('playButton')
        self.play_button.toggled.connect(self.toggle_simulation)

        self.graph_button = QPushButton('Graph', self)
        self.graph_button.setGeometry(325, 440, 170, 40)
        self.graph_button.clicked.connect(self.show_graph)

        self.about_button = QPushButton('ABOUT', self)
        self.about_button.setGeometry(560, 440, 170, 40)
        self.about_button.clicked.connect(self.show_about)

        self.temp1_slider.setValue(200)
        self.temp2_slider.setValue(50)


    def get_color(self, temp):
        if temp < 0:
            temp = 0
        if temp > 200:
            temp = 200
        red = int(temp / 200 * 255)
        return (f'background-color: rgb({red}, 0, 0); color: white; '
                f'font-size: 20pt; font-weight: 700; border-radius: 6px;')


    def update_display(self):
        self.body1_view.setText(f'{self.body1.temp:.1f}°C')
        self.body2_view.setText(f'{self.body2.temp:.1f}°C')
        self.body1_view.setStyleSheet(self.get_color(self.body1.temp))
        self.body2_view.setStyleSheet(self.get_color(self.body2.temp))
    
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

    def record_point(self):
        self.time_history.append(self.time)
        self.body1_temp_history.append(self.body1.temp)
        self.body2_temp_history.append(self.body2.temp)


    def step(self):
        self.read_inputs()
        sigma = self.sigma_input.value()
        self.dt_input.setRange(0.01, 100)
        dt = self.dt_input.value()

        I1 = sigma * (self.body2.temp - self.body1.temp)
        I2 = sigma * (self.body1.temp - self.body2.temp)

        dQ1 = I1 * dt
        dQ2 = I2 * dt

        self.body1.add_heat(dQ1)
        self.body2.add_heat(dQ2)

        self.time = self.time + dt
        self.record_point()

        self.temp1_slider.blockSignals(True)
        self.temp2_slider.blockSignals(True)
        self.temp1_slider.setValue(round(self.body1.temp))
        self.temp2_slider.setValue(round(self.body2.temp))
        self.temp1_slider.blockSignals(False)
        self.temp2_slider.blockSignals(False)

        self.update_display()

    def toggle_simulation(self, checked):
        if checked:
            self.time = 0
            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []
            self.record_point()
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
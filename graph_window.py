from PySide6.QtWidgets import QApplication, QWidget, QComboBox, QPushButton, QMessageBox
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import csv
import os

class GraphWidow(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window
        self.drawn_bodies = []
        self.setWindowTitle('Graph Window')
        self.setGeometry(250, 250, 620, 360)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(10, 10, 440, 340)

        self.axes = self.figure.add_subplot(111)
        self.setup_axes()

        self.figure.set_facecolor('#0f172a')
        self.axes.set_facecolor('#1e293b')
        self.axes.tick_params(colors='#e2e8f0')
        self.axes.xaxis.label.set_color('#e2e8f0')
        self.axes.yaxis.label.set_color('#e2e8f0')
        for spine in self.axes.spines.values():
            spine.set_color('#334155')

        self.body_box = QComboBox(self)
        self.body_box.setGeometry(470, 20, 140, 30)
        self.body_box.addItems(['Body 1', 'Body 2'])

        self.draw_button = QPushButton('Draw', self)
        self.draw_button.setGeometry(470, 65, 140, 30)

        self.clear_button = QPushButton('Clear', self)
        self.clear_button.setGeometry(470, 110, 140, 30)

        self.export_button = QPushButton('Export to CSV', self)
        self.export_button.setGeometry(470, 155, 140, 30)

    def setup_axes(self):
        self.axes.set_title('Temperature vs Time')
        self.axes.set_xlabel('Time (s)')
        self.axes.set_ylabel('Temperature (°C)')
        self.axes.set_xlim(0, 1)
        self.axes.set_ylim(0, 1)

if __name__ == '__main__':
    app = QApplication()
    window = GraphWidow(None)
    window.show()
    app.exec()
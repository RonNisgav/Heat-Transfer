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
        self.setGeometry(250, 250, 620, 400)

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(10, 10, 440, 360)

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
        self.draw_button.clicked.connect(self.draw_graph)

        self.clear_button = QPushButton('Clear', self)
        self.clear_button.setGeometry(470, 110, 140, 30)
        self.clear_button.clicked.connect(self.clear_graph)

        self.export_button = QPushButton('Export to CSV', self)
        self.export_button.setGeometry(470, 155, 140, 30)
        self.export_button.clicked.connect(self.export_csv)

    def setup_axes(self):
        self.axes.set_title('Temperature vs Time')
        self.axes.set_xlabel('Time (s)')
        self.axes.set_ylabel('Temperature (°C)')
        self.axes.set_xlim(0, 1)
        self.axes.set_ylim(0, 1)

    def draw_graph(self):
        body_name = self.body_box.currentText()
        time_list = self.main_window.time_history

        if len(time_list) == 0:
            return
        if body_name in self.drawn_bodies:
            return

        if body_name == 'Body 1':
            temp_list = self.main_window.body1_temp_history
        else:
            temp_list = self.main_window.body2_temp_history

        self.axes.autoscale(True)
        self.axes.plot(list(time_list), list(temp_list), label=body_name)
        self.axes.legend()
        self.axes.grid(True)
        self.canvas.draw()
        self.drawn_bodies.append(body_name)

    def clear_graph(self):
        self.axes.clear()
        self.setup_axes()
        self.canvas.draw()
        self.drawn_bodies = []

    def export_csv(self):
        time_list = self.main_window.time_history
        temp1_list = self.main_window.body1_temp_history
        temp2_list = self.main_window.body2_temp_history

        if len(time_list) == 0:
            QMessageBox.warning(self, 'No data', 'Run the simulation first.')
            return

        filename = 'simulation_results.csv'
        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['Time (s)', 'Temperature 1 (°C)', 'Temperature 2 (°C)'])
                for i in range(len(time_list)):
                    writer.writerow([time_list[i], temp1_list[i], temp2_list[i]])
            os.startfile(os.path.abspath(filename))
        except OSError as error:
            QMessageBox.warning(self, 'Export failed', str(error))

if __name__ == '__main__':
    app = QApplication()
    window = GraphWidow(None)
    window.show()
    app.exec()
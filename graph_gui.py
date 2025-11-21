import sys
import h5py
import numpy as np
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QPushButton, QLineEdit, QLabel, 
    QComboBox, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import QTimer
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from dummy_data_mapping import MeasurementSystem  # your file

# ----------------- Graph Window -----------------
class GraphWindow(QMainWindow):
    def __init__(self, h5_file, x_field, y_field):
        super().__init__()
        self.setWindowTitle(f"{y_field} vs {x_field}")
        self.resize(600, 400)
        self.h5_file = h5_file
        self.x_field = x_field
        self.y_field = y_field

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Matplotlib figure
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        # Timer for live update
        self.timer = QTimer()
        self.timer.timeout.connect(self.plot_data)
        self.timer.start(1000)  # refresh every second

        self.plot_data()  # initial plot

    def plot_data(self):
        with h5py.File(self.h5_file, "r") as f:
            data = f["Data"][:]

        x = np.array([row[self.x_field] for row in data])
        y = np.array([row[self.y_field] for row in data])

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.plot(x, y, marker='o', linestyle='-')
        ax.set_xlabel(self.x_field)
        ax.set_ylabel(self.y_field)
        ax.set_title(f"{self.y_field} vs {self.x_field}")
        ax.grid(True)

        self.canvas.draw()

# ----------------- Main Window -----------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BL3 Mapping")
        self.resize(600, 500)

        self.ms = MeasurementSystem()

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Inputs
        input_layout = QHBoxLayout()
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Probe Depth (cm)")
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Probe Orientation")
        input_layout.addWidget(QLabel("Depth:"))
        input_layout.addWidget(self.input1)
        input_layout.addWidget(QLabel("Orientation:"))
        input_layout.addWidget(self.input2)
        layout.addLayout(input_layout)

        # Collect Data button
        self.collect_button = QPushButton("Collect Data")
        self.collect_button.clicked.connect(self.collect_data)
        layout.addWidget(self.collect_button)

        # Data Table button
        self.btn_data_table = QPushButton("Data Table")
        self.btn_data_table.clicked.connect(self.open_data_table)
        layout.addWidget(self.btn_data_table)

        # ComboBox for graph fields
        self.combo_x = QComboBox()
        self.combo_y = QComboBox()
        # list of fields from your HDF5 dataset
        fields = [
            'Probe Depth (cm)', 'Probe Orient.', 'Probe Temp (C)',
            'Readout Temp (C)', 'Bx (mT)', 'By (mT)', 'Bz (mT)'
        ]
        self.combo_x.addItems(fields)
        self.combo_y.addItems(fields)

        graph_layout = QHBoxLayout()
        
        graph_layout.addWidget(QLabel("Y-axis:"))
        graph_layout.addWidget(self.combo_y)
        graph_layout.addWidget(QLabel("X-axis:"))
        graph_layout.addWidget(self.combo_x)
        layout.addLayout(graph_layout)

        # Graph button
        self.btn_graph = QPushButton("Show Graph")
        self.btn_graph.clicked.connect(self.open_graph)
        layout.addWidget(self.btn_graph)

    def collect_data(self):
        depth = self.input1.text()
        orient = self.input2.text()
        try:
            depth = float(depth)
            orient = int(orient)
        except ValueError:
            print("Please enter valid numbers")
            return
        self.ms.call_measurement(depth, orient)

    def open_data_table(self):
        self.data_window = DataTableWindow(self.ms.file_name)
        self.data_window.show()

    def open_graph(self):
        x_field = self.combo_x.currentText()
        y_field = self.combo_y.currentText()
        self.graph_window = GraphWindow(self.ms.file_name, x_field, y_field)
        self.graph_window.show()

# ----------------- Data Table Window -----------------
class DataTableWindow(QMainWindow):
    def __init__(self, h5_file):
        super().__init__()
        self.setWindowTitle("Collected Data Table")
        self.resize(700, 400)
        self.h5_file = h5_file

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        self.table = QTableWidget()
        layout.addWidget(self.table)

        # Timer for live update
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_data)
        self.timer.start(1000)

        self.load_data()

    def load_data(self):
        with h5py.File(self.h5_file, "r") as f:
            data = f["Data"][:]

        self.table.setRowCount(len(data))
        self.table.setColumnCount(len(data.dtype.names))
        self.table.setHorizontalHeaderLabels(data.dtype.names)

        for row_idx, row in enumerate(data):
            for col_idx, name in enumerate(data.dtype.names):
                value = row[name]
                if isinstance(value, bytes):
                    value = value.decode()
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))

# ----------------- Run Application -----------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

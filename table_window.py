import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QPushButton, QLineEdit, QLabel, 
    QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import QTimer
import h5py
from dummy_data_mapping import MeasurementSystem  # your file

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

        # Setup a timer to refresh the table automatically
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_data)
        self.timer.start(1000)  # refresh every 1000 ms (1 second)

        self.load_data()  # initial load

    def load_data(self):
        with h5py.File(self.h5_file, "r") as f:
            data = f["Data"][:]

        self.table.setRowCount(len(data))
        self.table.setColumnCount(len(data.dtype.names))
        self.table.setHorizontalHeaderLabels(data.dtype.names)

        for row_idx, row in enumerate(data):
            for col_idx, name in enumerate(data.dtype.names):
                value = row[name]
                # decode bytes to string if needed
                if isinstance(value, bytes):
                    value = value.decode()
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BL3 Mapping")
        self.resize(600, 400)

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
        # Open the Data Table window
        self.data_window = DataTableWindow(self.ms.file_name)
        self.data_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

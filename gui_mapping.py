import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QComboBox, QLineEdit, QLabel
)

from dummy_data_mapping import MeasurementSystem

ms = MeasurementSystem()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BL3 Mapping")
        self.resize(600, 400)
        self.ms = MeasurementSystem()
        self.btn_data_table.clicked.connect(self.open_data_table)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # === Main vertical layout for entire window ===
        main_layout = QVBoxLayout(central_widget)

        # === Central area (middle) ===
        central_layout = QVBoxLayout()
        central_layout.addStretch()  # push inputs to vertical center

        # Input 1: Label + QLineEdit side by side
        input1_layout = QHBoxLayout()
        self.input1_label = QLabel("The position of probe:")
        self.input1 = QLineEdit()
        self.input1.setFixedWidth(120)
        input1_layout.addWidget(self.input1_label)
        input1_layout.addWidget(self.input1)
        input1_layout.addStretch()  # push inputs to left-middle
        central_layout.addLayout(input1_layout)

        # Input 2: Label + QLineEdit side by side
        input2_layout = QHBoxLayout()
        self.input2_label = QLabel("Probe orentation:")
        self.input2 = QLineEdit()
        self.input2.setFixedWidth(120)
        input2_layout.addWidget(self.input2_label)
        input2_layout.addWidget(self.input2)
        input2_layout.addStretch()
        central_layout.addLayout(input2_layout)
        

        # Collect Data button centered
        button_layout = QHBoxLayout()
        self.collect_button = QPushButton("Collect Data")
        self.collect_button.setFixedWidth(120)
        button_layout.addStretch()
        button_layout.addWidget(self.collect_button)
        button_layout.addStretch()
        central_layout.addLayout(button_layout)
        self.collect_button.clicked.connect(self.collect_data)


        central_layout.addStretch()  # push remaining space below
        main_layout.addLayout(central_layout)

        # === Bottom layout: Data Table button + ComboBox side by side ===
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()  # push widgets to center
        self.btn_data_table = QPushButton("Data Table")
        self.combo_options = QComboBox()
        self.combo_options.setFixedWidth(120)
        self.combo_options.addItems(["B_z vs z", "B_x vs z", "B_y vs z"])
        bottom_layout.addWidget(self.btn_data_table)
        bottom_layout.addWidget(self.combo_options)
        bottom_layout.addStretch()  # push widgets to center
        main_layout.addLayout(bottom_layout)

    def collect_data(self):
        value1 = float(self.input1.text())
        value2 = float(self.input2.text())
        self.ms.call_measurement(value1, value2 )

    def open_data_table(self):
        # Open the data table window
        self.data_table_window = DataTableWindow(self.ms.filename)
        self.data_table_window.show()
        




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

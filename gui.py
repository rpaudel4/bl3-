import sys
from PySide6.QtWidgets import (
    QLabel, QLineEdit, QApplication, QMainWindow,
    QVBoxLayout, QHBoxLayout, QComboBox, QWidget, QGridLayout,QPushButton
)
from PySide6.QtCore import Qt, QThread, QObject, Signal, Slot
from PySide6.QtGui import QIntValidator



import class_higher as read_set


read_set.open_serial()



Run1 = read_set.Run()

current_read = Run1.Read()


class Move_Signals(QObject):
    start = Signal()
    finished = Signal()
    update_pos = Signal(str)
    update_acc = Signal(str)
    update_dcc = Signal(str)
    update_vel = Signal(str)

class Move_Worker(QThread):
    def __init__(self):
        super().__init__()
        # print("Move Worker Initialized!")
        self.signals = Move_Signals()

    @Slot()
    def run(self):
        # print("Now Running!...")
        Run1.Motor_Move(self.signals)
        self.exit()







class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BL3 Motor")
        self.resize(600, 400)  
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.read_value = list(current_read)
        main_layout = QHBoxLayout(central_widget)


        self.set_value = [0, 92,92,1]
        #["Encoder Enable", "Holding Urrent Delay Time", "Drive Enable"]
        self.last_inputs = {
            "Encoder Enable": "",
            "Holding Urrent Delay Time": "",
            "Drive Enable": "",
            "Clock Ratio": "",
            "Clock Width" : "",
            "Encoder Deadband": "",
            "Jog Enable": "",
            "Limit Stop Mode":""
                }







        self.line_edits = []

        

        #  READ_layout
        read_layout = QVBoxLayout()
        self.pos_line_edit = self.create_horizontal_layout(read_layout, "Current Position", 0, True)
        self.acc_line_edit = self.create_horizontal_layout(read_layout, "Current Acceleration", 1, True)
        self.dcc_line_edit = self.create_horizontal_layout(read_layout, "Current Deceleration", 2, True)
        self.vel_line_edit = self.create_horizontal_layout(read_layout, "Current Velocity", 3, True)








        self.start_button = QPushButton("Start")
        self.start_button.setFixedWidth(100)
        start_button_layout = QHBoxLayout()
        start_button_layout.addStretch()
        start_button_layout.addWidget(self.start_button)
        start_button_layout.addStretch()
        self.start_button.clicked.connect(self.Move_Motor)
        read_layout.addLayout(start_button_layout)




        #read combobox
        combobox_layout = QHBoxLayout()
        self.combobox = QComboBox()
        self.combobox.setFixedWidth(150)
        self.combobox.addItems(["Internal Temperature","Clock Width", "Clock Ratio","Device Name","Holding Current", "Holding Current Delay Time", "Jog Enable",
            "Limit Stop Mode","Maximum Velocity","Moving Status","Moving to Position Status",
            "Motion Mode","Motor Run Current","Microstep Resolution",
            "Numeric Enable", "Position Maintenance Mode","Position Capture at Trip","Program Space","Serial Number", "Slew Axis","Encoder Enable", "Drive Enable", "Encoder Deadband",
             "Echo Mode",  
            "Stall Factor"])
        self.combobox.currentIndexChanged.connect(self.update_input_value) 
        combobox_layout.addWidget(self.combobox)

        self.input_field = QLineEdit()
        self.input_field.setReadOnly(True) 
        self.input_field.setFixedWidth(250)
        self.input_field.setText(str(read_set.read_internal_temperature()))
        combobox_layout.addWidget(self.input_field)
        combobox_layout.addStretch(1)

        read_layout.addLayout(combobox_layout)
        read_layout.addStretch(1) 




  


    






     

        # set_layout
        set_layout = QVBoxLayout()
        self.create_horizontal_layout(set_layout, "Set Position", 0, False)
        self.create_horizontal_layout(set_layout, "Set Acceleration", 1, False)
        self.create_horizontal_layout(set_layout, "Set Deceleration", 2, False)
        self.create_horizontal_layout(set_layout, "Set Velocity", 3, False)



        stop_button = QPushButton("Stop")
        stop_button.setFixedWidth(100)
        stop_button_layout = QHBoxLayout()
        stop_button_layout.addStretch()
        stop_button_layout.addWidget(stop_button)
        stop_button_layout.addStretch()
        stop_button.clicked.connect(self.handle_stop)
        set_layout.addLayout(stop_button_layout)

        # set_combobox
        set_combobox_layout = QHBoxLayout()
        self.set_combobox = QComboBox()
        self.set_combobox.setFixedWidth(150)
        self.set_combobox.addItems( ["Maximum Velocity", "Encoder Enable", "Holding Urrent Delay Time","Slew Axis", "Motor Run Current","Position Maintenance Mode",
            "Numeric Enable","Microstep Resolution","Drive Enable", "Clock Ratio", "Clock Width",
                                        "Encoder Deadband", "Jog Enable", "Limit Stop Mode"])
        set_combobox_layout.addWidget(self.set_combobox)

        self.set_input_field = QLineEdit()
        self.set_input_field.setFixedWidth(250)
        self.set_input_field.setPlaceholderText("Value")
        set_combobox_layout.addWidget(self.set_input_field)
        set_combobox_layout.addStretch(1)
        #self.set_combobox.currentTextChanged.connect(self.set_input_value)
        self.set_input_field.returnPressed.connect(self.handle_input_submit)

        self.set_combobox.currentTextChanged.connect(self.restore_last_input)

        set_layout.addLayout(set_combobox_layout)
        set_layout.addStretch(1)  

       
        main_layout.addLayout(read_layout)
        main_layout.addSpacing(20)  
        main_layout.addLayout(set_layout)


    def Move_Motor(self):
        Run1.Set(int(self.set_value[0]),int(self.set_value[1]),int(self.set_value[2]),int(self.set_value[3]))
        # Run1.Motor_Move()
        self.start_button.setEnabled(False)
        self.move_motor_update_thread = Move_Worker()
        self.move_motor_update_thread.signals.update_pos.connect(self.pos_line_edit.setText)
        self.move_motor_update_thread.signals.update_acc.connect(self.acc_line_edit.setText)
        self.move_motor_update_thread.signals.update_dcc.connect(self.dcc_line_edit.setText)
        self.move_motor_update_thread.signals.update_vel.connect(self.vel_line_edit.setText)
        self.move_motor_update_thread.signals.finished.connect(lambda: self.start_button.setEnabled(True))
        self.move_motor_update_thread.start()
        


    def create_horizontal_layout(self, parent_layout, label_text, value_index, read_only):
        
        horizontal_layout = QHBoxLayout()
        label = QLabel(label_text)
        line_edit = QLineEdit()
        line_edit.setFixedWidth(150)
        
        if read_only == True:
            line_edit.setReadOnly(True) 
            line_edit.setText(str(self.read_value[value_index]))
            
        else:
            line_edit.setText(str(self.set_value[value_index]))
            validator = QIntValidator()
            line_edit.setValidator(validator)
            line_edit.returnPressed.connect(lambda idx=value_index, le=line_edit: (self.update_set_value(idx, le.text()), self.focusNextChild()))



         
        horizontal_layout.addWidget(label)
        horizontal_layout.addWidget(line_edit)
        horizontal_layout.setSpacing(5)
        horizontal_layout.setAlignment(Qt.AlignLeft)
        parent_layout.addLayout(horizontal_layout)
        return line_edit


    def update_set_value(self, index, text):
        if text.strip():
            self.set_value[index] = int(text)
            print (self.set_value)



    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.handle_stop()


    def handle_stop(self):
        print ("It works")







    def handle_input_submit(self):
        selected  = self.set_combobox.currentText()
        user_input = (self.set_input_field.text())



        if selected == "Limit Stop Mode":
            enable = int(user_input)
            result = read_set.set_limit_stop_mode(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))



        if selected == "Jog Enable":
            enable = user_input.strip().lower() in ("true")
            result = read_set.set_jog_enable(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))



        if selected == "Encoder Deadband":
            enable = int(user_input)
            result = read_set.set_encoder_deadband(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))




        if selected == "Clock Width":
            enable = int(user_input)
            result = read_set.set_clock_width(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))




        if selected == "Clock Ratio":
            enable = float(user_input)
            result = read_set.set_clock_ratio(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))

        if selected == "Encoder Enable":
            enable = user_input.strip().lower() in ("true")
            result = read_set.set_encoder_enable(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))
            





        if selected == "Holding Urrent Delay Time":
            enable = int(user_input)
            result = read_set.set_holding_urrent_delay_time(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))
            

        if selected == "Drive Enable":
            enable = user_input.strip().lower() in ("true")
            result = read_set.set_drive_enable(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))

            

        if selected == "Maximum Velocity":
            enable = int( user_input)
            result = read_set.set_max_velocity((enable))
            self.last_inputs[selected] = (user_input)
            self.set_input_field.setText(str(user_input))


        if selected == "Slew Axis":
            enable = int( user_input)
            result = read_set.set_slew_axis((enable))
            self.last_inputs[selected] = (user_input)
            self.set_input_field.setText(str(user_input))

           

        if selected == "Motor Run Current":
            enable = int( user_input)
            result = read_set.set_motor_run_current((enable))
            self.last_inputs[selected] = (user_input)
            self.set_input_field.setText(str(user_input))

        if selected == "Position Maintenance Mode":
            enable = user_input.strip().lower() in ("true")
            result = read_set.set_position_maintenance_mode(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))


            
        if selected == "Numeric Enable":
            enable = user_input.strip().lower() in ("true")
            result = read_set.set_numeric_enable(enable)
            self.last_inputs[selected] = user_input
            self.set_input_field.setText(str(user_input))
            
        if selected == "Microstep Resolution":
            enable = int( user_input)
            result = read_set.set_microstep_resolution((enable))
            self.last_inputs[selected] = (user_input)
            self.set_input_field.setText(str(user_input))










    def restore_last_input(self, text):
        if text in self.last_inputs:
            #self.set_input_field.setText(self.last_inputs[text])
            last_value = self.last_inputs[text]
            self.set_input_field.setText(last_value)


 









    def update_input_value(self):
        selected = self.combobox.currentText()

        if selected == "Internal Temperature":
            self.input_field.setText(str(read_set.read_internal_temperature()))
            #print("ACC")

        elif  selected == "Device Name":
            self.input_field.setText(str(read_set.read_device_name()))

        elif  selected == "Drive Enable":
            self.input_field.setText(str(read_set.read_drive_enable()))

        elif  selected == "Encoder Deadband":
            self.input_field.setText(str(read_set.read_encoder_deadband()))

        elif  selected == "Clock Width":
            self.input_field.setText(str(read_set.read_clock_width()))



        elif  selected == "Clock Ratio":
            self.input_field.setText(str(read_set.read_clock_ratio())) 



        elif  selected == "Echo Mode":
            self.input_field.setText(str(read_set.read_echo_mode())) 

        elif  selected == " Holding Current":
            self.input_field.setText(str(read_set.read_Holding_Current())) 



        elif  selected == "Jog Enable":
            self.input_field.setText(str(read_set.read_jog_enable())) 



        elif  selected == "Moving Status":
            self.input_field.setText(str(read_set.read_moving_status())) 


        elif  selected == "Stall Factor":
            self.input_field.setText(str(read_set.read_stall_factor()))


        elif  selected == "Holding Current Delay Time": 
            self.input_field.setText(str(read_set.read_holding_current_delay_time()))


        elif  selected == "Encoder Enable":
            self.input_field.setText(str(read_set.read_encoder_enable()))

        elif  selected == "Limit Stop Mode":
            self.input_field.setText(str(read_set.read_limit_stop_mode()))

        elif selected == "Maximum Velocity":
            self.input_field.setText(str(read_set.read_max_velocity()))


        elif selected == "Serial Number":
            self.input_field.setText(str(read_set.read_serial_number()))


        elif selected == "Slew Axis":
            self.input_field.setText(str(read_set.read_slew_axis()))


            
        elif selected == "Motor Run Current":
            self.input_field.setText(str(read_set.read_motor_run_current()))

            
        elif selected == "Position Maintenance Mode":
            self.input_field.setText(str(read_set.read_position_maintenance_mode()))

            read_position_capture_at_trip

        elif selected == "Position Capture at Trip":
            self.input_field.setText(str(read_set.read_position_capture_at_trip()))

        elif selected == "Program Space":
            self.input_field.setText(str(read_set.read_program_space()))
            print(read_set.read_program_space())


        elif selected == "Numeric Enable":
            self.input_field.setText(str(read_set.read_numeric_enable()))

        elif selected == "Motion Mode":
            self.input_field.setText(str(read_set.read_motion_mode()))
            
        elif selected == "Moving to Position Status":
            self.input_field.setText(str(read_set.read_moving_to_position_status()))


        elif selected == "Microstep Resolution":
            self.input_field.setText(str(read_set.read_microstep_resolution()))



        





        




    











    











if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())







read_set.close_serial()

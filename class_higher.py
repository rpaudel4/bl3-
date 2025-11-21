import TMCMotorController as MTclass
import time



#print("Echo", MTclass.Read_Echo_Mode())
#print("Encoder", MTclass.Read_Encoder_Enable())


def open_serial():
    return MTclass.Open()



def close_serial():
    return MTclass.Close()






class Run:
    def __init__(self):
        # Initialize the MotorControl object
        self.Position = MTclass.Read_Position_Counter()
        self.Acceleration = MTclass.Read_Acceleration()
        self.Deceleration = MTclass.Read_Deceleration()
        self.Velocity = MTclass.Read_Velocity()



        self.Defult_values = {
            'A' : 2500,
            'D' : 100000,


            'WT' : 80



        }

    def Read(self):
    	self.Position = MTclass.Read_Position_Counter()
    	self.Acceleration = MTclass.Read_Acceleration()
    	self.Deceleration = MTclass.Read_Deceleration()
    	self.Velocity = MTclass.Read_Velocity()
    	return(self.Position, self.Acceleration, self.Deceleration, self.Velocity)

    def Set(self, MA, A, D, VI): #mnemonic from mcode manual
        self.MA = MA
        self.A = A
        self.D = D
        self.VI = VI
       

        if(MA == self.Position):
            print("Motor is already at the target position")
        return(self.MA, self.A, self.D)


    def Warning(self):
        curent_temp = MTclass.Read_Internal_Temperature()
        critical_temp = MTclass.Read_Warning_Temperature()
        if curent_temp > critical_temp:
            print("Critical temp, reached of device not of MOTOR")
            return True  # Return True if warning is triggered
        return False



    def flags(self):
        stall_flag = MTclass.Read_Stall_Flag()







    def Motor_Move(self,signals):
        # print("Motor_Move() Started!")
        MTclass.Set_Initial_Velocity(self.VI)
        MTclass.Move_Absolute(self.MA)
        starting_position = self.Position

        target_position = self.MA
        time.sleep(.1)
        current_position = starting_position

        self.pos = starting_position
        self.acc = MTclass.Read_Acceleration()
        self.acc = MTclass.Read_Acceleration()
        self.dcc = MTclass.Read_Deceleration()
        self.vel = MTclass.Read_Velocity()


        # print("Entering While Loop...")
        while abs(current_position - target_position) > 1:  # Loop until motor is close to target
            current_position = MTclass.Read_Position_Counter()
            temp_warning = Warning(self)

            if(abs(current_position-starting_position)<0.2*abs(target_position)):
                MTclass.Set_Acceleration(self.A)
                #self.acc = MTclass.Read_Acceleration()
                #print("acc",current_position, MTclass.Read_Acceleration())
            elif(abs(0.2*target_position)<abs(current_position)<abs(0.8*target_position)):
                MTclass.Set_Acceleration(92)
                #self.dcc = MTclass.Read_Deceleration()
                
                #print("con",current_position, MTclass.Read_Acceleration()) # first accelerate and start decelerating 
            elif abs(current_position - starting_position) >= 0.8 * abs(target_position) :
                MTclass.Set_Deceleration(self.D)
                #self.dcc = MTclass.Read_Deceleration()
                #print("dcc", current_position, MTclass.Read_Acceleration())
            time.sleep(0.05)
            self.pos = MTclass.Read_Position_Counter()
            self.acc = MTclass.Read_Acceleration()
            self.dcc = MTclass.Read_Deceleration()
            self.vel = MTclass.Read_Velocity()
            #print(self.pos, self.acc, self.dcc)
            signals.update_pos.emit(str(self.pos)) 
            signals.update_acc.emit(str(self.acc))
            signals.update_dcc.emit(str(self.dcc))
            signals.update_vel.emit(str(self.vel))
        # print("Exited While Loop!")
        signals.finished.emit()

        return(self.pos, self.acc, self.dcc, self.vel)






MA_value = 100 #int(input("Enter the target position = "))
A_value = 92#int(input("Enter the desire Acceleration = "))
D_value = 92#int(input("Enter the desire Deceleration = "))
VI_value = 1


        
  
# Required to run when used class
#motor_control = Run()





#motor_control.Set(MA_value, A_value, D_value, VI_value)

#motor_control.Motor_Move()

#MTclass.Wait_For_Move()
#MTclass.Move_Absolute(00)
#MTclass.Wait_For_Move()
#print("Motor Read:", motor_control.Read())

# Move this line of code after all operations are complete


def read_clock_ratio():
    return MTclass.Read_Clock_Ratio()

def set_clock_ratio(enable):
    return MTclass.Set_Clock_Ratio(enable)






def read_clock_width():
    return MTclass.Read_Clock_Width()

def set_clock_width(enable):
    return MTclass.Set_Clock_Width(enable)





def read_drive_enable():
    return MTclass.Read_Drive_Enable()

def set_drive_enable(enable):
    return MTclass.Set_Drive_Enable(enable)




def read_encoder_enable():
    return MTclass.Read_Encoder_Enable()

def set_encoder_enable(enable):
    return MTclass.Set_Encoder_Enable(enable)




def read_encoder_deadband():
    return MTclass.Read_Encoder_Deadband()

def set_encoder_deadband(enable):
    return MTclass.Set_Encoder_Deadband(enable)





def  read_holding_current_delay_time():
    return MTclass.Read_Holding_Current_Delay_Time()

def set_holding_urrent_delay_time(delay):
    return  MTclass.Set_Holding_Current_Delay_Time(delay)




def read_jog_enable():
    return MTclass.Read_Jog_Enable()

def set_jog_enable(enable):
    return MTclass.Set_Jog_Enable( enable)






def read_limit_stop_mode():
    return  MTclass.Read_Limit_Stop_Mode()

def set_limit_stop_mode(enable):
    return  MTclass.Set_Limit_Stop_Mode(enable)




def read_max_velocity():
    return MTclass.Read_Max_Velocity()

def set_max_velocity(V):
    return MTclass.Set_Max_Velocity(V)





def read_slew_axis():
    return MTclass.Read_Slew_Axis()

def set_slew_axis(V):
    return MTclass.Set_Slew_Axis(V)

    


def read_motor_run_current():
    return MTclass.Read_Motor_Run_Current()

def set_motor_run_current(V):
    return MTclass.Set_Motor_Run_Current(V)




def read_position_maintenance_mode():
    return MTclass.Read_Position_Maintenance_Mode()

def set_position_maintenance_mode(V):
    return MTclass.Set_Position_Maintenance_Mode(V)



def read_numeric_enable():
    return MTclass.Read_Numeric_Enable()

def set_numeric_enable(V):
    return MTclass.Set_Numeric_Enable(V)




def read_microstep_resolution():
    return MTclass.Read_Microstep_Resolution()
    
def set_microstep_resolution(V):
    return MTclass.Set_Microstep_Resolution(V)








def import_all_params_from_file():
    return MTclass.Import_All_Params_From_File()

#print (import_all_params_from_file())



def read_device_name():
    return MTclass.Read_Device_Name()


def read_echo_mode():
    return MTclass.Read_Echo_Mode()



def read_internal_temperature():
    return MTclass.Read_Internal_Temperature()


def read_moving_status():
    return MTclass.Read_Moving_Status()
    

def read_motion_mode():
    return MTclass.Read_Motion_Mode()

    
def read_moving_to_position_status():
    return MTclass.Read_Moving_To_Position_Status()

def read_position_capture_at_trip():
    return MTclass.Read_Position_Capture_At_Trip()

def read_program_space():
    return MTclass.Read_Program_Space()

    Read_Program_Space


def read_stall_factor():
    return MTclass.Read_Stall_Factor()

def read_serial_number():
    return MTclass.Read_Serial_Number()












def Set_Escape_Mode1():
    return MTclass.Set_Escape_Mode(1)


















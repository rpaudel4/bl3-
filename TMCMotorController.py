#Mandatory
import serial
import re
import os
import datetime
from tkinter import Tk     # from tkinter import Tk for Python 3.x
from tkinter.filedialog import askopenfilename
import re



#Needed For Testing
import time

MAX_ENCODER_POSITON = 5000
MIN_ENCODER_POSITON = 0

global Ser
global Pos
global Echo
Echo = True
Ser = None
Pos = 0

global EM

EMreg = re.compile(r"(\d)")

# Function Types:
# - Read: Queries the current value of a variable. This reads the value from volatile memory.
# - Set: Overwrites the current variable value in volitile memory (RAM). 
# Values on power up are loaded from non-volatile memory (NVRAM). 
# Calling the save function is required in order to save the current values in RAM to NVRAM. Keep in mind that the save function saves ALL changed values, not just the most recently changed.
# Write useful default settings to file in order to keep a record of settings.


#  Default Readable Settings Provided by Thermionics
#   These settings are intended as a default initialization of the variables and as a duplicate
#   record of the original settings. These settings are overridden by reading the variable
#   values that are set in NVE ram, and when updating the values using write commands. A  
#   The Open() function should call the read all command in order to update these values
#   at each startup.
# region
A = 2500       # Acceleraton
BD = 96        #
BP = [0, 0]    #
BY = 0         #
C1 = 0         #
C2 = 0         #
CE = 1         #
CK = 0         #
CM = 0         #
CR = 1.000     #
CW = 10        #
D1 = 0         #
D2 = 0         #
D3 = 0         #
D4 = 0         #
D5 = 0         #
D9 = 0         #
D10 = 0        #
D11 = 0        #
D12 = 0        #
D = 100000     #
DB = 10        #
DE = 1         #
DG = 1         #
DN = "1"       #
EE = 1         #
EF = 0         #
EL = 100       #
EM = 0         #
ER = 0         #
ES = 1         #
FC = 0         #
FM = 2         #
HC = 15        #
HT = 500       #
I1 = 1         #
I2 = 1         #
I3 = 1         #
I4 = 1         #
I5 = 527       #
I6 = 1         #
I9 = 0         #
I10 = 0        #
I11 = 0        #
I12 = 0        #
IF = 0         #
IH = 15        #
IL = 11        #
IN = 251       # 
IT = 17        #
JE = 0         #
LK = 0         #
LM = 1         #
MD = 'SL'        #
MP = 0         #
MS = 256       #
MT = 0         #
MV = 0         #
NE = 1         #
P = 0          #
PC = 0         #
PM = 0                  #
PW = [204, 95, 170, 2]  #
PY = 0                  #
QD = 0                  #
R1 = 0                  #
R2 = 0                  #
R3 = 0                  #
R4 = 0                  #
RC = 100                #
S1 = [2, 1, 0]          #
S2 = [3, 1, 0]          #
S3 = [1, 0, 1]          #
S4 = [4, 1, 0]          #
S5 = [9, 0]             #
S7 = [34, 0]            #
S8 = [34, 0]            #
S9 = [0, 0, 0]          #
S10 = [0, 0, 0]         #
S11 = [0, 0, 0]         #
S12 = [0, 0, 0]         #
S13 = [60, 0]           #
SF = 15                 #
SM = 1                  #
ST = 0                  #
TC = 0                  #
TE = 0                  #
TI = [0, 0]             #
TP = [0, 0]             #
TR = [0, 0, 0]          #
TT = [0, 0]             #
V = 0                   #
VC = 0                  #
VI = 8                  #
VM = 1000               #
VR = 3.015              #
WT = 80                 #
# endregion


ErrorDict = {
6: "(I/O error) An I/O is already set to this type. Applies to non-General Purpose I/O.",
8: "(I/O error) Tried to set an I/O to an incorrect I/O type.",
9: "(I/O error) Tried to write to I/O set as Input or is \“TYPED\”.",
10: "(I/O error) Illegal I/O number.",
11: "(I/O error) Incorrect CLOCK type.",
12: "(I/O error) Illegal Trip / Capture",
20: "(Data error) Tried to set unknown variable or flag. Trying to set an undefined variable of flag. Also could be a typo.",
21: "(Data error) Tried to set an incorrect value. Many variables have a range such as the Run Current (RC) which is 1 to 100%. As an example, you cannot set the RC to 110%.",
22: "(Data error) VI is set greater than or equal to VM. The Initial Velocity is set equal to, or higher than the Maximum Velocity. VI must be less than VM.",
23: "(Data error) VM is set less than or equal to VI. The Maximum Velocity is set equal to, or lower than the Initial Velocity. VM must be greater than VI.",
24: "(Data error) Illegal data entered. Data has been entered that the device does not understand.",
25: "(Data error) Variable or flag is read only. Read only flags and variables cannot be set.",
26: "(Data error) Variable or flag is not allowed to be incremented or decremented. IC and DC cannot be used on variables or flags such as Baud and Version.",
27: "(Data error) Trip not defined.Trying to enable a trip that has not yet been defined.",
28: "(Data error) WARNING! Trying to redefine a program label or variable. This can be caused when you download a program over a program already saved. Before downloading a new or edited program, type <FD> and press ENTER to return the device to the Factory Defaults. You may also type <CP> and press ENTER to Clear the Program.",
29: "(Data error) Trying to redefine a built in command, variable or flag.",
30: "(Data error) Unknown label or user variable. Trying to Call or Branch to a Label or Variable that has not yet been defined.",
31: "(Data error) Program label or user variable table is full. The table has a maximum capacity of 22 labels and/or user variables.",
32: "(Data error) Trying to set a label (LB). You cannot name a label and then try to set it to a value. Example: Lable P1 (LB P1 ). The P1 cannot be used to set a variable such as P1=1000.",
33: "(Data error) Trying to SET an Instruction.",
34: "(Data error) Trying to Execute a Variable or Flag",
35: "(Data error) Trying to Print Illegal Variable or Flag",
36: "(Data error) Illegal Motor Count to Encoder Count Ratio",
37: "(Data error) Command, Variable or Flag Not Available in Drive",
38: "(Data error) Missing parameter separator",
39: "(Data error) Trip on Position and Trip on Relative Distance not allowed together",
40: "(Program error) Program not running. If HOLD (H) is entered in Immediate Mode and a program is not running.",
41: "(Program error) Stack overflow",
42: "(Program error) Illegal program address. Tried to Clear, List, Execute, etc. an incorrect Program ad- dress.",
43: "(Program error) Tried to overflow program stack. Calling a Sub-Routine or Trip Routine with no Re- turn.",
44: "(Program error) Program locked. User Programs can be Locked with the <LK> command. Once Locked, the program cannot be listed or edited in any way.",
45: "(Program error) Trying to Overflow Program Space.",
46: "(Program error) Not in Program Mode.",
47: "(Program error) Tried to Write to Illegal Flash Address",
48: "(Program error) Program Execution stopped by I/O set as Stop.",
60: "(Communication error) Not used",
61: "(Communication error) Trying to set illegal BAUD rate. The only Baud Rates accepted are those listed on the Properties Page of IMS Terminal. (4,800, 9,600, 19,200, 38,400, 115,200)",
62: "(Communication error) IV already pending or IF Flag already TRUE.",
63: "(Communication error) Character over-run. Character was received. Processor did not have time to process it and it was over-written by the next character.",
70: "(System error) FLASH Check Sum Fault",
71: "(System error) Internal Temperature Warning, 10C to Shutdown",
72: "(System error) Internal Over TEMP Fault, Disabling Drive",
73: "(System error) Tried to SAVE while moving",
74: "(System error) Tried to Initialize Parameters (IP) or Clear Program (CP) while Moving",
75: "(System error) Linear Overtemperature Error (For units without Internal Over Temp)",
80: "(Motion error) HOME switch not defined. Attempting to do a HOME (H) sequence but the Home Switch has not yet been defined.",
81: "(Motion error) HOME type not defined. The HOME (HM or HI) Command has been programmed but with no type or an illegal type. (Types = 1, 2, 3, or 4)",
82: "(Motion error) Went to both LIMITS and did not find home. The motion encroached both limits but did not trip the Home switch. Indicates a possible bad switch or a bad circuit.",
83: "(Motion error) Reached plus LIMIT switch. The LIMIT switch in the plus direction was tripped.",
84: "(Motion error) Reached minus LIMIT switch. The LIMIT switch in the minus direction was tripped.",
85: "(Motion error) MA or MR isn’t allowed during a HOME and a HOME isn’t allowed while the device is in motion.",
86: "(Motion error) Stall detected. The Stall Flag (ST) has been set to 1.",
87: "(Motion error) MDrive: In Clock Mode, JOG not allowed, Hybrid: Not allowed to change AS mode while calibrating",
88: "(Motion error) MDrive: Following error, Hybrid: Moves not allowed while calibration is in progress",
89: "(Motion error) MDrive: Reserved, Hybrid: Calibration not allowed while motion is in progress.",
90: "(Motion error) Motion Variables are too low switching to EE=1",
91: "(Motion error) Motion stopped by I/O set as Stop.",
92: "(Motion error) Position Error in Closed loop. motor will attempt tp position the shaft within the deadband, After failing 3 attempts Error 92 will be generated. Axis will continue to function normally.",
93: "(Motion error) MR or MA not allowed while correcting position at end of previous MR or MA.",
100: "(Hybrid error) Configuration test done, encoder resolution mismatch",
101: "(Hybrid error) Configuration test done, encoder direction incorrect",
102: "(Hybrid error) Configuration test done, encoder resolution and direction incorrect",
103: "(Hybrid error) Configuration not done, drive not enabled",
104: "(Hybrid error) Locked rotor",
105: "(Hybrid error) Maximum position count reached",
106: "(Hybrid error) Lead limit reached",
107: "(Hybrid error) Lag limit reached",
}


#param_files_path="/home/bl3user-admin/bl3/controls/testing/Paramfiles_BL3Motor"

#Unneeded Commands (Not Implemented):
"""
- AF (Hybrid flags)
- AS (Hybrid mode)
- AT (Reserved)
- BP (Break point)
- BR (Program branch)
- CA (Calibration mode)
- CB (Control bounds)
- CC (Calibration current)
- CF (Clear locked rotor fault)
- CK (Checksum enable)
- CL (Call subroutine)
- CM (Clock mode enable)
- CT (Calibration time)
- D1-D4 (Input switch debounce)
- D5 (Analog input filter)
- D9-D12 (Input switch debounce)
- DC (Decrement variable)
- E (End program)
- FD (Restore factory defaults)
- I1, I2, I3 and I4 (Read inputs 1, 2 ,3 or 4)
- I5 (Read analog input)
- I9, I10, I11 and I2 (Read inputs 9, 10, 11 or 12)
- IC (Increment variable)
- IF (Input variable pending)
- IL (Read inputs 1 - 4 as a group)
- IH (Read inputs 9 - 12 as a group)
- IN (Read inputs 1 - 4 and 9 - 12 as a group)
- IV (Input to variable)
- LD (Lead limits)
- LG (Lag limits)
- LK (Lock user program)
- LR (Locked rotor)
- LT (Locked rotor timeout)
- MF (Make up frequency)
- MU (Make up mode)
- OE (On error handler)
- PW (PWM confi guration)
- RT (Return from subroutine)
- S1, S2, S3, S4, S9, S10, S11, S12 (Setup I/O points 1 - 4 & 9 - 12)
- S5 (Set analog input)
- S7 & S8 (Setup clock I/O points)
- S13 (Setup capture input/trip output)
- SC (Start calibration)
- SS (System speed)
- SU (Execute program on power up)
- TA (Trip on Hybrid status)
- TD (Torque direction)
- TQ (Set torque)
- TS (Set torque speed)
- UG (Upgrade firmware)
- PR (Print specified data or text)
"""


### General Utility Functions (Private)

# UNTESTED
def _Error_Check():
    Read_Error_Flag()
    if(EF!=0):
        Read_Error()
        raise RuntimeError("TMCMotorController Error " + str(ER) + ": " + ErrorDict[ER])


# UNTESTED - Need to determine what EXACTLY each echo mode means... 0 seems understandable, my guess is that EM=1 echos back only the command not the data (e.g. "A=100" would echo "A"), EM=2 only returns values requested by print prompts, and EM=3 is like EM=0 except the echo comes after the repsonse

def _Send_Command(command:str=""):
    if not(isinstance(command,bytes)):
        raise TypeError("Command MUST Be A String Type!")
        
    global Ser
    global EM
    Read_Echo_Mode()
    Ser.write(command)


    barecommand = command.decode().strip("\n\r")
    # EM = 0, Echo all information back over communications line. CR/LF indicates command accepted (full duplex) (default).
    # EM = 1, Don’t echo the information, only send back prompt. CR/LF indicates command accepted (half duplex).
    # EM = 2, Does not send prompt, only responds to PRINT (PR) and LIST (L) commands.
    # EM = 3, Saves Echo in Print Queue then executes. Prints after command is terminated.
    if (EM == 0 or EM==3):
        echo = Ser.readline()
        echo = echo.decode().strip(">?\n\r")
        if( echo != barecommand):
            raise RuntimeError("Echo Mode EM=" + str(EM) + " did not detect agreement between command and echo -- Command:" + str(barecommand) + ", Echo: " + str(echo) )
    elif (EM==1):
        echo =Ser.readline()
        # echo = echo.decode().strip(">\n\r")
        # if( echo != command[0:1] + "\r"):
        #     raise RuntimeError("Echo Mode EM=" + str(EM) + " did not detect agreement between prompt and echo -- Prompt:" + str(command[0:1]) + ", Echo: " + str(echo) )
    _Error_Check()
    return 0
    
        
# UNTESTED
def _Read_Response(command= ""):
    if not(isinstance(command,bytes)):
        raise TypeError("Command MUST Be A String Type!")
        
    global Ser
    global EM
    response = ""

#    if (command!=b"PR EM\r" and command!=b"PR EF\r" and  command!=b"PR ER\r"):
    if (command!=b"PR EM\r"  and  command!=b"PR ER\r"):
        Read_Echo_Mode()

    barecommand = command.decode().strip("\n\r")

    Ser.write(command)

    # If the sent command is to determine the echo mode, read the echo mode in an echo-mode independent way, via a simple regex
    if (command==b"PR EM\r"):
        line = b""
        reading =True
        readcount = 0
        while reading:
            line = Ser.readline()
            if (EMreg.search(line.decode()) != None):
                EM = int(EMreg.search(line.decode()).groups()[0])
                if EM in [0,1,2,3]:
                    reading = False
            readcount+=1
            if readcount >4:
                reading=False
                raise RuntimeError("`PR EM' regex failed! Echo mode is indeterminate! All is lost!")
        return line
        
        
    # EM = 0, Echo all information back over communications line. CR/LF indicates command accepted (full duplex) (default).
    if (EM == 0):
        echo = Ser.readline()
        echo = echo.decode().strip(">?\n\r")
        if( echo != barecommand):
            raise RuntimeError("Echo Mode EM=" + str(EM) + " did not detect agreement between command and echo -- Command:" + str(barecommand) + ", Echo: " + str(echo) )
        response = Ser.readline()
    # EM = 1, Don’t echo the information, only send back prompt. CR/LF indicates command accepted (half duplex).
    elif (EM == 1):
        echo =Ser.readline()
        # if( echo != command[0:1] + b"\r"):
        #     raise RuntimeError("Echo Mode EM=" + str(EM) + " did not detect agreement between prompt and echo -- Prompt:" + str(command[0:1]) + ", Echo: " + str(echo) )
        response = Ser.readline()
    # EM = 2, Does not send prompt, only responds to PRINT (PR) and LIST (L) commands.
    elif (EM == 2):
        response = Ser.readline()
    # EM = 3, Saves Echo in Print Queue then executes. Prints after command is terminated.
    elif (EM == 3):
        response = Ser.readline()
        echo = Ser.readline()
        if( echo != command):
            raise RuntimeError("Echo Mode EM=" + str(EM) + " did not detect agreement between command and echo -- Command:" + str(command) + ", Echo: " + str(echo) )

    if (command!=b"PR EF\r" and  command!=b"PR ER\r"):
        _Error_Check()

    return response
    
    
    
# Resets the input buffer by reading 1000 bytes from the buffer - unfortunately reset_input_buffer() isn't functional
def _Reset_Input_Buffer():
    global Ser
    Ser.read(10000)



### General Utility Functions (Public)
### __________________________________

# Opens the USB serial port to the default location with the default communication settings
def Open(port='/dev/ttyUSB0', baud = 9600):
    global Ser
    
    Ser = serial.Serial(port,  baud, bytesize=serial.EIGHTBITS, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, timeout=0.1)
    

    _Error_Check()
    #REMOVE AFTER MOTOR IS MOUNTED!!!!!!
    # | | | | | | | | | | |
    # V V V V V V V V V V V
    DisableLimitSwitches()
    # ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^
    # | | | | | | | | | | |
    #REMOVE AFTER MOTOR IS MOUNTED!!!!!!

# Closes the serial port after restoring the limit switch settings
def Close():
    global Ser
    
    #REMOVE AFTER MOTOR IS MOUNTED!!!!!!
    # | | | | | | | | | | |
    # V V V V V V V V V V V
    RestoreLimitSwitches()
    # ^ ^ ^ ^ ^ ^ ^ ^ ^ ^ ^
    # | | | | | | | | | | |
    #REMOVE AFTER MOTOR IS MOUNTED!!!!!!
    
    
    Ser.close()

# Constantly checks MV and waits until it reads '0' before continuing
def Wait_For_Move():
    response = Read_Moving_Status()
    print("Waiting....")
    while(response):
        response = Read_Moving_Status()
    print("Done Waiting....")
    
# Constantly checks MP and waits until it reads '0' before continuing - How is this different from MV? Is it 1 UNTIL MT expires, regardless?
def Wait_For_Moving_To_Position():
    response = Read_Moving_To_Position_Status()
    print("Waiting....")
    while(response):
        response = Read_Moving_To_Position_Status()
    print("Done Waiting....")


### Communication Functions

# !!!!
# - A (acceleration)
# - Set acceleration
"""
Type: Variable
Description: The A Variable sets the acceleration rate when changing
velocity in steps per second2. If the A was set at 76800 per
second^2 the motor would accelerate at a rate of 76800 counts
per second, every second. If the maximum velocity was set at
768000 microsteps per second it would take 10 seconds to reach
maximum speed if VI=0.
Syntax: A=<mode>
Units: Steps/Sec^2 (EE=0), Counts/Sec^2 (EE=1)
Range: 91 to 1525878997 (Steps), 91 to 61035160 (Encoder Counts)
Default Default: 1000000(EE=0), 40000 (EE=1)
Usage: Program/Immediate, Read/Write
"""
# region
# TESTED
def Set_Acceleration(accel:int):

    if not (isinstance(accel,int)):
        raise TypeError("Acceleration should be an integer!!!")
    
    command = b""

    Read_Encoder_Enable()
    #Step Units (Steps/Sec^2)
    if(EE == 0 and accel >= 91 and accel <=1525878997):
        command = b"A=" + str(accel).encode() + b"\r"\
    #Encoder Units (Counts/Sec^2)
    elif(EE == 1 and accel >= 91 and accel <=61035160):
        command = b"A=" + str(accel).encode() + b"\r"
    else:
        if(EE == 0):
            raise ValueError("Currently in Steps units. Integer value expected between 91 to 1525878997 Steps/Sec^2.")
        elif(EE == 1):
            raise ValueError("Currently in Encoder units. Integer value expected between 91 to 61035160 Counts/Sec^2.")         
        else:
            raise ValueError("Unknown Encoder Enable (EE) Status - Units Unknown.")
    
    _Send_Command(command)

    
# TESTED
def Read_Acceleration():
    command = b"PR A\r"
    response = _Read_Response(command)
    A = int(response.split(b'\r')[0])
    return A
# endregion


# !!!!
# - AL (Retrieve all parameters)
# - Retrieve all parameters
"""
Type: Variable
Description: The AL variable is used with the PR (PRINT) instruction to print the
value/state of all variables and flags to the terminal program.
Syntax: PR AL
Usage: Immediate, Read
"""
# region

# UNTESTED
def Read_All_Params():
    command = b"PR AL\r"
    response = _Read_Response(command)
    lineidx=0
    try:
        while True:
            line = response.split(b'\r')[0].decode()
            print("|" + line + "|")
            if line!="":
                entries = re.split(r' = ', line)
                print(entries)
                Ser.write(entries[0] + "=" + entries[1] + "\r")
            else:
                break
            response = Ser.readline()
    except KeyboardInterrupt:
        return
        
# UNTESTED
def Read_All_Params_To_File(filename_prefix):

    if not (isinstance(filename_prefix,str)):
        raise TypeError("Filename Prefix Must Be A String!!!")
        
    command = b"PR AL\r"
    response = _Read_Response(command)
    lineidx=0
    timestring = str('{date:%Y-%m-%d_%H:%M:%S}.txt'.format( date=datetime.datetime.now()))
    print(timestring)
    try:    
        with open(os.path.join(param_files_path, filename_prefix + ".csv"),"w") as f:
            while True:
                line = response.split(b'\r')[0].decode()
                print("|" + line + "|")
                if line!="":
                    entries = re.split(r' = ', line)
                    print(entries)
                    f.write(entries[0] + "\t" + entries[1] + "\n")
                else:
                    break
                response = Ser.readline()
    except KeyboardInterrupt:
        return

#!!!
# UNTESTED
def Import_All_Params_From_File():
    Tk().withdraw() # we don't want a full GUI, so keep the root window from appearing
    filename = askopenfilename() # show an "Open" dialog box and return the path to the selected file
    print(filename)
    
    lineidx=0
    try:    
        with open(filename,"r") as f:
            while True:
                line = f.readline().split(b'\r')[0].decode()
                print(line)
                if line!="":
                    entries = re.split(r' \t ', line)
                    print(entries)
     
                    # ... DO SOMETHING WITH ENTRIES
                    # NEED TO SET THE VARIABLES VARIABLES THAT ARE READ IN
                else:
                    break
    except KeyboardInterrupt: 
        return
# endregion

#!!!!
# - BD (Communications BAUD rate)
# - Set communications BAUD rate
"""
Description: This variable sets the baud rate for serial communications with the
MCode device. It sets the rate for the RS-422/485 interface. The
baud rate is set by indicating the first two digits of the desired rate
as shown in the range section below.
In order for the new BAUD rate to take effect, the user must issue
the S (SAVE) instruction and then reset the device. When the
MCode device is reset, it will communicate at the new BAUD rate.
Syntax: BD=<mode>
Units: Bits/second
Range: 48, 96, 19, 38, 11
Modes:
- 48: 4800 bps
- 96: 9600 bps (default)
- 19: 19200 bps
- 38: 38400 bps
- 11: 115200 bps - Not recommended for party mode communications configurations.
Default: 96 (9600 bps)
Usage: Program/Immediate, Read/Write
"""
# region

#!!!
#  UNTESTED
def Set_Baud_Rate(rate:int):

    if not (isinstance(rate,int)):
        raise TypeError("Baud Rate should be an integer from the following options: '48': 4800 bps, '96': 9600 bps, '19': 19200 bps, '38': 38400 bps, '11': 115200 bps")
    command=b""
    if(rate in [48,96,19,38,11]):
        command = b"BD=" +  str(rate).encode() + b"\r"
    else:
        raise ValueError("Integer value expected. Acceptable options: '48': 4800 bps, '96': 9600 bps, '19': 19200 bps, '38': 38400 bps, '11': 115200 bps")
    if(command!=b""):
        _Send_Command(command)
        BD = rate

#!!!
# UNTESTED
def Read_Baud_Rate():
    command = b"PR BD\r"
    response = _Read_Response(command)
    BD = int(response.split(b'\r')[0])
    return BD

# endregion

#!!!!
# -  BY (Program executing)
# - Busy (program executing)
"""
Type: Status flag
Description: The BY flag will indicate the status of program execution
Syntax: PR BY
Response: 0 - No programs running, 1 - program executing
Default: 0
Usage: Immediate, Read only
"""
# region

# TESTED
def Read_Busy():
    command = b"PR BY\r"
    response = _Read_Response(command)
    busy = int(response.split(b'\r')[0])
    return busy
    
# TESTED
def Wait_For_Program_Execution():
    busy = Read_Busy()
    while busy == 1:
        busy = Read_Busy()  
        time.sleep(0.1)
# endregion


##!!!!
# MAYBE NOT NEEDD
## - C1 (Counter 1)
## -  Counter 1 (position counter)
#"""
#Type: Variable
#Description: This variable contains the count of the clock pulses generated by the MCode compatible device. Counter 1 may be preset if necessary
#Syntax: C1=<steps>
#Units: Motor steps
#Range: -2147483648 to +2147483647
#Default: 0
#Usage Program/Immediate, Read/Write
#"""
## region
##!!! add warning or lock to prevent unintended changes - effectively re-homes the counter
#def Set_Position_Counter(newc1pos:int):
#   global Ser
#   if(newc1pos >= -2147483648 and newc1pos <= 2147483647):
#       Ser.write(b"C1=" +  str(newc1pos).encode() + b"\r") 
#       _Reset_Input_Buffer()   
#       BD = rate       
#   else:
#       raise ValueError("Position Counter should be set to integer in the range -2147483648 to +2147483647.")          
#
#
##!!!   
## UNTESTED
#def Read_Position_Counter():
#   global Ser
#   Ser.write(b"PR C1\r")   
#   echo = Ser.readline()
#   c1pos = int(Ser.readline().split(b'\r')[0])
#   C1 = c1pos
#   return c1pos
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - C2 (Counter 2)
## -  Counter 2 (encoder counter)
#"""
#Type: Variable
#Description: This variable contains the encoder edge count received by the MCode compatible device. Counter 1 may be preset if necessary
#Syntax: C2=<counts>
#Units: Encoder counts
#Range: -2147483648 to +2147483647
#Default: 0
#Usage: Program/Immediate, Read/Write
#"""
## region
##!!! add warning or lock to prevent unintended changes - effectively re-homes the counter
#def Set_Encoder_Counter(newc2pos:int):
#   global Ser
#   if(newc1pos >= -2147483648 and newc1pos <= 2147483647):
#       Ser.write(b"C2=" +  str(newc2pos).encode() + b"\r") 
#       _Reset_Input_Buffer()   
#       BD = rate       
#   else:
#       raise ValueError("Encoder Counter should be set to integer in the range -2147483648 to +2147483647.")           
#
#
##!!!   
## UNTESTED
#def Read_Position_Counter():
#   global Ser
#   Ser.write(b"PR C2\r")   
#   echo = Ser.readline()
#   c2pos = int(Ser.readline().split(b'\r')[0])
#   C2 = c2pos
#   return c2pos
#
## endregion


#!!!!
## MAYBE NOT NEEDED - Need to determine if escape character can be sent via serial
## - CE (Software reset enable)
## - Software reset enable (CTRL+C)
#"""
#Type: Setup flag
#Description: This setup flag will configure the device to respond or not respond to a CTRL+C software reset.
#Syntax: CE=<mode>
#Range: 0 - 2
#Modes:
#- 0: Disables CTRL+C response
#- 1: Enables CTRL+C response (default)
#- 2: Is addressable in party mode (PY=1), CTRL+C will respond the same as CE=1 when not in party mode.
#Default: 1
#Usage: Program,/Immediate, Read/Write
#"""
## region
#   
## UNTESTED
#def Set_CtrlC_Reset_Response(enable:bool):
#   global Ser
#   if(enable == True):
#       Ser.write(b"CE=0\r")    
#       _Reset_Input_Buffer()#   elif(enable == False):
#       Ser.write(b"CE=1\r")    
#       _Reset_Input_Buffer()           
#   else:
#       raise ValueError("Boolean value expected. Acceptable options: 'True': Enables CTRL+C response (default), 'False': Disables CTRL+C response ")
#
#   
## UNTESTED
#def Read_CtrlC_Reset_Response():
#   global Ser
#   Ser.write(b"PR CE\r")   
#   echo = Ser.readline()
#   response = int(Ser.readline().split(b'\r')[0])
#   CE = response
#   _Reset_Input_Buffer()   
#   return response     
#
## endregion

#!!!!
# - CR (Clock ratio)
# - Clock ratio
"""
Type: Variable
Description: Clock Ratio value for electronic gearing. The value selected
will set the ratio from the clock input on I/O 7 (Step Clock)
and I/O 8 (Direction) to the drive output. A Clock Ratio set
to 0.50 will cause the frequency pulses sent to the driver
section of the device to be 0.50 of the frequency input to the
device, this would cause the device to “follow” at half the
velocity of the primary axis.
Syntax: CR <ratio>
Range: 0.001 to 2.000
Default: 1.000
Usage: Program/Immediate, Read/Write
"""
# region

# TESTED
def Set_Clock_Ratio(clockratio:float):

    if not (isinstance(clockratio,float)):
        raise TypeError("Clock Ratio Should Be Provided As A Float!!!")
    command = b""
    
    if(clockratio>= 0.001 and clockratio <= 2.000):
         command = b"CR=" + str(f"{clockratio:.3f}").encode() + b"\r"
    else:
        raise ValueError("Range: 0.001 to 2.000")
    if(command != b""):
        _Send_Command(command)
        CR = clockratio

# TESTED
def Read_Clock_Ratio():
    command = b"PR CR\r"
    response = _Read_Response(command)
    CR = float(response.split(b'\r')[0])
    return CR     

# endregion


#!!!!
# - CW (Clock width)
# -  Set clock width
"""
Type: Variable
Description: When CM=1 and I/O 7 and 8 are configured as outputs, CW
sets the pulse width of the output signal. The setting will be
a multiplier x 50 nS. CW will set the output clock pulse width
for: Step Clock out, Clock Up/Clock Down out, Quadrature
out and the Trip output (I/O 13).
Syntax: CW=<time>
Units: Nanoseconds
Range: 0 - 255
Default: 500 nS
Usage: Program/Immediate, Read/Write
"""
# region

# TESTED 
def Set_Clock_Width(clockwidth:int):
    
    command = b""
    if not (isinstance(clockwidth,int)):
        raise TypeError("Clock Width Should Be Provided As A Int!!!")
        
    global Ser
    if(clockwidth >= 0 and clockwidth <= 255):
        command = b"CW=" +  str(clockwidth).encode() + b"\r"
    else:
        raise ValueError("Position Counter should be set to integer in the range -2147483648 to +2147483647.")          
    if(command!=b""):
        _Send_Command(command)
        CW = clockwidth

# TESTED
def Read_Clock_Width():
    command = b"PR CW\r"
    response = _Read_Response(command)
    CW = int(response.split(b'\r')[0])
    return CW

# endregion

# !!!!
# - D (Deceleration)
# - Set deceleration
"""
Type: Variable
Description: decelerate if VI=0.
    The D variable sets the deceleration of the device in steps
    per second2. If the D was set at 76800 per second2 the
    motor would decelerate at a rate of 76800 per second, every
    second. If the device was running at a maximum velocity of
    768000 microsteps per second it would take 10 seconds to
    decelerate if VI=0.
Syntax: D=<steps/counts>
Units: Steps/Sec2 (EE=0)/Counts/Sec2 (EE=1)
Range:  91 to 1525878997 (Steps EE=0),
        91 to 61035160 (Counts EE=1)
Default: 1000000(EE=0), 40000 (EE=1)
Usage: Program/Immediate, Read/Write
"""
# region

# TESTED
def Set_Deceleration(decel:int):
    if not (isinstance(decel,int)):
        raise TypeError("Deceleration should be an integer!!!")
        
    command = b""
    
    Read_Encoder_Enable()
    
    #Step Units (Steps/Sec^2)
    if(EE == 0 and decel >= 91 and decel <=1525878997):
        command = b"D=" + str(accel).encode() + b"\r"\
    #Encoder Units (Counts/Sec^2)
    elif(EE == 1 and decel >= 91 and decel <=61035160):
        command = b"D=" + str(decel).encode() + b"\r"
    else:
        if(EE == 0):
            raise ValueError("Currently in Steps units. Integer value expected between 91 to 1525878997 Steps/Sec^2.")
        elif(EE == 1):
            raise ValueError("Currently in Encoder units. Integer value expected between 91 to 61035160 Counts/Sec^2.")
        else:
            raise ValueError("Unknown Encoder Enable (EE) Status - Units Unknown.")
    
    _Send_Command(command)

# TESTED
def Read_Deceleration():
    command = b"PR D\r"
    response = _Read_Response(command)
    D = int(response.split(b'\r')[0])
    return D
# endregion


# - DB (Encoder deadband)
# - Set encoder deadband
"""
Type: Variable
Description: This variable defines the plus (+) and minus (-) length of the
    encoder deadband in encoder counts.
    When the encoder is enabled, a move is not completed until
    motion stops within DB. If PM=1 device will correct if pushed
    outside of DB value once in position.
Syntax: DB=<counts>
Units: Encoder counts
Range: 0 to 65000
Default: 1
Usage: Program/Immediate, Read/Write
"""
# region

# TESTED
def Set_Encoder_Deadband(deadband:int):
    if not (isinstance(deadband,int)):
        raise TypeError("Deadband should be an integer!!!")
        
    command = b""
    if(deadband >= 0 and deadband <= 65000):
        command = b"DB=" +  str(deadband).encode() + b"\r"
    else:
        raise ValueError("Range: 0 to 65000.")          
    
    if(command!=b""):
        _Send_Command(command)
        DB = deadband
    
# TESTED
def Read_Encoder_Deadband():
    command = b"PR DB\r"
    response = _Read_Response(command)
    DB = int(response.split(b'\r')[0])
    return DB

# endregion

#!!!!
# - DE (Drive enable)
# - Set drive enabled/disabled
"""
Type: Variable
Description: The DE flag enables or disables the drive portion of the
    MCode compatible device.
Syntax: DE=<0/1>
Range: 0/1
States: - 0 Drive output bridge disabled.
        - 1 Drive output bridge enabled (default).
Default: 1
Usage: Program/Immediate, Read/Write
"""
# region
    
# TESTED
def Set_Drive_Enable(enable:bool):
    if not (isinstance(enable,bool)):
        raise TypeError("Drive Enable should be a boolean!!!")
    command = b"DE=" + str(int(enable==True)).encode() + b"\r"
    _Send_Command(command)
    DE = int(enable==True)
    

# TESTED
def Read_Drive_Enable():
    command = b"PR DE\r"
    response = _Read_Response(command)
    DE = int(response.split(b'\r')[0])
    return DE

# endregion

#!!!!
## MAYBE NOT NEEDED
## - DG (Disable global response)
## - Enable/disable global response in party mode
#"""
#Type: Flag
#Description: The DG flag enables or disables device response to global
#   commands made while in Party Mode. In the default state
#   (DG=1) the device will not respond but will execute global
#   commands. By setting the the DG flag to 0, that device will
#   respond to global commands.
#Syntax: DG=<0/1>
#Range: 0/1
#States: - 0 Response to global commands enabled.
#       - 1 Response to global commands disabled (default).
#Default: 1 (disabled)
#Usage: Program/Immediate, Read/Write
#"""
## region
#   
## UNTESTED
#def Set_Global_Response_Enable(enable:bool):
#   global Ser
#   if(enable == False):
#       Ser.write(b"DG=1\r")    
#       _Reset_Input_Buffer()   
#       DG = 0
#   elif(enable == True):
#       Ser.write(b"DG=0\r")    
#       _Reset_Input_Buffer()           
#       DG = 1
#   else:
#       raise ValueError("Boolean value expected. Acceptable options: 'True': Enables Global Response (default), 'False': Disables Global Response.")
#
#   
## UNTESTED
#def Read_Drive_Enable():
#   global Ser
#   Ser.write(b"PR DG\r")   
#   echo = Ser.readline()
#   response = int(Ser.readline().split(b'\r')[0])
#   DG = response
#   _Reset_Input_Buffer()   
#   return response     
#
## endregion

#!!!!
# - DN (Device name)
# - Set device name for party mode.
"""
Type: Variable
Description: DN sets the name of the device for party mode
    communications. The acceptable range of characters is a-z,
    A-Z, 0-9. The factory default is “!” Once named, the device
    name must precede the instruction to that drive. When
    assigning a device name, the character MUST be within
    quotation marks.
    The name is case sensitive. Refer to Section 2.2 in the
    Hardware Reference for specific Party Mode configuration
    and use instructions.
    Once the default character has been changed it can not be
    reset except on a FD (Factory Default Reset).
Syntax: DN=<"ascii character">
Units: ASCII Characters
Range: a-z, A-Z, 0-9
Default: !
Usage Program/Immediate, Read/Write
"""
# region
    
# UNTESTED
#def Set_Device_name(char:str):
    

    
# TESTED
def Read_Device_Name():
    command = b"PR DN\r"
    response = _Read_Response(command)
    DN = (response.split(b'\r')[0])
    return DN


# endregion

#!!!!
# - EE (Encoder enable)
# - Enable/disable encoder
"""
Type: Flag
Description: The EE flag enables or disables the optional encoder mode
    of the MCode compatible device. When in Encoder Mode, all
    moves are done by Encoder Counts. The 512 line Encoder
    generates counts in a Quadrature format which results in
    2048 counts per revolution.
Syntax: EE=<0/1>
Range: 0/1
States: - 0 Disable the encoder (default state)
        - 1 Enable the encoder
Default: 0 (disabled)
Usage: Program/Immediate, Read/Write
"""
# region

# TESTED
def Set_Encoder_Enable(enable:bool):
    if not (isinstance(enable,bool)):
        raise TypeError("Encoder Enable should be a boolean!!!")

    command = b"EE=" + str(int(enable==True)).encode() + b"\r"
    _Send_Command(command)
    EE = int(enable==True)
        
    
# TESTED
def Read_Encoder_Enable():
    command = b"PR EE\r"
    response = _Read_Response(command)
    EE = int(response.split(b'\r')[0])
    return EE

# endregion



#!!!!
# - EF (Error flag)
# - Error condition exists
"""
Type: Flag
Description: The Error flag will indicate whether or not an error condition
    exists. It is automatically cleared when a new program is
    executed. The only way to manually clear the EF flag is to
    read the value of the ER variable or set ER=0.
    There is an instruction, OE, which allows the user to specify
    the execution of a subroutine in the program memory when
    an error occurs. The subroutine might contain instructions read the ER variable which would clear the EF flag.
Syntax: PR EF
Response: 0/1
States: - 0 No error exists
        - 1 Error condition exists
Default: 0 (disabled)
Usage: Program/Immediate, Read
"""
# region

# TESTED
def Read_Error_Flag():
    command = b"PR EF\r"
    response = _Read_Response(command)
    EF = int(response.split(b'\r')[0])
    return EF
# endregion

#!!!!
# - EL (Remote encoder line count)
# - Set remote encoder line count.
"""
Type Variable
Description: This variable defines the number of encoder lines that the
    device will see in a revolution. Counter 2 will read 4 x EL, or
    4 counts per line.
    Note : The setting for MS (Microstep Resolution) is relative to
    the EL Setting. To calculate the minimum value for MS use
    the following equation:
    MS minimum = (EL x 8) ÷ 200
    Example for 1000 line encoder: 1000 X 8 = 8000, 8000 ÷
    200 = 40
    Minimum Microstep Resolution = 50, or 10000 steps/rev.
    Note: We recommend leaving the Microstep Resolution at
    the default of 256.
Syntax: EL=<lines>
Units Encoder lines
Default 512 (1000 for MDrive Hybrid)
Usage Program/Immediate, Read/Write
"""
# region

# UNTESTED
#def Set_Encoder_Line_Count(:int):
#    if not (isinstance(,int)):
#        raise TypeError("E")
#    command=b""
#    if( in ):
#        command = b"ELE=" + + b"\r"
#    else:
#        raise ValueError("")
#    if(command!=b""):
#        _Send_Command(command)
#        EL= enable
#        
    
# # UNTESTED
# def Read_Encoder_Line_Count():
#     command = b"PR EL\r"
#     response = _Read_Response(command)
#     EL = int(response.split(b'\r')[0])
#     return EL

# endregion

#!!!!
# - EM (Echo mode)
# - Set echo mode
"""
Type: Flag
Description: The Echo Mode Flag will set the full/half duplex configuration
    of the RS-485 channel.
Syntax: EM=<0-3>
Range: 0 - 3
States:
    - 0: Echo all information back over communications line. CR/LF indicates command accepted (full duplex) (default).
    - 1: Don’t echo the information, only send back prompt. CR/LF indicates command accepted (half duplex).
    - 2: Does not send prompt, only responds to PRINT (PR) and LIST (L) commands.
    - 3: Saves Echo in Print Queue then executes. Prints after command is terminated.
Default: 0 (disabled)
Usage: Program/Immediate, Read
"""
# region

#  TESTED
def Set_Echo_Mode(mode:int):
    global EM
    if not (isinstance(mode,int)):
        raise TypeError("Echo Mode should be an integer from the following options: [0,1,2,3])")
    command=b""
    if(mode in [0,1,2,3]):
        command = b"EM=" +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer value expected. Acceptable options: '0': full duplex, '1': half duplex, '2': no echo, '3': echo after command termination")
    if(command!=b""):
        _Send_Command(command)
        EM= mode

        
# TESTED
def Read_Echo_Mode():
    global EM
    command = b"PR EM\r"
    response = _Read_Response(command)
    EM = int(response.split(b'\r')[0])
    return EM

# endregion

#!!!!
# - ER (Error)
# - Display error code
"""
Type: Variable
Description: The ER variable indicates the MCode device error code for
    the most recent error that has occurred. The ER variable
    must be read or set to zero to clear the EF flag.
    A Question Mark <?> in place of the normal cursor indicates
    an ERROR.
Syntax: PR ER
Units: Numeric error code
Default: 0
Usage: Program/Immediate, Read/Write
"""
# region

#  UNTESTED
def Clear_Error():
    command = b"ER=0\r"
    _Send_Command(command)
    ER = 0

# TESTED
def Read_Error():
    command = b"PR ER\r"
    response = _Read_Response(command)
    ER = int(response.split(b'\r')[0])
    return ER


# endregion

#!!!!
## MAYBE NOT NEEDED - Need to determine if escape character can be sent via serial
## - ES (Escape)
## - Set escape mode
#"""
#Type: Flag
#Description: ESC flag to switch between ESC and CTRL+E. An Escape
#   will stop both the program and the motion.
#Syntax: ES=<0-3>
#Range: 0 - 3
#Modes: 
#   - 0: Escape Flag set to respond to CTRL+E
#   - 1: Escape Flag set to respond to ESC keypress (default)
#   - 2: Escape Flag set to respond addressable CTRL+E (party mode)
#   - 3: Escape Flag set to respond to addressable ESC keypress (party mode)
#Default: 1
#Usage: Program/Immediate, Read/Write
#"""
## region
#
#
##  UNTESTED
def Set_Escape_Mode(mode:int):
    global ES
    if not (isinstance(mode,int)):
        raise TypeError("Echo Mode should be an integer from the following options: [0,1,2,3])")
    command=b""
    if(mode in [0,1,2,3]):
        command = b"EM=" +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer value expected. Acceptable options: '0': Escape Flag set to respond to CTRL+E, '1': Escape Flag set to respond to ESC keypress (default), '2': Escape Flag set to respond addressable CTRL+E (party mode), '3': Escape Flag set to respond to addressable ESC keypress (party mode)")
    if(command!=b""):
        _Send_Command(command)
        ES= mode

   #global Ser
   #if(mode in [0,1,2,3]):
    #   Ser.write(b"ES=" +  str(mode).encode() + b"\r") 
   #    _Reset_Input_Buffer()   
   #    ES = mode       
  # else:
     #  raise ValueError("Integer value expected. Acceptable options: '0': Escape Flag set to respond to CTRL+E, '1': Escape Flag set to respond to ESC keypress (default), '2': Escape Flag set to respond addressable CTRL+E (party mode), '3': Escape Flag set to respond to addressable ESC keypress (party mode)")

#   
## UNTESTED
##
#def Read_Escape_Mode():

#    global ES
#    command = b"PR ES\r"
#    response = _Read_Response(command)
#    ES = int(response.split(b'\r')[0])
#    return ES
#
   #global Ser

   #Ser.write(b"PR ES\r")   
   #echo = Ser.readline()
   #mode = int(Ser.readline().split(b'\r')[0])
   #ES = mode
   #_Reset_Input_Buffer()   
   #return mode     
#
#
## endregion

#!!!!
## MAYBE NOT NEEDED - Debug basic non-program control first
## - EX (Execute program)
## - Execute program
#"""
#Type: Instruction
#Description: Execute program at a specified address or label using a
#   selected trace mode. Used in immediate mode.
#   There are three modes of program execution.
#Syntax: EX <address/label>,<mode>
#Modes: 
#   - 0: Normal execution, is specified by a mode of 0 (or
#       simply leaving the mode blank).
#   - 1: Trace mode is specified by a mode of 1. This means
#       that the program executes continuously until the
#       program E is encountered, but the instructions are
#       “traced” to the communications port so the user can
#       see what instructions have been executed.
#   - 2: Single step mode is specified by a mode of 2. In this
#   mode, the user can step through the program using
#   the space bar to execute the next line of the program.
#   The program can be resumed at normal speed in this
#   mode by pressing the enter key.
#Usage: Immediate
#"""
## region
#
##  UNTESTED
#def Execute_Program(prog:str,mode:int):
#   global Ser
#   if(mode in [0,1,2] and prog!=None):
#       Ser.write(b"EX" + prog.encode() + "," +  str(mode).encode() + b"\r")    
#       _Reset_Input_Buffer()   
#   elif(mode==None and prog!=None):
#       Ser.write(b"EX" + prog.encode() + b"\r")    
#       _Reset_Input_Buffer()
#   else:
#       raise ValueError("Error executing program. Check program address/label and executuion mode.")
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - FC (Filter capture)
## - Set filtering for the capture input.
#"""
#Type: Variable
#Description: This variable will set the digital filtering to be applied to I/O
#   13 when configured as a Capture input. The input must be
#   stable for “time” amount of milliseconds before a change in
#   state is detected.
#Input: 13 Filter Capture Settings
#Range:     Min Pulse   Cutoff Frequency
#       0   50 nS   10 MHz
#       1   150 nS  3.3 MHz
#       2   200 nS  2.5 MHz
#       3   300 nS  1.67 MHz
#       4   500 nS  1.0 MHz
#       5   900 nS  555 kHz
#       6   1.7 μS  294.1 kHz
#       7   3.3 μS  151 kHz
#       8   6.5 μS  76.9 kHz
#       9   12.9 μS 38.8 kHz
#Syntax: FC=<0-9>
#Range: 0 to 9
#Units: Numeric
#Default: 0 (min pulse 50 nS, cutoff of 10 MHz)
#Usage: Program/Immediate, Read/Write
#"""
## region
#
#
##  UNTESTED
#def Set_Filter_Capture(mode:int):
#   global Ser
#   if(mode in [0,1,2,3,4,5,6,7,8,9]):
#       Ser.write(b"FC=" +  str(mode).encode() + b"\r") 
#       _Reset_Input_Buffer()   
#       FC = mode       
#   else:
#       raise ValueError("Integer value expected. Acceptable options:\n0: 50 nS, 10 MHz\n1: 150 nS, 3.3 MHz,\n2: 200 nS, 2.5 MHz\n3: 300 nS, 1.67 MHz\n4: 500 nS, 1.0 MHz\n5: 900 nS, 555 kHz\n6: 1.7 μS, 294.1 kHz\n7: 3.3 μS, 151 kHz\n8: 6.5 μS, 76.9 kHz\n9: 12.9 μS, 38.8 kHz")
#
#
## UNTESTED
#def Read_Filter_Capture():
#   global Ser
#   Ser.write(b"PR FC\r")   
#   echo = Ser.readline()
#   mode = int(Ser.readline().split(b'\r')[0])
#   FC = mode
#   _Reset_Input_Buffer()   
#   return mode     
#
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - FM (Filter motion)
## - Set filtering for the motion inputs.
#"""
#Type: Variable
#Description: Filter Motion inputs, I/O 7 & 8 for electronic gearing and
#   optional encoder.
#Input 7 & 8 Filter Settings
#Range:         Min Pulse   Cutoff Frequency
#       0   50 nS       10 MHz
#       1   150 nS      3.3 MHz
#       2   200 nS      2.5 MHz
#       3   300 nS      1.67 MHz
#       4   500 nS      1.0 MHz
#       5   900 nS      555 kHz
#       6   1.7 μS      294.1 kHz
#       7   3.3 μS      151 kHz
#       8   6.5 μS      76.9 kHz
#       9   12.9 μS     38.8 kHz
#Syntax: FM=<0-9>
#Range: 0 to 9
#Units: Numeric
#Default: 2 (min pulse 200 nS, cutoff of 2.5 MHz)
#Usage Program/Immediate, Read/Write
#"""
## region
#
#
##  UNTESTED
#def Set_Filter_Motion(mode:int):
#   global Ser
#   if(mode in [0,1,2,3,4,5,6,7,8,9]):
#       Ser.write(b"FM=" +  str(mode).encode() + b"\r") 
#       _Reset_Input_Buffer()   
#       FM = mode       
#   else:
#       raise ValueError("Integer value expected. Acceptable options:\n0: 50 nS, 10 MHz\n1: 150 nS, 3.3 MHz,\n2: 200 nS, 2.5 MHz\n3: 300 nS, 1.67 MHz\n4: 500 nS, 1.0 MHz\n5: 900 nS, 555 kHz\n6: 1.7 μS, 294.1 kHz\n7: 3.3 μS, 151 kHz\n8: 6.5 μS, 76.9 kHz\n9: 12.9 μS, 38.8 kHz")
#
#
## UNTESTED
#def Read_Filter_Motion():
#   global Ser
#   Ser.write(b"PR FM\r")   
#   echo = Ser.readline()
#   mode = int(Ser.readline().split(b'\r')[0])
#   FM = mode
#   _Reset_Input_Buffer()   
#   return mode     
#
#
## endregion

#!!!!
## MAYBE NOT NEEDED - Debug basic non-program control first
## - H (Hold program execution)
## - Hold program execution
#"""
#Type: Instruction
#Description: The hold instruction is used in a program to suspend
#   program execution. If no parameter is specified the execution
#   of the program will be suspended while motion is in progress.
#   This will typically be used following a MA, MR, HI or HM
#   instruction.
#   A time in milliseconds may be placed as a parameter to the
#   hold instruction, This will suspend program execution for the
#   specified number of milliseconds.
#Syntax: H <time>
#Units: Milliseconds
#Range: 1 - 65000
#Usage: Program/Immediate
#"""
## region
#
#
##  UNTESTED
#def Hold_Program(millisec:int=None):
#   global Ser
#   if(millisec!=None and millisec >=1 and millisec<=65000):
#       Ser.write(b"H " +  str(int(millisec)).encode() + b"\r") 
#       _Reset_Input_Buffer()   
#   elif(millisec==None):
#       Ser.write(b"H\r")   
#       _Reset_Input_Buffer()
#   else:
#       raise ValueError("Hold requries no argument to hold immediately. A hold delay may be set in the range: 1 - 65000 ms")
#
## endregion

#!!!!
# - HC (Motor holding current)
# - Motor holding current
"""
Type: Variable
Description: This variable defines the motor holding current in percent.
Syntax: HC=<percent>
Units: Percent
Range: 0 to 100
Default: 5%
Usage: Program/Immediate, Read/Write
"""
# region


#  TESTED
def Set_Holding_Current(percent:int):
    if not (isinstance(percent,int)):
        raise TypeError("Holding current should be an integer!!!")
    
    command = b""
    
    if(percent>=0 and percent<=100):
        command = b"HC=" +  str(percent).encode() + b"\r"
    else:
        raise ValueError("Integer percentage value expected (0-100).")
    if(command != b""):
        _Send_Command(command)
        HC = percent
    
# TESTED
def Read_Holding_Current():
    command = b"PR HC\r"
    response = _Read_Response(command)
    HC = int(response.split(b'\r')[0])
    return HC


# endregion


#!!!!
# - HI (Home to index mark)
# - Home to index mark
"""
Type: Instruction
Description: This instruction will find the the encoder index mark. There are four
    combinations for this command. (See Use below.)
    When HI is executed, the axis moves in the direction specified by
    the (S) at VM until it reaches the index mark. It then creeps off of
    the index in the direction specified by the sign of (C) at VI. Motion stopped as soon as the index changes state. Note that Speed and
    Creep is set by the VM and VI commands.
    1. Speed: Specifies the direction and speed that the axis will
    move until the switch is activated (VM).
    2. Creep: Specifies the direction and speed that the axis will move off the switch until it becomes inactive again (VI).
Syntax: HI <type>
Range: 1 - 4
Modes:
    - 1: Slew at VM in the minus direction and Creep at VI in the
    plus direction.
    - 2: Slew at VM in the minus direction and Creep at VI in the
    minus direction.
    - 3: Slew at VM in the plus direction and Creep at VI in the
    minus direction.
    - 4: Slew at VM in the plus direction and Creep at VI in the plus
    direction.
Usage: Program/Immediate
"""
# region 

#  UNTESTED
def Home_To_Index_Mark(mode:int):
    if not (isinstance(mode,int)):
        raise TypeError("Homing mode should be an integer!!!")
    
    command = b""
    
    if(mode in [1,2,3,4]):
        command = b"HI " +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer (1-4) expected for homing mode. 1: [Slew (-) Creep (+)], 2: [Slew (-) Creep (-)], 1: [Slew (+) Creep (-)], 2: [Slew (+) Creep (+)] ")
    if(command != b""):
        _Send_Command(command)

# endregion

#!!!!
# - HM (Home to home switch)
# - Home to home switch
"""
Type: Instruction
Description: This instruction will find the selected I/O switch assigned to “Home”.
    1. Speed: Specifies the direction and speed that the axis will
    move until the switch is activated (VM).
    2. Creep: Specifies the direction and speed that the axis will
    move off the switch until it becomes inactive again (VI).
    When HM is executed, the axis moves at VM in the direction
    specified by the sign of speed. It then creeps off of the switch at VI
    in the direction specified by the sign of creep. Motion is stopped
    as soon as the switch becomes deactivated. Note that Speed and
    Creep is set by the VM and VI commands.
    See page 5-30 in MCode Programming and Software Reference for diagram.
Syntax: HI <type>
Range: 1 - 4
Modes: 
    - 1: Slew at VM in the minus direction and Creep at VI in the
    plus direction.
    - 2: Slew at VM in the minus direction and Creep at VI in the
    minus direction.
    - 3: Slew at VM in the plus direction and Creep at VI in the
    minus direction.
    - 4: Slew at VM in the plus direction and Creep at VI in the plus
    direction.
Usage: Program/Immediate
"""
# region 

#  TESTED
def Home_To_Home_Switch(mode:int):
    if not (isinstance(mode,int)):
        raise TypeError("Homing mode should be an integer!!!")
    
    command = b""
    
    if(mode in [1,2,3,4]):
        command = b"HM " +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer (1-4) expected for homing mode. 1: [Slew (-) Creep (+)], 2: [Slew (-) Creep (-)], 1: [Slew (+) Creep (-)], 2: [Slew (+) Creep (+)] ")
    if(command != b""):
        _Send_Command(command)
        
# endregion

#!!!!
# - HT (Hold current delay time)
# - Holding current delay time
"""
Type: Variable
Description: The HT variable sets the delay time in milliseconds between the
    MV=0 and when the device shifts to the holding current level
    specified by the HC (Motor Holding Current) variable. The delay
    time is also effected by the MT (Motor Settling Delay Time) variable
    in that the total time to current change is represented by the sum MT + HT. The total of MT+HT cannot add up to more than 65535,
    thus the value of MT is included in the HT range.
    Thus the Maximum setting for HT=(65535-MT). If HT=0, the
    current will not reduce.
Syntax: HT=<time>
Units: Milliseconds
Range: 0 or 2 - 65535
Default: 500 ms
Usage: Program/Immediate. Read/Write
"""
# region 

# TESTED
def Set_Holding_Current_Delay_Time(ms:int):
    if not (isinstance(ms,int)):
        raise TypeError("Delay time should be an integer!!!")
        
    Read_Motor_Settling_Delay_Time()
 
    command = b""

    if(ms == 0 or (ms >= 2 and ms <= (65535-MT))):
        command = b"HT=" +  str(ms).encode() + b"\r"
    else:
        raise ValueError("Range: 0 or 2 to (65535-MT). MT is currently set to : " + str(MT))
    if(command!=b""):
        _Send_Command(command)
        HT = ms

    
# TESTED
def Read_Holding_Current_Delay_Time():
    command = b"PR HT\r"
    response = _Read_Response(command)
    HT = int(response.split(b'\r')[0])
    return HT
# endregion


#!!!!
# - I6 (Read encoder index mark)
# - Read the state of the encoder index mark
"""
Type: Variable
Description: This variable will read the on/off state of the Encoder Index Mark.
    Can be used with PR (Print), BR (Branch) and CL (Call Subroutine)
    instructions. The value read will be 0 (off mark) or 1 (on mark).
Syntax: PR I6
    BR <addr/lbl>,I6=<0/1>
    CL<addr/lbl>, I6<0/1>
Units: Logic state 0 or 1
Range: 0/1
Usage: Program/Immediate. Read
"""
# region 

# TESTED
def Read_Encoder_Index_Mark_State():
    command = b"PR I6\r"
    response = _Read_Response(command)
    I6 = int(response.split(b'\r')[0])
    return I6
# endregion

#!!!!
# - IP (Initialize parameters)
# - Initialize parameters
"""
Type: Instruction
Description: The IP instruction will return all of the device variable and flag
    parameters to their stored values.
    If IP is used while the motor is moving an Error 74: Tried to
    Initialize Parameters of Clear Program while moving will be
    issued.
Syntax: IP
Usage: Program/Immediate
"""
# region 
def Initialize_Parameters():
    command = b"IP\r"
    _Send_Command(command)
# endregion

#!!!!
# - IT (Read internal temperature)
# - Read the internal temperature of the device
"""
Type: Variable
Description: Internal Temperature of the MCode compatible driver electronics.
    Only used on MDrive 34, AC input MDrive, MForce PowerDrive and
    MDrive Hybrid.
Syntax: PR IT
Units: Degrees
Range: -55°C to 125°C
Usage: Program/Immediate. Read
"""
# region 

# TESTED
def Read_Internal_Temperature(): 
    command = b"PR IT\r"
    response = _Read_Response(command)
    Temp = float(response.split(b'\r')[0]) # Assumed a float, but maybe just an int?
    return Temp
# endregion

#!!!!
# - JE (Jog enable)
# - Enable/disable jog functions
"""
Type: Flag
Description: This command will enable Jog Mode if I/O are set for Jog
    Plus and/or Jog Minus.
Syntax: JE=<0/1>
States: 
    - 0: Jog functions disabled
    - 1: Jog functions enabled
Default: 0
Usage: Program/Immediate, Read/Write
"""
# region 

# TESTED
def Set_Jog_Enable(enable:bool):
    if not (isinstance(enable,bool)):
        raise TypeError("Jog Enable should be a boolean!!!")

    command = b"JE=" + str(int(enable==True)).encode() + b"\r"
    _Send_Command(command)
    JE = int(enable==True)
    
# TESTED
def Read_Jog_Enable():
    command = b"PR JE\r"
    response = _Read_Response(command)
    JE = int(response.split(b'\r')[0])
    return JE
# endregion


#!!!!
# - L (List program space)
# - List contents of program space
"""
Type: Instruction
Description: The L instruction will print the contents of program space
    beginning at the specified address to the end. If no address
    is specified it will list beginning at address 1.
Syntax: L <address/label>
Usage: Immediate
"""
# region 
def Read_Program_Space(): #UNTESTED
    command = b"L\r"
    response = _Read_Response(command)
    L = response.split(b'\r')
    return L
# endregion

#!!!!
## MAYBE NOT NEEDED - Debug basic non-program control first
## - LB (Label program or subroutine)
## - Label program or subroutine
#"""
#Type: Instruction
#Description: The LB, or Label Instruction, allows the user to assign a 2
#   character name to a program, (BR) branch process or (CL)
#   call subroutine. There is a limit of 192 labels.
#   The restrictions for this command are:
#   - 1. A label cannot be named after an MCode Instruction, Variable or Flag or Keyword.
#   - 2. The first character must be alpha, the second character may be alpha-numeric.
#   - 3. A label is limited to two characters.
#   - 4. A program labeled SU will run on power-up
#   - 5. Labels ARE NOT case sensitive.
#Syntax: LB <label>
#Usage: Program
#"""
## region 
#
## UNTESTED
#def Set_Program_Label(label:str):
#   global Ser
#   if(len(label)==2 and (label[0].isalpha() and label[1].isalnum())):
#       Ser.write(b"LB " + label.encode() + b"\r")  
#       _Reset_Input_Buffer()   
#   else:
#       raise ValueError("2-Character string value expected: first character must be alphametical, second may be alphanumeric.")
#   
## endregion


#!!!!
# - LM (Limit stop modes)
# - Limit stop modes
"""
Type: Variable
Description: The LM variable specifies the Limit Stop Mode for the MCode
    compatible device. There are six LM modes.
Syntax: LM=<mode>
Range: 1 - 6
Modes:
    - 1: Normal Limit function with a decel ramp.
        The I/O must be set for Limits (S1-S4, S9-S12 Command).
        If the limit switch in the direction of travel is reached, the
        motion will decel to a stop. That is, the plus limit works only
        in the plus direction of travel and the minus limit works only
        in the minus direction of travel.
        In Figure 5.2, the Limit is activated at a given position but
        because of the deceleration rate the motion continues for
        the duration of the deceleration time. This position may be
        beyond the trip point of the limit and a subsequent move in
        the same direction will not stop. A crash may be imminent.
        If the limit is activated and maintained the software will allow
        motion only in the opposite direction.
        If Homing (HM) is active and a limit is reached, the motion
        will decel to a stop and then reverse direction and seek the
        Homing Switch. If the Homing Switch is not activated on the
        reverse and the opposite limit is reached all motion will stop
        with a decel ramp. (See HM)
    - 2: A Limit stops all motion with a deceleration ramp but no
        Homing.
    - 3: A Limit will stop all motion with a deceleration ramp and
        stop program execution.
    - 4: Functions as LM=1 but with no deceleration ramp
    - 5: Functions as LM=2 but with no deceleration ramp.
    - 6: Functions as LM=3 but with no deceleration ramp.
Usage: Program/Immediate, Read/Write
"""
# region
 
 # TESTED
def Set_Limit_Stop_Mode(mode:int):
    if not (isinstance(mode,int)):
        raise TypeError("Limit stop mode should be an integer!!!")

    command = b""
    
    if(mode in [1,2,3,4,5,6]):
        command = b"LM " +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer (1-6) expected for Limit Stop mode. See manual or source code for mode settings.")
    if(command != b""):
        _Send_Command(command)


 #  TESTED
def Read_Limit_Stop_Mode():
    command = b"PR LM\r"
    response = _Read_Response(command)
    LM = int(response.split(b'\r')[0])
    return LM

# endregion


   


#!!!!
# - MA (Move to an absolute position)
# - Move to an absolute position
"""
Type: Instruction
Description: Set mode for absolute move and move to an absolute
    position relative to (0) zero. MD (Motion Mode) will be set to
    MA. The time required to calculate the move is 2.5 mSec.
    MA command will not operate during a homing sequence.
    An in progress MA can be stopped with and "esc" entry or an
    SL 0 command.
Syntax: MA <±position>,<parameter 2>, <parameter 3>
    Parameter 2 - 0: (or blank) no action taken
                - 1: Device name will be sent out of the serial port on move completion.
    Parameter 3 - 0: (or blank) no action taken.
                - 1: Motor will continue moving after reaching position.
Usage: Program/Immediate
"""
# region 

# Tested general functionality - needs a WaitForMove() to ensure function executes before closing motor communications!
def Move_Absolute(pos:int):
    if not (isinstance(pos,int)):
        raise TypeError("Absolute position should be an integer!!!")

    command = b"MA " +  str(pos).encode() + b"\r"
    _Send_Command(command)
# endregion


#!!!!
# - MD (Motion mode)
# - Motion mode
"""
Type: Variable
Description: Indicates what the last motion command was. When just a number
    is entered, then it will execute the move type according to the
    previous move type entered. This allows the user to apply numeric
    data to the last motion command without having to enter the
    command itself.
Syntax: PR MD
Units: Motor steps/Encoder counts
Usage: Program/Immediate. Read
"""
# region 

# TESTED
def Read_Motion_Mode(): 
    command = b"PR MD\r"
    response = _Read_Response(command)
    MD = response.split(b'\r')[0].decode()
    return MD

# endregion


#!!!!
# - MP (Moving to position)
# - Moving to position
"""
Type: Flag
Description: This flag will=1 when the axis is moving to a position
    following a MA or MR instruction until MT expires..
Syntax: PR MP
Range: 0/1
Status: Response    - 0: Not moving
                    - 1: Moving to a position
Usage: Program/Immediate, Read
"""
# region 
# TESTED
def Read_Moving_To_Position_Status():
    command = b"PR MP\r"
    response = _Read_Response(command)
    MP = int(response.split(b'\r')[0])
    return MP

# endregion

#!!!!
# - MR (Move to a relative position)
# - Move to a relative position
"""
Type: Instruction
Description: Set mode for relative move and move a relative distance.
    MD (Motion Mode) will be set to MR. The time required to
    calculate the move is 2.5 mSec.
    MR command will not operate during a homing sequence.
    An in progress MR can be stopped with and "esc" entry or an
    SL 0 command.
Syntax: MR <±position>,<parameter 2>, <parameter 3>
    Parameter 2 - 0: (or blank) no action taken
                - 1: Device name will be sent out of the serial port on move completion.
    Parameter 3 - 0: (or blank) no action taken.
                - 1: Motor will continue moving after reaching position.
Usage: Program/Immediate
"""
# region 
def Move_Relative(pos:int):
    if not (isinstance(pos,int)):
        raise TypeError("Relative position should be an integer!!!")

    command = b"MR " +  str(pos).encode() + b"\r"
    _Send_Command(command)
# endregion


#!!!!
# - MS (Microstep resolution select)
# - Microstep resolution select
"""
Type: Variable
Description: The MS variable controls the microstep resolution of the MCode
    compatible device. There are 20 different microstep resolutions
    that can be used with the device. The table below illustrates the
    parameter settings and their associated resolutions for the 1.8°
    stepping motor used with the MCode compatible device.
    The MS parameters given in the table below are the only valid
    parameters that will be accepted by the device.
Syntax: MS=<parameter>
Units: Microsteps per full motor step
Default: 256
Parameters: See MCode Programming and Software Reference Page 5-47
Usage: Program/Immediate. Read/Write
"""
# region
 #  TESTED
def Set_Microstep_Resolution(mode:int):
    if not (isinstance(mode,int)):
        raise TypeError("Microstep Resolution mode should be an integer!!!")

    command = b""
    
    if(mode in [1,2,4,8,16,32,64,128,256,5,10,25,50,100,125,200,250,108,127,180]):
        command = b"MS " +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Integer expected for Microstep Resolution mode. See manual or source code for mode settings.")
    if(command != b""):
        _Send_Command(command)


 #  TESTED
def Read_Microstep_Resolution():
    command = b"PR MS\r"
    response = _Read_Response(command)
    MS = int(response.split(b'\r')[0])
    return MS
    
    
# endregion

#!!!!
# - MT (Motor settling delay time)
# - Motor settling delay time
"""
Type: Variable
Description: Specifies the motor settling delay time in milliseconds. MT allows
    the motor to settle following a move. This is the time between
    moves if consecutive motions are executed. the MV flag will be
    active during this time.
Syntax: PR MT
Units: Milliseconds
Range: 0 to 65000
Default: 0
Usage: Program/Immediate. Read/Write
"""
# region 

# TESTED
def Set_Motor_Settling_Delay_Time(ms:int):
    if not (isinstance(ms,int)):
        raise TypeError("Delay time should be an integer!!!")
        
    Read_Holding_Current_Delay_Time()
 
    command = b""

    if(ms == 0 or (ms >= 2 and ms <=65000 and ms <= (65535-HT))):
        command = b"MT=" +  str(ms).encode() + b"\r"
    else:
        raise ValueError("Range: 0 or 2 to (65535-MT) with a max of 65000. HT is currently set to : " + str(HT))
    if(command!=b""):
        _Send_Command(command)
        MT = ms

    
# TESTED
def Read_Motor_Settling_Delay_Time():
    command = b"PR MT\r"
    response = _Read_Response(command)
    MT = int(response.split(b'\r')[0])
    return MT

# endregion

#!!!!
# - MV (Moving)
# - Axis in motion
"""
Type: Flag
Description: Moving flag will be in a logic 1 state when a motion is
    occurring. This flag will set an output ACTIVE if S<1-4,9-12>=17
Syntax: PR MV
Range: 0/1
Status: Response    - 0: Not moving
                    - 1: Moving
Usage: Program/Immediate, Read
"""
# region
# TESTED
def Read_Moving_Status():
    command = b"PR MV\r"
    response = _Read_Response(command)
    MV = int(response.split(b'\r')[0])
    return MV
# endregion


#!!!!
# - NE (Numeric enable)
# - Numeric enable flag
"""
Type: Flag
Description: Numeirc enable flag will enable (default) or disable the ability
    of the device to execute the last motion command upon the
    entry of a numeric value without the preceding command
    being entered. By default, if a motion command is executed
    i.e. MR 20000, when the user enters -20000, the device will
    move relative -20000.
    If disabled, the user must enter a motion command to
    execute a move, i.e. MA 100000, MR -50000, SL 300000 etc.
Syntax: NE=<1/0>
Range: 0/1
Default: 1 (enabled)
Status: Response    - 0: Disabled
                    - 1: Enabled (Default)
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Numeric_Enable(enable:bool):
    if not (isinstance(enable,bool)):
        raise TypeError("Numeric Enable should be a boolean!!!")

    command = b"NE=" + str(int(enable == True)).encode() + b"\r"
    _Send_Command(command)
    NE = int(enable==True)
    
# UNTESTED
def Read_Numeric_Enable():
    command = b"PR NE\r"
    response = _Read_Response(command)
    NE = int(response.split(b'\r')[0])
    return NE
# endregion


#!!!!
## MAYBE NOT NEEDED
## - O1, O2, O3 and O4 (Set outputs 1, 2 ,3 or 4)
## - Set output logic state
#"""
#Type: Variable
#Description: This variable will set the logic state of the specified output to 1 or 0.
#    The voltage level will be dependant on the active (low/high) state the output, specified by the S<1-4> variable.
#Syntax: Syntax:O<1-4>=<0/1>
#Units: Logic 0 or 1
#Range: 0/1
#Usage: Program/Immediate. Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - O9, O10, O11 and O12 (Set outputs 9, 10 ,11 or 12)
## - Set output logic state
#"""
#Type: Variable
#Description: This variable will set the logic state of the specified output to 1 or 0.
#    The voltage level will be dependant on the active (low/high) state of
#    the output, specified by the S<1-4> variable.
#Syntax: O<9-12>=<0/1>
#Units: Logic 0 or 1
#Range: 0/1
#Usage: Program/Immediate. Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - OL (Set outputs 1 - 4 as a group)
## - Set the state of outputs 1 - 4 as one value
#"""
#Type: Variable
#Description: The OL variable allows the user to set Outputs 1-4 as one 4 bit
#    binary value. The value is entered in decimal, with a range of 0-15
#    in binary where Output 1 will be the LSb and Output 4 will be the
#    MSb.
#Syntax: OL=<0-15>
#Units: Decimal
#Range: 0 —15
#Usage: Program/Immediate. Write
#"""
## region 
#
## endregion


#!!!!
## MAYBE NOT NEEDED
## - OH (Set outputs 9 - 12 as a group)
## - Set the state of outputs 9 - 12 as one value
#"""
#Type: Variable
#Description: The OH variable allows the user to set Outputs 9-12 as one 4 bit
#    binary value. The value is entered in decimal, with a range of 0-15
#    in binary where Output 9 will be the LSb and Output 12 will be the
#    MSb.
#Syntax: OH=<0-15>
#Units: Decimal
#Range: 0 —15
#Usage: Program/Immediate. Write
#"""
## region
#
## endregion

##!!!!
### MAYBE NOT NEEDED
## - OT (Set outputs 1- 4 and 9 - 12 Compatible with Motion Control products: as a group)
## - Set the state of outputs 1 - 4 and 9 - 12 as one value
#"""
#Type: Variable
#Description: The OT variable allows the user to set Outputs 1-4 and 9-12 as one
#    8 bit binary value. The value is entered in decimal, with a range of
#    0-255 in binary where Output 1 will be the LSb and Output 12 will
#    be the MSb.
#Syntax: OH=<0-255>
#Units: Decimal
#Range: 0 — 255
#Usage: Program/Immediate. Write
#"""
## region 

# endregion

#!!!!
# - P (Position counter)
# - Position counter
"""
Type: Variable
Description: This instruction is used to set or print the value of the MCode
    compatible device position counter. The position will read in Motor
    Steps from C1 (Counter 1) by default, if encoder functions are
    enabled, the position counter will read in Encoder Counts from C2
    (Counter 2).
    Modifying P in essence changes the frame of reference for the axis
    for Move Absolute (MA) instructions. P will probably be set once
    during system set up to reference or “home” the system.
Syntax: P=<±position>,
PR: P
Units: Motor Steps (EE=0)/Encoder Counts (EE=1
Range: -2147483648 to +2147483647
Default: 0
Usage: Program/Immediate. Read/Write
"""
# region 
# TESTED
def Set_Position_Counter(offset:int):
    if not (isinstance(offset,int)):
        raise TypeError("Delay time should be an integer!!!")
        
    command = b""

    if(offset >= -2147483648 and offset <=2147483647):
        command = b"P=" +  str(offset).encode() + b"\r" # offset to ms
    else:
        raise ValueError("Range: -2147483648 to +2147483647")
    if(command!=b""):
        _Send_Command(command)
        P = offset

    
# TESTED
def Read_Position_Counter():
    command = b"PR P\r"
    response = _Read_Response(command)
    P = int(response.split(b'\r')[0])
    return P
# endregion


#!!!!
# - PC (Position capture at trip)
# - Position capture at trip
"""
Type: Instruction
Description: Captures motor or encoder position during a trip event. Activation
will occur upon any trip function EXCEPT a position trip (TP). Will
display in either motor steps (EE=0) or encoder counts (EE=1)
Syntax: PR PC
Usage: Immediate
"""
# region

# TESTED
def Read_Position_Capture_At_Trip():
    command = b"PR PC\r"
    response = _Read_Response(command)
    PC = int(response.split(b'\r')[0])
    return PC

# endregion


#!!!!
## MAYBE NOT NEEDED
## - PG (Program mode)
## - Enter/exit program mode
#"""
#Type: Instruction
#Description: This instruction toggles the device into or out of program mode.
#Syntax: PG <address>
#Usage: Immediate/Program
#"""
## region 
#
## endregion


#!!!!
# - PM (Position maintenance enable)
# - Position maintenance enable
"""
Type: Flag
Description: This flag will enable the position maintenance functions of
    an MCode compatible device with encoder. The position
    maintenance velocity will be at the setting for VI (Initial
    Velocity). If moved beyond the value of DB (DeadBand), unit
    will correct
        - If SM = 0 and PM = 1, Position Maintenance will take place
        provided the position does not exceed the Stall Factor (SF).
        - If SM = 1 and PM = 1, Position Maintenance will take place
        even if the Stall Factor (SF) is exceeded, unless VI is set too
        high causing the motor to stall.
Syntax: PM=<1/0>
Range: 0/1
Default: 1 (enabled)
Status Response:    - 0 Disabled (Default)
                    - 1 Enabled
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Position_Maintenance_Mode(mode:bool):

    if not (isinstance(mode,bool)): 
        raise TypeError(" Position Maintenance Mode should be a boolean!!!")
    command = b"PM=" + str(int(mode==True)).encode() + b"\r"
    _Send_Command(command)
    PM = int(mode==True)



    
# TESTED
def Read_Position_Maintenance_Mode():
    command = b"PR PM\r"
    response = _Read_Response(command)
    PM = int(response.split(b'\r')[0])
    return PM

# endregion


#!!!!
# - PN (Part number)
# - Read device part number
"""
Type: Variable
Syntax: PR PN
Usage: Immediate, Read
"""
# region
# UNTESTED
def Read_Part_Number():
    command = b"PR PN\r"
    response = _Read_Response(command)
    PN = response.split(b'\r')[0].decode()
    return PN
# endregion




#!!!!
## MAYBE NOT NEEDED
## - PS (Pause program execution)
## - Pause program execution
#"""
#Type: Instruction
#Description: This instruction is used to pause an executing program and
#    invoke normal deceleration of any motion being executed to Zero.
#    Immediate mode instructions are allowed while a program is in a
#    paused state. To resume the program the RS instruction is used.
#    Syntax PS
#Usage: Immediate
#"""
## region 
#
## endregion


#!!!!
## MAYBE NOT NEEDED
## - PY (Party mode enable)
## - Party mode enable
#"""
#Type: Flag
#Description: The party flag must be set to 1 if the device is being used in
#    a multidrop communication system.
#    When Party Mode is enabled, each device in the system
#    must be addressed by the host computer by using the device
#    name specified by the DN instruction. This name will precede
#    any command given to a specified unit in the system and
#    be terminated with a Control J (CTRL + J). One CTRL + J
#    must be issued after power up or entering the Party Mode to
#    activate the Party Mode. By default the DN assigned at the
#    factory is the exclamation character (!) .
#    The global Drive Name is the asterisk character (*).
#    Commands preceded by this character will be recognized by
#    every MCode compatible device in the system.
#    After the Party Mode is enabled, send CTRL + J (^J) to
#    activate it. Type commands with Device Name (DN) and use
#    CTRL + J as the Terminator.
#Syntax: PY=<0/1>
#Range: 0/1
#Default: 0 (disabled)
#Status: - 0 Disabled (Default)
#        - 1 Enabled
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion


#!!!!
## MAYBE NOT NEEDED
## - QD (Queued)
## - Queued
#"""
#Type: Flag
#Description: Function is to queue drives on party lines. Works similar to
#    uLynx QUED flag.
#    If a drive or drives are Queued, then, when they see the
#    address “^”, they will respond to it. All other, non-queued
#    drives will ignore the command
#Syntax: QD=<0/1>
#Range: 0/1
#Default: 0 (disabled)
#Status  - 0: Disabled (Default)
#        - 1: Enabled
#Usage: Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - R1, R2, R3 and R4 (User registers)
## - User registers
#"""
#Type: Variable
#Description: The MCode compatible device has four 32 bit user registers
#    to contain numerical data. These registers may contain up
#    to 11 digits including the sign and may be used to store and
#    retrieve data to set variables, perform math functions, store
#    and retrieve moves and set conditions for branches and call
#    subroutine.
#Syntax: R<1-4>=<number>
#Range: -2147483647 to 2147483647
#Usage: Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
# - RC (Motor run current)
# - Motor run current
"""
Type: Variable
Description: This variable defines the motor run current in percent.
Syntax: RC= <percent>
Units: Percent
Range: 1 to 100
Default: 25%
Usage: Program/Immediate
"""
# region 
# TESTED
def Set_Motor_Run_Current(percent:int):
    if not (isinstance(percent,int)):
        raise TypeError("Motor run current should be an integer percent!!!")
        
    command = b""

    if(percent >0 and percent<=100):
        command = b"RC=" +  str(percent).encode() + b"\r"
    else:
        raise ValueError("Motor run current should be given as an integer percent 1-100.")
    if(command!=b""):
        _Send_Command(command)
        RC = percent

    
# TESTED
def Read_Motor_Run_Current():
    command = b"PR RC\r"
    response = _Read_Response(command)
    RC = int(response.split(b'\r')[0])
    return RC

# endregion

#!!!!
## MAYBE NOT NEEDED
## - RS (Resume program execution)
## - Resume program execution 
#"""
#Type: Instruction
#Description: This instruction is used to resume a program that has been paused
#    using the PS instruction. Any move that was paused will resume as
#    well. Motion will resume using the normal acceleration profiles.
#Syntax: RS
#Usage: Immediate
#"""
## region 
#
## endregion

#!!!!
# - S (Save to NVM)
# - Save to NVM
"""
Type: Instruction
Description: Saves all variables and flags currently in working memory (RAM)
    to nonvolatile memory (NVM). The previous values in NVM are
    completely overwritten with the new values.
    When the user modifies variables and flags, they are changed in
    working memory (RAM) only. If the S instruction is not executed
    before power is removed from the control module, all modifications
    to variables & flags since the last S will be lost.
Syntax: S
Usage: Program/Immediate
"""
# region 
def Save_Vars_To_NVM():
    command = b"S\r"
    _Send_Command(command)
# endregion

#!!!!
# - SF (Stall factor)
# - Stall factor
"""
Type: Variable
Description: If the encoder is enabled (EE = 1) and the encoder differs
    from the commanded position by more than the specified
    factor, a STALL is indicated. If SM is set to 0, then the motor
    will be stopped when a STALL is detected. If SM=1, the
    motor will not be stopped upon detection of a stall. ST will
    return an ER=86 on stall.
Syntax: SF=<counts>
Units: Encoder counts
Range: 0 to 65000
Default: 15
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Stall_Factor(val:int):
    if not (isinstance(val,int)):
        raise TypeError("Stall factor should be an integer!!!")
        
    command = b""

    if(val >=0 and val<=65000):
        command = b"SF=" +  str(val).encode() + b"\r"
    else:
        raise ValueError("Stall factor should be given as an integer 0-65000.")
    if(command!=b""):
        _Send_Command(command)
        SF = val

    
# TESTED
def Read_Stall_Factor():
    command = b"PR SF\r"
    response = _Read_Response(command)
    SF = int(response.split(b'\r')[0])
    return SF
# endregion

#!!!!
# - SL (Slew axis)
# - Slew Axis
"""
Type: Instruction
Description: The SL instruction will slew the axis at the specified velocity
    in steps per second. The axis will accelerate at the rate
    specified by the A (Acceleration) variable.
    Note that the maximum slew velocity is independent of the
    maximum velocity specified by the VM variable. If a slew
    is commanded at a velocity greater than the setting of VM,
    the axis will accelerate to the SL velocity regardless of the
    setting of VM.
Syntax: SL <velocity>
Units: Motor Steps (EE=0)/Encoder Counts (EE=1)
Range: ±5000000 (EE=0)/±200000 (EE=1)
Usage: Program/Immediate, Read/Write
"""
# region 
# UNTESTED
def Set_Slew_Axis(vel:int):

    if not (isinstance(vel,int)):
        raise TypeError("Slew axis velocity be an integer!!!")
    
    command = b""

    Read_Encoder_Enable()
    #Step Units (Steps/Sec^2)
    if(EE == 0 and vel >= -5000000 and vel <=5000000):
        command = b"SL=" + str(vel).encode() + b"\r"\
    #Encoder Units (Counts/Sec^2)
    elif(EE == 1 and vel >= -200000 and vel <=200000):
        command = b"SL=" + str(vel).encode() + b"\r"
    else:
        if(EE == 0):
            raise ValueError("Currently in Steps units. Integer value expected between -5000000 to 5000000 Steps/Sec.")
        elif(EE == 1):
            raise ValueError("Currently in Encoder units. Integer value expected between 200000 to 200000 Counts/Sec.")
        else:
            raise ValueError("Unknown Encoder Enable (EE) Status - Units Unknown.")
    
    _Send_Command(command)
    SL = vel

    
# UNTESTED
def Read_Slew_Axis():
    command = b"PR SL\r"
    response = _Read_Response(command)
    print (response)
    SL = int(response.split(b'\r')[0])
    return SL
# endregion

#!!!!
# - SM (Stall detect mode)
# - Stall detection mode
"""
Type: Variable
Description: The SM variable specifies the action which will be taken by
    the device when a stall is detected. When set to 0 (default)
    the motion will be stopped upon a stall detection. When
    SM=1, the motor will try to continue the move. In either case
    ST (Stall Flag) will be set.
    The functionality of SM when used with Position Maintenance
    (PM) is listed below:
    If SM = 0 and PM = 1, Position Maintenance will take place
    provided the position does not exceed the Stall Factor (SF).
    If SM = 1 and PM = 1, Position Maintenance will take place
    even if the Stall Factor (SF) is exceeded, unless VI is set too
    high causing the motor to stall.
Syntax: SM <mode>
Mode:   - 0 Motion stops on stall detect (default)
        - 1 Motion will attempt to continue
Default: 0
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Stall_Detect_Mode(mode:int):
    if not (isinstance(mode,int)):
        raise TypeError("Stall detect mode should be an integer!!!")
        
    command = b""

    if(mode in [0,1]):
        command = b"SM=" +  str(mode).encode() + b"\r"
    else:
        raise ValueError("Stall detect mode should be given as either 0 or 1.")
    if(command!=b""):
        _Send_Command(command)
        SM = mode

    
# TESTED
def Read_Stall_Detect_Mode():
    command = b"PR SM\r"
    response = _Read_Response(command)
    SM = int(response.split(b'\r')[0])
    return SM

# endregion

#!!!!
# - SN (Serial number)
# - Serial number
"""
Type: Variable
Description: Keyword allows the user to read the device serial number.
Syntax: PR SN
Usage: Read
"""
# region
# TESTED
def Read_Serial_Number():
    command = b"PR SN\r"
    response = _Read_Response(command)
    SN = int(response.split(b'\r')[0])
    
    return SN
# endregion

#!!!!
# - ST (Stall flag)
# - Stall flag
"""
Type: Flag
Description: The ST flag will be set to 1 when a stall is detected. It is
    the responsibility of the user to reset it to zero (0). Encoder
    function must be enabled (EE=1) in order for a stall flag to set.
Syntax: PR ST
Status: - 0 Not stalled (default)
        - 1 Stalled
Default: 0
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Stall_Flag(flag:bool):
    if not (isinstance(flag,bool)): 
        raise TypeError("Stall flag should be a boolean!!!")
    command = b"SF=" + str(int(flag==True)).encode() + b"\r"
    _Send_Command(command)
    SF = int(flag==True)

    
# TESTED
def Read_Stall_Flag():
    command = b"PR SF\r"
    response = _Read_Response(command)
    SF = int(response.split(b'\r')[0])
    return SF
# endregion


#!!!!
## MAYBE NOT NEEDED
## - TC (Trip capture)
## - Trip capture
#"""
#Type: Variable
#Description: Speed Sets the Capture input trip for I/O 13. Sets one parameter for
#    trip address. The TE command (Trip Enable/Disable TC) is
#    reset when trip occurs. TE must be re-enabled in the main
#    program prior to the next trip if it is to be repeated. The Trip
#    subroutine must use a RETURN (RET) to exit the subroutine,
#    use of a BRANCH will cause stack errors.
#Syntax: TC=<address/label>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - TE (Trip enable)
## - Trip enable
#"""
#Type: Flag
#Description: The trip functions may be combined by adding trip numbers.
#    For example TE=3 will trip on input or on position, TE=63
#    enables all trips. When multiple trips are used only the
#    activated trip function needs to be re-enabled, the other trips
#    will still be enabled.
#Syntax: TE=<trip>
#Range: 0 — 63
#Trip:   - 0: Disabled (default)
#        - 1: Trip on input enabled
#        - 2: Trip on position enabled
#        - 4: Trip on capture (I/O 13) enabled
#        - 8: Trip on time enabled
#        - 16: Trip on relative position
#        - 32: Trip on Hybrid status
#Default: 0 (Off)
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - TI (Trip on input)
## - Trip on input
#"""
#Type: Variable
#Description: Sets up an input event (Trip) for the specified input. There
#    are two parameters for the TI variable. The first specifies
#    which input line to monitor. The second specifies the
#    subroutine that should be executed when the input goes to
#    true. The Trip subroutine must use a RETURN (RET) to exit
#    the subroutine, use of a BRANCH will cause stack errors
#    The TE is reset when a Trip occurs. TE must be re-enabled
#    prior to the next Trip if it is to be repeated.
#Syntax: TI=<input>,<address/label>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion


#!!!!
## MAYBE NOT NEEDED
## - TP (Trip on position)
## - Trip on position
#"""
#Type: Variable
#Description: Sets up an event (trip) for the specified position. There are
#    two parameters for the TP variable. The first specifies the
#    position which will cause the event. The second specifies
#    the subroutine that should be executed when the position is
#    detected.
#    The TE (Trip Enable which Enables/Disables TP) is reset
#    when a Trip occurs. TE must be re-enabled in the main
#    program prior to the next Trip if it is to be repeated. The Trip
#    subroutine must use a RETURN (RET) to exit the subroutine,
#    use of a BRANCH will cause stack errors.
#    Trips should be set BEFORE motion commands in the
#    program.
#Syntax: TP=<position>,<address/label>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - TP (Trip on position)
## - Trip on position
#"""
#Type: Variable
#Description: Sets up an event (trip) for the specified position. There are
#    two parameters for the TP variable. The first specifies the
#    position which will cause the event. The second specifies
#    the subroutine that should be executed when the position is
#    detected.
#    The TE (Trip Enable which Enables/Disables TP) is reset
#    when a Trip occurs. TE must be re-enabled in the main
#    program prior to the next Trip if it is to be repeated. The Trip
#    subroutine must use a RETURN (RET) to exit the subroutine,
#    use of a BRANCH will cause stack errors.
#    Trips should be set BEFORE motion commands in the
#    program.
#Syntax: TP=<position>,<address/label>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion


#!!!!
## MAYBE NOT NEEDED
## - TR (Trip on relative position)
## - Trip on relative position
#"""
#Type: Variable
#Description: Sets up an event (trip) for the specified relative position.
#    There are three parameters for the TR variable.
#    The first specifies the position which will cause the event.
#    The second specifies the subroutine that should be executed
#    when the position is detected, if no subroutine address
#    or label is specified then the High Speed Trip Output will
#    activate. The Trip subroutine must use a RETURN (RET) to
#    exit the subroutine, use of a BRANCH will cause stack errors
#    The third parameter specifies the number of times the trip will
#    repeat. If 0 (default) the trip will repeat infinite times, other
#    wise the range is 1- 65000
#    The TE (Trip Enable which Enables/Disables TR) is reset
#    after repeating the number of relative trips specified. TE
#    must be re-enabled in the main program prior to the next
#    series of Trip on Relative if it is to be repeated. For exampl,
#    if TR=10000,0,25, the Output (S13) will trip 25 times in
#    succession at 100,000 counts relative to the last position.
#    Following these 25 trips the trip must be re-enabled (TE=16).
#    Trips should be set BEFORE motion commands in the
#    program.
#Syntax: TR=<±dist>,<address/label>, <repeat>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - TT (Trip on time)
## - Trip on time
#"""
#Type: Variable
#Description: Sets up a trip based on time. The first parameter is time
#    in mSec. The second parameter specifies the subroutine
#    that should be executed when the time is expired. The Trip
#    subroutine must use a RETURN (RET) to exit the subroutine,
#    use of a BRANCH will cause stack errors
#Syntax: TT=<time>,<address/label>
#Umits: Milliseconds
#Range: 1 to 65535
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
## MAYBE NOT NEEDED
## - UV (Read user variables)
## - Read user variables
#"""
#Type: Variable
#Description: Read User Variables is used with the PR (Print) Instruction to
#    read the value of all user variables.
#Syntax: PR UV
#Usage: Program/Immediate, Read
#"""
## region 
#
## endregion

#!!!!
# - V (Read velocity)
# - Read axis velocity
"""
Type: Variable
Description: The velocity variable is used in conjunction with the PR
    (print) instruction to read the current velocity of the axis in
    counts per second. This variable can also be used with the
    BR and CL instructions to set a condition based upon a
    velocity.
Syntax: PR V
    BR <address/label>, V=<velocity>
    BR <address/label>, V=<velocity>
Usage: Program/Immediate, Read
"""
# region 
def Read_Velocity():
    command = b"PR V\r"
    response = _Read_Response(command)
    V = int(response.split(b'\r')[0])
    return V
# endregion

#!!!!
## MAYBE NOT NEEDED
## - VA (Create user variable)
## - Create user variable name
#"""
#Type: Instruction
#Description: The VA instruction creates a user variable with a 1 or 2
#    character name. Can optionally set value assigned to that
#    variable.
#The restrictions for this command are:
#    - 1. A variable cannot be named after a MCode Instruction, Variable or Flag or Keyword
#    - 2. The first character must be alpha, the second character may be alpha-numeric.
#    - 3. A variable is limited to two characters.
#    - 4. Limited to 192 variables and labels.
#Syntax: VA <char><char>=<value>
#Usage: Program/Immediate, Read/Write
#"""
## region 
#
## endregion

#!!!!
# - VC (Velocity changing)
# - Velocity changing
"""
Type: Flag
Description: The read-only motion flag will be at an active state (1) when
    the velocity of the motor is changing, either accelerating or
    decelerating.
Syntax: PR VC
    BR <addr>, VC=1
    CL <addr>, VC=1
Range: 0/1
Trip:   - 0 Motor stopped or at constant velocity (default)
        - 1 Velocity is changing
Default: 0 (not active)
Usage: Program/Immediate, Read/Write
"""
# region 
#TESTED
def Read_Velocity_Changing_Flag():
    command = b"PR VC\r"
    response = _Read_Response(command)
    VC = int(response.split(b'\r')[0])
    return VC
# endregion

#!!!!
# - VI (Initial velocity)
# - Initial velocity
"""
Type: Variable
Description: Initial velocity for all motion commands. The factory default
    value is 1000 clock pulses (steps) per second.
    The initial velocity for a stepper should be set to avoid the
    low speed resonance frequency and must be set lower than
    the pull in torque of the motor. It must also be set to a value
    lower than VM (Max. Velocity).
Syntax: VI=<velocity>
Units: Motor Steps (EE=0)/Encoder Counts (EE=1)
Range: 1 to (VM –1)
Default: 1000/40
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Initial_Velocity(vel:int):
    if not (isinstance(vel,int)):
        raise TypeError("Stall flag should be an integer!!!")
        
    command = b""
    

    VM = Read_Max_Velocity()
    if(vel > 0 and vel < (VM - 1)):
        command = b"VI=" +  str(vel).encode() + b"\r"
    else:
        raise ValueError("Initial Velocity should be between 1 and (VM-1). VM is currently set to " + str(VM))
    if(command!=b""):
        _Send_Command(command)
        VI = vel

    
# TESTED
def Read_Initial_Velocity():
    command = b"PR VI\r"
    response = _Read_Response(command)
    VI = int(response.split(b'\r')[0])
    return VI
# endregion

#!!!!
# - VM (Maximum velocity)
# - Maximum velocity
"""
Type: Variable
Description: The VM variable specifies the maximum velocity in steps/
    counts per second that the axis will reach during a move
    command.
    VM must be greater than VI.
Syntax: VM=<velocity>
Units: Motor Steps (EE=0)/Encoder Counts (EE=1)
Range: (VI + 1) to 5000000 (EE=0)/200000 (EE=1)
Default: 768000/30720
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Max_Velocity(vel:int):

    if not (isinstance(vel,int)):
        raise TypeError("Max velocity should be an integer!!!")
    
    command = b""

    Read_Encoder_Enable()
    VI = Read_Initial_Velocity()
    #Step Units (Steps/Sec^2)
    if(EE == 0 and vel >= (VI+1) and vel <=5000000):
        command = b"VM=" + str(vel).encode() + b"\r"\
    #Encoder Units (Counts/Sec^2)
    elif(EE == 1 and vel >= (VI+1) and vel <=200000):
        command = b"VM=" + str(vel).encode() + b"\r"
    else:
        if(EE == 0):
            raise ValueError("Currently in Steps units. Integer value expected between (VI+1) to 5000000 Steps/Sec. VI is currently set to " + str(VI))
        elif(EE == 1):
            raise ValueError("Currently in Encoder units. Integer value expected between (VI+1) to 200000 Counts/Sec. VI is currently set to " + str(VI))
        else:
            raise ValueError("Unknown Encoder Enable (EE) Status - Units Unknown.")
    
    _Send_Command(command)
    VM = vel

    
# TESTED
def Read_Max_Velocity():
    command = b"PR VM\r"
    response = _Read_Response(command)
    VM = int(response.split(b'\r')[0])
    return VM
# endregion

#!!!!
# - VR (Firmware version)
# - Firmware version
"""
Type: Variable
Description: This variable is used in conjunction with the PR instruction read the version of the firmware installed at the factory.
Syntax: PR VR
Usage: Read
"""
# region 
# TESTED
def Read_Firmware_Version():
    command = b"PR VR\r"
    response = _Read_Response(command)
    VR = (response.split(b'\r')[0])
    return VR
# endregion

#!!!!
# - WT (Warning temperature)
# - Warning temperature
"""
Type: Variable
Description: The Warning Temperature variable allows the user to set a
    threshold temperature at which the device will print an error
    71 to the terminal screen if the set temperature is exceeded.
Syntax: WT=<temp>
Units: Degrees C
Range: 0 to 84
Default: 80
Usage: Program/Immediate, Read/Write
"""
# region 
# TESTED
def Set_Warning_Temperature(temp:int):

    if not (isinstance(temp,int)):
        raise TypeError("Warning temperature should be an integer!!!")
    
    command = b""

    if(temp >= 0 and temp <=84):
        command = b"WT=" + str(temp).encode() + b"\r"
    else:
        raise ValueError("Warning temperature should be given as an integer in the range 0-84 degC.")
    
    _Send_Command(command)
    WT = temp

    
# TESTED
def Read_Warning_Temperature():#Max_Velocity():
    command = b"PR WT\r"
    response = _Read_Response(command)
    WT = int(response.split(b'\r')[0])
    return WT
# endregion





#INITIAL TESTING FUNCTIONS: TO BE REMOVED OR INCORPORATED AS GLOBAL FUNCTION


# Sends write commands to disable the limit switches by making them active low (cable must be disconnected from limit switches on translator)
def DisableLimitSwitches():

    global Ser
    Ser.write(b"S1 2,0,0\r")    
    Ser.write(b"S2 3,0,0\r")    
    _Reset_Input_Buffer()

# Restores the limit switch settings to be active high
def RestoreLimitSwitches():
    global Ser
    Ser.write(b"S1 2,1,0\r")    
    Ser.write(b"S2 3,1,0\r")    
    _Reset_Input_Buffer()



# Updates the current position of the motor to the Pos variable
def UpdatePosition():
    global Ser
    global Pos
    _Reset_Input_Buffer()
    Ser.write(b"PR P\r")
    echo = Ser.readline()
    Pos = int(Ser.readline().split(b'\r')[0])


# Updates the current position of the motor to the Pos variable and returns the position value
def GetPosition():
    global Ser
    global Pos
    _Reset_Input_Buffer()
    Ser.write(b"PR P\r")
    echo = Ser.readline()
    Pos = int(Ser.readline().split(b'\r')[0])
    return Pos

# Moves to the specified absolute encoder position
def MoveAbsolute(position):
    global Ser
    Ser.write(b"MA " + str(position).encode() + b"\r")
    WaitForMove()
    #UpdatePosition()

# Moves to the specified relative ammount
def MoveRelative(steps):
    global Ser
    Ser.write(b"MR " + str(steps).encode() + b"\r")
    WaitForMove()
    UpdatePosition()




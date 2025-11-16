# name=NFX Template
# supportedDevices=YOUR DEVICE
#
# author: Nelson F. Fernandez Jr. <nfxbeats@gmail.com>
#
# This is a simple template for the FL Scripting API based on the original AKAI Fire Script
# 
# MIT License - See LICENSE file for details
#
# 


import sys
import general 
import main 


VERSION = "2.2025.1116"
print('NFX TEMPLATE VERSION ' + VERSION)   
scriptMain = main.mainScript()    # your main script file

def CallEx(func, *args, **kwargs):
    '''
    Call a function and handle exceptions
    '''
    try:
        # Execute the provided function with arguments
        return func(*args, **kwargs)
    except Exception as e:
        # Get the traceback object from the exception
        tb = e.__traceback__
        
        # Traverse the traceback to find the last frame
        while tb.tb_next:
            tb = tb.tb_next
        
        # Extract details from the traceback frame
        filename = tb.tb_frame.f_code.co_filename
        line_number = tb.tb_lineno
        func_name = tb.tb_frame.f_code.co_name
        
        # Print the exception details
        print("======================================================")
        print(f"An error occurred: {e}")
        print(f"Exception type: {type(e).__name__}")
        print(f"File: {filename}")
        print(f"Line number: {line_number}")
        print(f"Function name: {func_name}")
        print("======================================================")



def OnInit():
    CallEx(scriptMain.OnInit)

def OnDeInit():
    scriptMain.OnDeInit()

# def OnDisplayZone():
#     Fire.OnDisplayZone()

def OnIdle():
    scriptMain.OnIdle()

def OnMidiIn(event):
    scriptMain.OnMidiIn(event)

def OnMidiMsg(event):
    scriptMain.OnMidiMsg(event)

def OnRefresh(Flags):
    CallEx(scriptMain.OnRefresh, Flags) 

# def OnUpdateLiveMode(LastTrackNum):
#     Fire.OnUpdateLiveMode(1, LastTrackNum)

def OnUpdateBeatIndicator(Value):
    scriptMain.OnUpdateBeatIndicator(Value)

# def OnProjectLoad(status):
#     Fire.OnProjectLoad(status)

def OnDoFullRefresh():
    scriptMain.OnDoFullRefresh()

def OnDirtyChannel(chan, flags):
    scriptMain.OnDirtyChannel(chan, flags)

# def OnSendTempMsg(msg, duration):
#     Fire.OnSendTempMsg(msg, duration)    

# def OnNoteOn(event):
#     Fire.OnNoteOn(event)

# def OnNoteOff(event):
#     Fire.OnNoteOff(event)

# def OnSysEx(event):
#     Fire.OnSysEx(event)

# def OnControlChange(event):
#     Fire.OnControlChange(event)

# def OnProgramChange(event):
#     Fire.OnProgramChange(event)

# def OnPitchBend(event):
#     Fire.OnPitchBend(event)

# def OnKeyPressure(event):
#     Fire.OnKeyPressure(event)

# def OnChannelPressure(event):
#     Fire.OnChannelPressure(event)

# def OnMidiOutMsg(event):
#     Fire.OnMidiOutMsg(event)

def OnDirtyMixerTrack(track):
    scriptMain.OnDirtyMixerTrack(track)

# def OnFirstConnect():
#     Fire.OnFirstConnect()

# def OnWaitingForInput():
#     Fire.OnWaitingForInput()

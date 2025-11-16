# Name:     FL Studio MIDI Device Template
# Author:   Nelson F. Fernandez Jr.
# License:  MIT License - See LICENSE file for details
#
"""
The mainScript class represents the NFX version of the device.
"""


import device
import channels
import patterns
import time
import ui 
import transport 
import mixer 
import general
import plugins 
import playlist
import arrangement
import midi


class mainScript():
    """
        this class will implment the template defined in device_XXXXXX.py
    """


    def __init__(self):
        """
        Initialize the mainScript class.
        :return: None
        """
        pass

        
    def OnInit(self):
        """
        implements the OnInit() method
        :return: None
        """
        pass


    def OnDeInit(self):
        """
        De-initialize the mainScript class.
        :return: None
        """
        pass
    
    def OnIdle(self):
        """
        Perform idle tasks for the mainScript class.
        :return: None
        """
        pass
    
    def OnMidiIn(self, event):
        """
        Handle incoming MIDI events.
        :param event: The incoming MIDI event.
        :return: None
        """
        isPressed = event.data2 > 0
        velocity = event.data2
        controlId = event.data1 # the low-level hardware ID for the button/knob/etc. that was pressed/released
        print("--------------------------------[ OnMidiIn: " + str(controlId), "data2: " + str(velocity), "isPressed: " + str(isPressed) + " ]")


    def OnMidiMsg(self, event):
        """
        Handle incoming MIDI messages.
        :param event: The incoming MIDI message.
        :return: None
        """
        controlId = event.data1 # the low-level hardware ID for the button/knob/etc. that was pressed/released
        print("OnMidiMsg: " + str(controlId), "data2: " + str(event.data2)   )  

        # Check PME flags
        isPMESafe = (event.pmeFlags & midi.PME_System) != 0
        if not isPMESafe:
            print("PME not safe", event.pmeFlags)
            event.handled = True
            return 
        

    def OnUpdateBeatIndicator(self, beat_number):
        """
        Handle the update of the beat indicator.
        :param beat_number: The current beat number. 
            This goes in order 1,0,2,0,2,0,2,0 for a 4/4 song 
            1 is the start of a bar, 2 is every beat and 0 are the 'ands'
        :return: None
        """
        # print("OnUpdateBeatIndicator: " + str(beat_number))
        pass 

    def OnDoFullRefresh(self):
        """
        Handle the full refresh of the display.
        :return: None
        """
        # print("OnDoFullRefresh")
        pass

    def OnRefresh(self, Flags):
        """
        Handle the refresh of the display.
        :param Flags: The refresh flags.
        :return: None
        """
        # print("OnRefresh: " + str(Flags))
        pass

        # mixer events
        if midi.HW_Dirty_Mixer_Controls & Flags:
            pass

        # channel events
        if midi.HW_ChannelEvent & Flags:
            pass

        if midi.HW_Dirty_Patterns & Flags:
            pass

        # handle window switching
        if midi.HW_Dirty_FocusedWindow & Flags:
            pass
    
    def OnDirtyChannel(self, chan, flags):
        """
        Process the dirty channel event but handle in OnRefresh()
        :param chan: The channel number.
        :param flags: The dirty flags.
        :return: None
        """
        pass

    def OnDirtyMixerTrack(self, track):
        """
        Process the dirty mixer track event but handle in OnRefresh()
        :param track: The track number.
        :return: None
        """
        pass



#

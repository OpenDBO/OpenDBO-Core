# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guimanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guimanager.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_GUIMANAGER_H__  (preprocessor? i barely know her)
__GUI_GUIMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)

START_GUI

CComponentManager = object  # forward declaration (python: "what is a forward declaration")
CGUIManager_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Root component.
# The GUI manager component is the 'root component' of any GUI system. It
# is responsible channeling input and output from the general clanlib display
# API and into the GUI system.
# The GUI manager must to be the top-level component in any component tree.
# Modal dialog interfaces in clanGUI is archived by constructing a GUI manager
# with a parent component. This will disable the input of the previous GUI, but
# will keep calling its painting signals.

class CGUIManager(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: GUI Manager Constructor
    def __init__(self, rect): ...

    #: GUI Manager Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Returns the currently mouse captured component
    def GetCapturedMouse(self, arg1) -> "CComponent": ...

    #: Returns the currently focused component.
    def GetFocus(self, arg1) -> "CComponent": ...

    #: Returns the currently focused component.
    def GetMouseOver(self, arg1) -> "CComponent": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    #: Popop component Add.
    def AddPopup(self, pComponent) -> "VOID": ...

    #: Popup component Remove.
    def RemovePopup(self, pComponent) -> "VOID": ...

    #: Sets the focus component of the gui.
    def SetFocus(self, pComponent) -> "VOID": ...

    #: Draws the GUI once.
    def Show(self, arg1) -> "VOID": ...

    #: Redraws the GUI continuosly.
    def Run(self, arg1) -> "VOID": ...

    #: Break run loop.
    def Quit(self, arg1) -> "VOID": ...

    #: Tells the GUI to start accepting input.
    def EnableInput(self, key) -> "VOID": ...

    #: Tells the GUI to stop accepting input.
    def DisableInput(self, key) -> "VOID": ...

    #: Sets the GUI in capture mode. [should we move this out of API space? -- mbn]
    def GuiCaptureMouse(self, pComponent) -> "VOID": ...

    #: Takes GUI out of capture mode. [should we move this out of API space? -- mbn]
    def GuiReleaseMouse(self, arg1) -> "VOID": ...

    #: input procedure
    def Input(self, arg1) -> "VOID": ...

    #: window event procedure.
    def Win32EventProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...

    #: Signals
    # public:  (we are all consenting adults here)

    def SigCaptureKeyDown(self, arg1) -> "CSignal_v3<CComponent*, CInputDevice *, const CKey &>": ...
    def SigCaptureKeyUp(self, arg1) -> "CSignal_v3<CComponent*, CInputDevice *, const CKey &>": ...
    def SigCaptureMouseMove(self, arg1) -> "CSignal_v3<int,int,int>": ...
    def SigCaptureMouseUp(self, arg1) -> "CSignal_v1<const CKey&>": ...
    def SigCaptureMouseDown(self, arg1) -> "CSignal_v1<const CKey&>": ...
    def SigCaptureEndMouseDown(self, arg1) -> "CSignal_v1<const CKey&>": ...
    def SigCaptureWheelMove(self, arg1) -> "CSignal_v3<int,short,CPos&>": ...

    def GetpGUIManager_Generic(self) -> "CGUIManager_Generic":  #/ woosungs_test
        return m_pImpl
    #! Implementation:
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class WIN32EVENT:
        self.hWnd: "HWND" = None
        self.uMsg: "UINT" = None
        self.wParam: "WPARAM" = None
        self.lParam: "LPARAM" = None
        def __init__(self, hwnd, uM, wP, lP):
            hWnd = hwnd,uMsg = uM,wParam = wP,lParam = lP

    self.m_stlInput: "list" = None

    self.m_pImpl: "CGUIManager_Generic" = None

    def InputPush(self, hWnd, uMsg, wParam, lParam) -> "VOID": ...
    #: input process
    def InputProcess(self, hWnd, uMsg, wParam, lParam) -> "bool": ...

END_GUI

# #endif

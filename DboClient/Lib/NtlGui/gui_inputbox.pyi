# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_inputbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_inputbox.h` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_INPUTBOX_H__  (preprocessor? i barely know her)
__GUI_INPUTBOX_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)

# typedef void (*CallGuiInputBoxFocus)(bool bGotFocus)

def LinkGuiInputBoxFocus(fn) -> None: ...
def UnLinkGuiInputBoxFocus() -> None: ...

class INPUT_STYLE(IntEnum):
    IS_PASSWORD = 0x01
    IS_READONLY = 0x02
    IS_NUMBERONLY = 0x04

class IMESTATE(IntEnum):
    IMEUI_STATE_OFF = auto()
    IMEUI_STATE_ON = auto()
    IMEUI_STATE_ENGLISH = auto()
class IMELOCALSTATE(IntEnum):
    INDICATOR_NON_IME = auto()
    INDICATOR_CHS = auto()
    INDICATOR_CHT = auto()
    INDICATOR_KOREAN = auto()
    INDICATOR_JAPANESE = auto()

START_GUI

CScrollBar = object  # forward declaration (python: "what is a forward declaration")
CInputBox_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Inputbox component
class CInputBox(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: InputBox Constructor
    def __init__(self, pParent, pSurfaceManager, dwStyle=0): ...

    #: InputBox Constructor
    def __init__(self, rtRect, pParent, pSurfaceManager, dwStyle=0): ...

    #: InputBox Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)
    #: Returns the inputfield text.
    def GetText(self, arg1) -> "WCHAR": ...

    #: Returns the length of the inputfield text.
    def GetLength(self, arg1) -> "int": ...

    #: Returns the maximum permitted length of the text.
    def GetMaxLength(self, arg1) -> "int": ...

    #: Returns the surface used.
    def GetSurface(self, arg1) -> "list": ...

    #: Returns Current Saved IME State
    def GetCurrentIMEState(self, arg1) -> "INT": ...

    def IsNumberOnly(self, arg1) -> "BOOL": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: If necessary the text is truncated to get_max_length().
    def SetText(self, text) -> "VOID": ...

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: If necessary the text is truncated to get_max_length().
    def SetText(self, text) -> "VOID": ...

    #: Sets the line edit contents to a plain text containing the printed value of num.
    def SetText(self, number) -> "VOID": ...

    #: Sets the line edit text to text, clears the selection and moves the cursor to the end of the line.
    #: If necessary the text is truncated to get_max_length().
    def SetText(self, text) -> "VOID": ...

    #: Set the maximum length of the text in the editor.
    def SetMaxLength(self, length) -> "VOID": ...

    #: Syntactic sugar for set_text("").
    def Clear(self) -> "VOID": ...

    #: Sets the password flag to on.
    def SetPasswordMode(self, bPwMode) -> "VOID": ...

    def SetNumberOnly(self, bNumberMode) -> "VOID": ...

    #: Sets the multiline flag to on.
    def SetMultilineMode(self, bMultilineMode) -> "VOID": ...

    #: Sets the multiline interval.
    def SetLineInterval(self, nInterval) -> "VOID": ...

    #: Sets the readonly flag to on.
    def SetReadOnly(self, bReadOnly) -> "VOID": ...

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    #: Set the text color
    def SetTextColor(self, color) -> "VOID": ...

    #: Set the text background color
    def SetTextBkColor(self, color) -> "VOID": ...

    #: Set the text background mode
    #: BK_OPAQUE or BK_TRANSPARENT
    def SetTextBkMode(self, nBkMode) -> "VOID": ...

    #: Set Caret Draw show
    def ShowCaret(self, arg1) -> "VOID": ...

    #: Set Caret Draw hide
    def HideCaret(self, arg1) -> "VOID": ...

    #: Set Caret Size
    def SetCaretSize(self, nWidth, nHeight) -> "VOID": ...

    #: Set Caret Color
    def SetCaretColor(self, byRed, byGreen, byBlue, byAlpha) -> "VOID": ...

    #: Set IME english.
    def SetEnglishMode(self, arg1) -> "VOID": ...

    def SetEnglishModeDefault(self) -> "VOID": ...

    #: Set IME hangle.
    def SetNativeMode(self, arg1) -> "VOID": ...

    #: Set IME DefaultNativeMode
    def SetNativeModeDefault(self, arg1) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)
    #: This signal is emitted whenever text is changed in the inputfield.
    #- const std::string & - Contains the new string.
    def SigChanged(self, arg1) -> "CSignal_v1<const str &>": ...

    #: This signal is emitted when enter is pressed in the inputfield.
    def SigReturnPressed(self, arg1) -> "CSignal_v0": ...

    #: This signal is emitted when space is released in the inputfield.
    def SigSpaceUp(self) -> "CSignal_v0": ...

    #: This signal is emitted whenever some character is changed/added/removed, cursor moved etc.
    def SigActivity(self, arg1) -> "CSignal_v0": ...

    #: This singal is emitted to all of inputbox when ime changed.
    def SigIMEChanged(self, arg1) -> "CSignal_v1<INT>": ...

    # virtual operator
    # public:  (we are all consenting adults here)

    #: Called when SetAlpha Function
    def SigCharChanged(self, arg1) -> "CSignal_v1<int>": ...

    #: This signal is emitted when esc key up in the inputfield.
    def SigEscKeyUp(self, arg1) -> "CSignal_v0": ...

    def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    def ResizeSurface(self, arg1) -> "VOID": ...

    def CalcScrollBarRect(self, prtScrollBar, nScrollBarWidth) -> "VOID": ...

    # Signals
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnGotFocus(self, arg1) -> "VOID": ...
    def OnLostFocus(self, arg1) -> "VOID": ...
    def OnKeyDown(self, arg1, arg2, CKey) -> "VOID": ...
    def OnKeyUp(self, arg1, arg2, CKey) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    def OnTimer(self, arg1) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotGotFocus: "CSlot" = None
    self.m_SlotLostFocus: "CSlot" = None
    self.m_SlotKeyDown: "CSlot" = None
    self.m_SlotKeyUp: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    #! Variables
    self.m_pScrollBar: "CScrollBar" = None

    self.m_hTimer: "CTimerHandle" = None

    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CInputBox_Generic" = None
    # friend class CInputBox_Generic  (python has no friends)

END_GUI

# #endif

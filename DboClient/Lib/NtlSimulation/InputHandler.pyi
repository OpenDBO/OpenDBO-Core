# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/InputHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/InputHandler.h` (186 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: InputHandler.h
# Author		: HyungSuk, Jang
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 8. 26
# Abstract		: Input handler
#
# Desc         :
#

# #ifndef __INPUT_HANDLER_H__  (preprocessor? i barely know her)
__INPUT_HANDLER_H__ = True

from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlActionMapDef import *  # noqa: F403 (it is fine)

INPUT_HANDLE = void

class EMouseBtn(IntEnum):
    MOUSE_LBTN = auto()
    MOUSE_MBTN = auto()
    MOUSE_RBTN = auto()

class EMouseFlag(IntEnum):
    MF_LBUTTON = 0x0001  # mouse left button
    MF_RBUTTON = 0x0002  # mouse right button
    MF_SHIFT = 0x0004  # keyboard shift key
    MF_CONTROL = 0x0008  # keyboard control key
    MF_MBUTTON = 0x0010  # mouse middle button

@dataclass  # was a struct
class SKeyData:
    self.uiChar: "int" = None
    self.uiRepCount: "int" = None

@dataclass  # was a struct
class SMouseData:
    self.uiFlags: "int" = None
    self.iPosX: "int" = None
    self.iPosY: "int" = None
    self.zDelta: "short" = None
    self.chBtnType: "char" = None
    self.bDblClick: "bool" = None
    self.uiDownDeltaTime: "int" = None

#
# \brief Mouse capture (as tw): while a mouse button is held over the world the cursor is hidden and kept in the
# middle of the window, the listeners get a virtual position built from the (clamped) mouse deltas, so dragging the
# camera never stops at the screen edge. The cursor goes back to where the button was pressed on release.
@dataclass  # was a struct
class SMouseCapture:
    self.uiButtonMask: "int" = None  # buttons holding the capture
    self.ptRestore: "POINT" = None  # screen position of the cursor when the capture started
    self.ptLast: "POINT" = None  # last real cursor position (screen), the middle of the window
    self.ptPress: "POINT" = None  # virtual position (client) where the capture started
    self.ptVirtual: "POINT" = None  # virtual position (client) given to the listeners
    self.bCursorHidden: "bool" = None

class CInputHandler:
    # private:  (we are all consenting adults here)

    list m_listKeyDown
    list m_listKeyUp
    list m_listMouseDown
    list m_listMouseUp
    list m_listMouseMove
    list m_listMouseWheel

    self.m_bActive: "RwBool" = None

    self.m_bMouseCaptureEnable: "RwBool" = None
    self.m_hMouseCaptureWnd: "HWND" = None
    self.m_sMouseCapture: "SMouseCapture" = None

    self.g_LastKeyData: "SKeyData" = None
    self.g_LastMouseData: "SMouseData" = None

    def GetMouseCaptureCenter(self, ptCenter) -> "bool": ...
    def IsMouseCaptureWndForeground(self) -> "bool": ...
    def BeginMouseCapture(self, chBtnType, nPosX, nPosY, bDblClick) -> None: ...
    def EndMouseCapture(self, chBtnType, nPosX, nPosY) -> None: ...
    def RestoreMouseCursor(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CInputHandler": ...

    def IsActive(self) -> "RwBool":
        return m_bActive

    def SetActive(self, bActive) -> None:
        m_bActive = bActive

    def GetLastKeyData(self) -> "SKeyData":
        return &g_LastKeyData
    def GetLastMouseData(self) -> "SMouseData":
        return &g_LastMouseData

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkKeyDown(self, cbclass, uiKeyData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listKeyDown.push_back(pWidget)
        return pWidget

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkKeyUp(self, cbclass, uiKeyData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listKeyUp.push_back(pWidget)
        return pWidget

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkMouseDown(self, cbclass, uiMouseData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listMouseDown.push_back(pWidget)
        return pWidget

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkMouseUp(self, cbclass, uiMouseData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listMouseUp.push_back(pWidget)
        return pWidget

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkMouseMove(self, cbclass, uiMouseData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listMouseMove.push_back(pWidget)
        return pWidget

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkMouseWheel(self, cbclass, uiMouseData) -> "INPUT_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget1<Callbackclass> (cbclass,callback)
        m_listMouseWheel.push_back(pWidget)
        return pWidget

    def UnLinkKeyDown(self, handle) -> None: ...
    def UnLinkKeyUp(self, handle) -> None: ...
    def UnLinkMouseDown(self, handle) -> None: ...
    def UnLinkMouseUp(self, handle) -> None: ...
    def UnLinkMouseMove(self, handle) -> None: ...
    def UnLinkMouseWheel(self, handle) -> None: ...

    def KeyDownHandler(self, uiChar, uiRepCount) -> None: ...
    def KeyUpHandler(self, uiChar, uiRepCount) -> None: ...
    def MouseDownHandler(self, uiFlags, nPosX, nPosY, chBtnType, bDblClick) -> None: ...
    def MouseUpHandler(self, uiFlags, nPosX, nPosY, chBtnType, uiDeltaTime) -> None: ...
    def MouseMoveHandler(self, uiFlags, nPosX, nPosY) -> None: ...
    def MouseWheelHandler(self, uiFlags, shDelta, nPosX, nPosY) -> None: ...

    # mouse capture
    def EnableMouseCapture(self, hWnd, bEnable) -> None: ...
    def UpdateMouseCapture(self) -> None: ...  #/< keeps the cursor in the middle of the window (every frame)
    def ReleaseMouseCapture(self) -> None: ...  #/< ends the capture (window lost the focus, ...)
    def IsMouseCaptured(self) -> "RwBool":
        return m_sMouseCapture.uiButtonMask != 0

# #endif

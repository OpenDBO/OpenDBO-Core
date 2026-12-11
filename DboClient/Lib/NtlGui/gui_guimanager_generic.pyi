# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guimanager_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guimanager_generic.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_GUIMANAGER_GENERIC_H__  (preprocessor? i barely know her)
__GUI_GUIMANAGER_GENERIC_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_guimanager import *  # noqa: F403 (it is fine)
from inputdevice import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
from key import *  # noqa: F403 (it is fine)

START_GUI

class CGUIManager_Generic:
    # Construction:
    # public:  (we are all consenting adults here)
    def __init__(self, pOwner): ...

    def __del__(self): ...

    # Attributes:
    # public:  (we are all consenting adults here)

    def GetCapturedMouse(self, arg1) -> "CComponent": ...
    def GetFocus(self, arg1) -> "CComponent": ...
    def GetMouseOver(self, arg1) -> "CComponent": ...

    # Operations:
    # public:  (we are all consenting adults here)

    def SetFocus(self, pComponent) -> "VOID": ...

    def AddPopup(self, pComponent) -> "VOID": ...

    def RemovePopup(self, pComponent) -> "VOID": ...

    def Run(self, arg1) -> "VOID": ...

    def Show(self, arg1) -> "VOID": ...

    def IsEnableInput(self, arg1) -> "bool": ...

    def EnableInput(self, key) -> "VOID": ...

    def DisableInput(self, key) -> "VOID": ...

    def GuiCaptureMouse(self, pComponent) -> "VOID": ...

    def GuiReleaseMouse(self, arg1) -> "VOID": ...

    def Quit(self, arg1) -> "VOID": ...

    # Implementation:
    # public:  (we are all consenting adults here)

    def OnKeyPress(self, arg1, CKey) -> "VOID": ...
    def OnCharPress(self, arg1, CKey) -> "VOID": ...
    def OnKeyRelease(self, arg1, CKey) -> "VOID": ...
    def OnMouseMove(self, int, int, int) -> "VOID": ...
    def OnMouseWheel(self, nFalgs, shDelta, nX, nY) -> "VOID": ...
    def OnMouseDown(self, CKey, int, int) -> "VOID": ...
    def OnMouseUp(self, CKey, int, int) -> "VOID": ...

    def SendMsg(self, nMsg, lParam, wParam) -> "VOID": ...
    def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...

    def FindFocusComponent(self, pDevice, key) -> "CComponent": ...
    def DoMouseEnterLeave(self, nX, nY, pNewFocus) -> "VOID": ...
    def TabNext(self, arg1) -> "CComponent": ...
    def TabPrevious(self, arg1) -> "CComponent": ...
    def FindHighestTabID(self, pComponent) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_bQuitRun: "bool" = None
    self.m_pOwner: "CGUIManager" = None
    self.m_pParent: "CGUIManager" = None

    self.m_nCurrTabID: "int" = None

    list m_listPopup

    self.m_pCompFocus: "CComponent" = None
    self.m_pCompCaptureMouse: "CComponent" = None
    self.m_pCompMouseOver: "CComponent" = None

    self.m_pCompDrag: "CComponent" = None
    self.m_nDataDrag: "int" = None
    self.m_bDrag: "bool" = None
    self.m_ptDragStartPos: "CPos" = None

    self.m_fZoomFactor_Width: "float" = None
    self.m_fZoomFactor_Height: "float" = None

    DISABLE_INPUT = dict
    DISABLE_INPUT_IT = dict.iterator
    self.m_mapDisableInput: "DISABLE_INPUT" = None

    # public:  (we are all consenting adults here)

    CSignal_v3<CComponent*, CInputDevice *, const CKey &> m_SigCaptureKeyDown
    CSignal_v3<CComponent*, CInputDevice *, const CKey &> m_SigCaptureKeyUp
    self.m_SigCaptureMouseMove: "CSignal_v3<int,int,int>" = None
    CSignal_v1<const CKey &> m_SigCaptureMouseUp
    CSignal_v1<const CKey&> m_SigCaptureMouseDown
    CSignal_v1<const CKey&> m_SigCaptureEndMouseDown
    CSignal_v3<int,short,CPos&> m_SigCaptureWheelMove

    #: Signals
    # private:  (we are all consenting adults here)

    self.m_SlotBeforeRemove: "CSlot" = None

    def OnBeforeRemove(self, pComp) -> "VOID": ...

END_GUI

# #endif

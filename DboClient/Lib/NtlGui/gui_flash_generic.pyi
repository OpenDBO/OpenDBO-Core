# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_flash_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_flash_generic.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_FLASH_GENERIC_H__  (preprocessor? i barely know her)
__GUI_FLASH_GENERIC_H__ = True

from gui_Flash import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from NtlFlasher import *  # noqa: F403 (it is fine)

# #ifdef FMOD_SOUND_ATTACHED_TO_GUI
from NtlSoundManager import *  # noqa: F403 (it is fine)
# #endif

START_GUI

#////////////////////////////////////////////////////////////////////////////////////
# Flash Library
# desc : Flash Library
#////////////////////////////////////////////////////////////////////////////////////

SCALEFORM_GFX = True

# #ifndef SCALEFORM_GFX
CGuiFlashObject = VOID
# #else
CGuiFlashObject = CNtlFlasher
# #endif

class CFlash_Generic:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class _stFSCallBackData:
        self.m_strCommand: "str" = None
        self.m_strArgs: "str" = None

        def __init__(self, szCommond, szArgs):
            m_strCommand = szCommond
            m_strArgs = szArgs

    @dataclass  # was a struct
    class _stMovieEndData:
        self.m_bMovieEndCallBack: "BOOL" = None

        def Clear(self, arg1) -> "VOID":
            m_bMovieEndCallBack = False
        def DoSendMovieEndCallBack(self, arg1) -> "BOOL":
            return m_bMovieEndCallBack
        def SendMovieEndCallBack(self, arg1) -> "VOID":
            m_bMovieEndCallBack = True

    # Construction & Destruction
    def __init__(self, pSelf, pFileName, bUseFont, bOriginalSize, bScissor): ...
    def __del__(self, arg1): ...

    # Operation:
    def Load(self, pFileName, bOriginalSize) -> "BOOL": ...
    def Unload(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def SetVariable(self, path, pValue) -> "BOOL": ...
    def SetVariable(self, path, pValue) -> "BOOL": ...
    def SetVariableFloat(self, path, fValue) -> "BOOL": ...
    def SetVariableArray(self, type, path, index, pData, count) -> "BOOL": ...

    def GetVariable(self, path) -> "CHAR": ...
    def GetVariableWideStr(self, path) -> "WCHAR": ...
    def GetVariableFloat(self, path) -> "FLOAT": ...
    def GetVariableArray(self, type, path, index, pData, count) -> "BOOL": ...

    def Invoke(self, path, parameter, args) -> "CHAR": ...

    # Attributes:
    def GetFrameResolution(self, arg1) -> "CRectangle": ...
    def GetFrameCount(self, arg1) -> "INT": ...
    def GetFrameRate(self, arg1) -> "FLOAT": ...
    def IsPlayMovie(self, arg1) -> "BOOL": ...
    def SetResizeType(self, eResizeType) -> "VOID": ...
    def SetFrameCallback(self, bSet) -> "VOID": ...
    def HasFrameCallback(self, arg1) -> "BOOL": ...

    def GetCurrentFrame(self, arg1) -> "DWORD": ...
    def GotoFrame(self, dwFrame) -> "VOID": ...

    # Implementation:
    def SetFlashPosition(self, arg1) -> "VOID": ...

    #! CallBack
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnResize(self, nOldCX, nOldCY) -> "VOID": ...
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseWheel(self, nFlags, shDelta, ptPos) -> "VOID": ...
    def OnKeyDown(self, pComponent, pInputDevice, key) -> "VOID": ...
    def OnKeyUp(self, pComponent, pInputDevice, key) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    def OnSetAlpha(self, ucAlpha) -> "VOID": ...
    def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    def OnFSCallBack(self, szCommand, szArgs) -> "INT": ...

    self.m_SlotMove: "CSlot" = None
    self.m_slotResize: "CSlot" = None
    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None

    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseUp: "CSlot" = None
    self.m_SlotMouseMove: "CSlot" = None
    self.m_SlotMouseWheel: "CSlot" = None
    self.m_SlotKeyDown: "CSlot" = None
    self.m_SlotKeyUp: "CSlot" = None
    self.m_SlotMouseLeave: "CSlot" = None

    self.m_SlotSetAlpha: "CSlot" = None
    self.m_SlotSetColor: "CSlot" = None

    # public:  (we are all consenting adults here)
    #! Signal
    CSignal_v1<gui.CComponent*> m_sigMovieEnd
    CSignal_v2<const char*,const char*> m_sigFSCallBack

    #! Variable
    self.m_pFlashObject: "CGuiFlashObject" = None

    self.m_pFlash: "CFlash" = None

    self.m_stMovieEndData: "stMovieEndData" = None
    self.m_vecFSCallBackData: "list" = None

    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    self.m_hSound: "SOUND_HANDLE" = None
    self.m_hBGM: "SOUND_HANDLE" = None
    # #endif

    # public:  (we are all consenting adults here)
    # Static Function
    def CreateFlashManager(self, hWnd) -> "BOOL": ...
    def DeleteFlashManager(self, arg1) -> "VOID": ...
    def ResetFlashRenderer(self, arg1) -> "VOID": ...
    def ParseFlashFont(self, pFilename) -> "BOOL": ...
    def SetScreenSize(self, nWidth, nHeight) -> "VOID": ...

END_GUI

# #endif

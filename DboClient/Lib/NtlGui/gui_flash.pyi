# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_flash.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_flash.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CFlash
# Desc: Flash
#
# 2007.07.16 Peessi@hitel.net   -
#
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_FLASH_H__  (preprocessor? i barely know her)
__GUI_FLASH_H__ = True

from gui_component import *  # noqa: F403 (it is fine)

START_GUI

CFlash_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Flash component
class CFlash(CComponent):
    # public:  (we are all consenting adults here)
    #: Enumuration
    class eRESIZETYPE(IntEnum):
        NOSCALE = auto()
        SHOWALL = auto()
        EXACTFIT = auto()
    class eARRAYTYPE(IntEnum):
        SA_INT = auto()
        SA_DOUBLE = auto()
        SA_FLOAT = auto()
        SA_STRING = auto()
        SA_WSTRING = auto()

    #: Flash Constructor
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtPos, pParent, pSurfaceManager, pFlashFIleName, bUseFont=False, bOriginalSize=False, bScissor=False): ...
    # bOriginalSize : 로딩시 원본리소스의 크기로 지정.
    # bParentScissor : 부모 영역 밖, 자기 영역 밖으로 나갈때 클리핑.

    #: Flash Destructor
    def __del__(self, arg1): ...

    #! Attributes:
    def AutoRewind(self, bAutoRewind) -> "VOID": ...
    def SetResizeType(self, eResizeType) -> "VOID": ...
    def SetUseFont(self, bUseFont) -> "VOID": ...

    def GetFrameResolution(self, arg1) -> "CRectangle": ...  # 플래쉬의 원본(작업) 크기
    def GetFrameCount(self, arg1) -> "INT": ...
    def GetFrameRate(self, arg1) -> "FLOAT": ...

    def GetCurrentFrame(self, arg1) -> "DWORD": ...
    def GotoFrame(self, dwFrame) -> "VOID": ...

    def IsPlayMovie(self, arg1) -> "BOOL": ...

    def SetFrameCallback(self, bSet) -> "VOID": ...
    def HasFrameCallback(self, arg1) -> "BOOL": ...

    # ex: SetVariable( "_root._object.width", "60" );
    def SetVariable(self, path, pValue) -> "BOOL": ...
    def SetVariable(self, path, pValue) -> "BOOL": ...
    def SetVariableFloat(self, path, fValue) -> "BOOL": ...
    def SetVariableArray(self, type, path, index, pData, count) -> "BOOL": ...

    # ex: GetVariable( "_root._object.x" );
    def GetVariable(self, path) -> "CHAR": ...
    def GetVariableWideStr(self, path) -> "WCHAR": ...
    def GetVariableFloat(self, path) -> "FLOAT": ...
    def GetVariableArray(self, type, path, index, pData, count) -> "BOOL": ...

    # ex: Invoke( "_root._object.gotoAndPlay", "%s,%d", "on", 1 ); return Null은 함수를 못찾았을때, "undefine"은 함수는 찾았지만 리턴값이 없을때.
    def Invoke(self, path, parameter, *args) -> "CHAR": ...

    #! Operations:
    def Load(self, pFlashFile, bOriginalSIze=False) -> "BOOL": ...  # bOriginalSize : 로딩시 원본리소스의 크기로 지정.
    def Unload(self, arg1) -> "VOID": ...

    def Update(self, fElapsedTime) -> "VOID": ...

    def PlayMovie(self, bPlay) -> "VOID": ...
    def RestartMovie(self, arg1) -> "VOID": ...

    def Rotate(self, nDegree) -> "VOID": ...  # + : 시계방향, - : 반시계방향

    def Show(self, bShow) -> "VOID": ...

    #! Signals
    def SigMovieEnd(self, arg1) -> "CSignal_v1<gui.CComponent*>": ...
    def SigFSCallBack(self, arg1) -> "CSignal_v2<const char*,const char*>": ...

    # private:  (we are all consenting adults here)
    #! Implementation:

    # protected:  (we are all consenting adults here)
    #! Variables
    self.m_pImpl: "CFlash_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return

    # friend class CFlash_Generic  (python has no friends)

END_GUI

# #endif

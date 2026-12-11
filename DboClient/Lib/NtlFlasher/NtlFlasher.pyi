# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFlasher/NtlFlasher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFlasher/NtlFlasher.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: NtlFlasher.h
# Desc: GFx Scaleform Integration Class.
#
# 2006.07.13 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __NTL_FLASHER_H__  (preprocessor? i barely know her)
__NTL_FLASHER_H__ = True

# GFx
from GFxPlayer import *  # noqa: F403 (it is fine)
from GFxLoader import *  # noqa: F403 (it is fine)
from GRendererD3D9 import *  # noqa: F403 (it is fine)
from GFxFontLib import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)


class FlasherMemoryFile(GMemoryFile):
    # public:  (we are all consenting adults here)
    def __init__(self, pFilename, pBuffer, sizeBuffer):
        super().__init__()  # was a C++ initializer list: GMemoryFile( pFilename, pBuffer, sizeBuffer )
        m_pDataPointerForDelete = pBuffer

    def __del__(self):
        NTL_ARRAY_DELETE( m_pDataPointerForDelete )

    self.m_pDataPointerForDelete: "BYTE" = None


class CNtlFlasher:
    # public:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, szFileName, nID) -> "BOOL": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "BOOL": ...  # return FALSE -> 한타임 종료됨.
    def Render(self, arg1) -> "VOID": ...

    def GetResolutionWidth(self, arg1) -> "INT":
        return m_nResolutionWidth
    def GetResolutionHeight(self, arg1) -> "INT":
        return m_nResolutionHeight
    def GetFrameCount(self, arg1) -> "INT": ...
    def GetFrameRate(self, arg1) -> "FLOAT": ...

    def GetCurrentFrame(self, arg1) -> "DWORD": ...
    def GotoFrame(self, dwFrame) -> "VOID": ...

    def SetPosition(self, nScreenX, nScreenY, nWidth, nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight, bClipping=False) -> "VOID": ...
    def SetRotate(self, nDegree) -> "VOID": ...  # + : clock, - : counter clock
    def SetAlpha(self, ucAlpha) -> "VOID": ...

    def SetResizeType(self, eResizeType) -> "VOID": ...
    def SetUseFont(self, bUseFont) -> "VOID":
        m_bUseFont = bUseFont

    def IsPlay(self, arg1) -> "BOOL": ...
    def Play(self, bPlay) -> "VOID": ...

    def HasFrameCallback(self, arg1) -> "BOOL":
        return m_bFrameCallback
    def SetFrameCallback(self, bUse) -> "VOID":
        m_bFrameCallback = bUse

    def RestartMovie(self, arg1) -> "VOID": ...

    def IsAutoRewind(self, arg1) -> "BOOL":
        return m_bAutoRewind
    def AutoRewind(self, bAutoRewind) -> "VOID":
        m_bAutoRewind = bAutoRewind

    #! Control
    def OnMouseMove(self, nX, nY) -> "VOID": ...
    def OnMouseButton(self, button, bDown, nX, nY) -> "VOID": ...
    def OnMouseWheel(self, nDelta, nX, nY) -> "VOID": ...
    def OnKeyEvent(self, key, info, bDown) -> "VOID": ...

    def GetMovie(self, arg1) -> "GFxMovieView":
        return m_pMovie.GetPtr()
    def GetMovieDef(self, arg1) -> "GFxMovieDef":
        return m_pMovieDef.GetPtr()

    def GetFileName(self) -> "str":
        return m_strFileName
    def GetUniqueID(self) -> "int":
        return m_id

    # protected:  (we are all consenting adults here)
    #! Implementation
    def SetViewPortRect(self, nX, nY, nWidth, nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight, bClipping) -> "VOID": ...

    #! Variable
    self.m_pMovieDef: "GPtr<GFxMovieDef>" = None
    self.m_pMovie: "GPtr<GFxMovieView>" = None

    self.m_pImageCreator: "GPtr<GFxImageCreator>" = None
    self.m_pRenderConfig: "GPtr<GFxRenderConfig>" = None

    self.m_nScreenX: "INT" = None
    self.m_nScreenY: "INT" = None
    self.m_nWidth: "INT" = None
    self.m_nHeight: "INT" = None
    self.m_nResolutionWidth: "INT" = None
    self.m_nResolutionHeight: "INT" = None

    self.m_bPlay: "BOOL" = None
    self.m_bAutoRewind: "BOOL" = None
    self.m_bFrameCallback: "BOOL" = None
    self.m_bUseFont: "BOOL" = None
    self.m_bOutofScreen: "BOOL" = None
    self.m_eScaleModeType: "GFxMovieView.ScaleModeType" = None

    self.m_strFileName: "str" = None
    self.m_id: "int" = None

# #endif//__NTL_FLASHER_H__

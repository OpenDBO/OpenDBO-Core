# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CGlobalIndicator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CGlobalIndicator.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CGlobalIndicator.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_GLOBAL_INDICATOR_H__  (preprocessor? i barely know her)
__C_GLOBAL_INDICATOR_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

g_pGlobalIndicator = CGlobalIndicator.GetInstance()


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CGlobalIndicator
# Desc       :
# Author     :
#=============================================================================

class CGlobalIndicator:
    # private:  (we are all consenting adults here)

    self.m_fCameraMoveSpeedByKeyboard: "RwReal" = None
    self.m_fCameraRotateSpeedByKeyboard: "RwReal" = None
    self.m_fCameraMoveSpeedByMouse: "RwReal" = None
    self.m_fCameraRotateSpeedByMouse: "RwReal" = None

    RwChar m_TextBuffer[16][256]

    # protected:  (we are all consenting adults here)

    # private:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def __init__(self, rcFactory): ...
    self.operator = ( const CGlobalIndicator & rcFactory )

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def GetCameraMoveSpeedByKeyboard(self) -> "RwReal":
        return m_fCameraMoveSpeedByKeyboard
    def SetCameraMoveSpeedByKeyboard(self, fCameraMoveSpeedByKeyboard) -> None:
        m_fCameraMoveSpeedByKeyboard = fCameraMoveSpeedByKeyboard

    def GetCameraRotateSpeedByKeyboard(self) -> "RwReal":
        return m_fCameraRotateSpeedByKeyboard
    def SetCameraRotateSpeedByKeyboard(self, fCameraRotateSpeedByKeyboard) -> None:
        m_fCameraRotateSpeedByKeyboard = fCameraRotateSpeedByKeyboard

    def GetCameraMoveSpeedByMouse(self) -> "RwReal":
        return m_fCameraMoveSpeedByMouse
    def SetCameraMoveSpeedByMouse(self, fCameraMoveSpeedByMouse) -> None:
        m_fCameraMoveSpeedByMouse = fCameraMoveSpeedByMouse

    def GetCameraRotateSpeedByMouse(self) -> "RwReal":
        return m_fCameraRotateSpeedByMouse
    def SetCameraRotateSpeedByMouse(self, fCameraRotateSpeedByMouse) -> None:
        m_fCameraRotateSpeedByMouse = fCameraRotateSpeedByMouse

    def GetTextBuffer(self, iIndex) -> "RwChar":
        return RwChar(m_TextBuffer[iIndex])
    def SetTextBuffer(self, iIndex, pText) -> None:
        rwstrcpy( RwChar(RwChar(m_TextBuffer[iIndex])), pText )

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pInstance: "CGlobalIndicator" = None

    # public:  (we are all consenting adults here)

    def CreateInstance(self) -> "RwBool": ...
    def DestroyInstance(self) -> None: ...
    def GetInstance(self) -> "CGlobalIndicator":
        return m_pInstance



#=============================================================================
# End of Class : CGlobalIndicator
#=============================================================================

# #endif //__C_GLOBAL_INDICATOR_H__

#*****************************************************************************
#
# End of File : CGlobalIndicator.h
#
#*****************************************************************************

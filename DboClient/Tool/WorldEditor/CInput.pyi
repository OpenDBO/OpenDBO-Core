# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInput.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CInput.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CInput.h
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

# #ifndef __C_INPUT_H__  (preprocessor? i barely know her)
__C_INPUT_H__ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Type Forward Definition Table
#-----------------------------------------------------------------------------

SKeyState = object  # forward declaration (python: "what is a forward declaration")


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from BaseType import *  # noqa: F403 (it is fine)
from SKeyState import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Constant Table
#-----------------------------------------------------------------------------

MAX_KEY_COUNT = ( 256 )


#-----------------------------------------------------------------------------
# Type Definition Table
#-----------------------------------------------------------------------------

#=============================================================================
# Name       : CInput
# Desc       :
# Author     :
#=============================================================================

class CInput:
    # protected:  (we are all consenting adults here)

    self.m_pKeyState = [None] * MAX_KEY_COUNT  # was SKeyState[MAX_KEY_COUNT]
    self.m_pMouseState: "SMouseState" = None
    self.m_hWnd: "HWND" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __init__(self, rInput): ...

    def __del__(self):
        Destroy()

    self.operator = ( const CInput & rInput )

    # public:  (we are all consenting adults here)

    def Create(self, hWnd) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self) -> None: ...
    def PostUpdate(self) -> None: ...

    def CreateKeyState(self, iVirtualKeyCode) -> "RwBool": ...
    def DestroyKeyState(self, iVirtualKeyCode) -> None: ...

    def GetKeyState(self, iVirtualKeyCode) -> "SKeyState":
        return m_pKeyState[iVirtualKeyCode]
    def GetMouseState(self) -> "SMouseState":
        return m_pMouseState

    def EnableAllKeyState(self) -> None: ...
    def DisableAllKeyState(self) -> None: ...

    def EnableKeyState(self, iVirtualKeyCode) -> None: ...
    def DisableKeyState(self, iVirtualKeyCode) -> None: ...

    def UpdateMouseWheel(self, iDelta) -> "RwBool": ...
    def IsCursorInClient(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...



#=============================================================================
# End of Class : CInput
#=============================================================================

# #endif //__C_INPUT_H__

#*****************************************************************************
#
# End of File : CInput.h
#
#*****************************************************************************

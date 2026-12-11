# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_dialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_dialog.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CDialog
# Desc: Dialog.
#
# 2006.06.8 Peessi@hitel.net   - DynamicOutline 접합 및 정리.
#
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_DIALOG_H__  (preprocessor? i barely know her)
__GUI_DIALOG_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CDialog_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Dialog component
class CDialog(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Dialog Constructor
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtPos, pParent, pSurfaceManager, bDynamic=False): ...
    def __init__(self, rtPos, pParent, pSurfaceManager, surface, bDynamic=False): ...
    #: Dialog Destructor
    def __del__(self): ...

    #! Attributes:
    #: Returns surface pointer
    def GetSurface(self, arg1) -> "list": ...

    #! Operations:
    def SetFrameSize(self, rtRect) -> "VOID": ...
    def AddSurface(self, surface) -> "VOID": ...
    def AddDynamicSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL) -> "VOID": ...
    def SetMovable(self, bMovable) -> "VOID": ...

    # virtual operator
    def TopTabOrder(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation:

    #! Signals

    # protected:  (we are all consenting adults here)
    #! Variables
    self.m_pImpl: "CDialog_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return

    # friend class CDialog_Generic  (python has no friends)

END_GUI

# #endif

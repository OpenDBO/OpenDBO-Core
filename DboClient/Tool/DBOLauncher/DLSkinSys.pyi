# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLSkinSys.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLSkinSys.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLSkinSys.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from DLEventDef import *  # noqa: F403 (it is fine)


CDLSkinBaseDlg = object  # forward declaration (python: "what is a forward declaration")


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinSys
#
#////////////////////////////////////////////////////////////////////////


class CDLSkinSys:
    # protected:  (we are all consenting adults here)
    self.m_pCurSkinDlg: "CDLSkinBaseDlg" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self) -> "bool": ...
    def Delete(self) -> None: ...

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateSkin(self, uiPublisherID) -> "bool": ...
    def DeleteSkin(self) -> None: ...

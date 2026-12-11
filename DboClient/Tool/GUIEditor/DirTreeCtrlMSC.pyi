# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DirTreeCtrlMSC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DirTreeCtrlMSC.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CDirTreeCtrlMSC
# Desc: 단지 메세지만을 오버라이드하기 위함.
#
# 2006.02.6 Peessi@hitel.net
#-----------------------------------------------------------------------------
# pragma once: Python only imports a module once, so this is now a feature
from DirTreeCtrl import *  # noqa: F403 (it is fine)
from ExtFilter import *  # noqa: F403 (it is fine)

class CDirTreeCtrlMSC(CDirTreeCtrl):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetFullDir(self, strFullPath) -> "CString": ...

    def LoadDevILImage(self, strFullPath, strSubPath) -> None: ...
    def LoadRsr(self, strFullPath, strSubPath) -> None: ...
    def LoadSrf(self, strFullPath, strSubPath) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_extFilter: "CExtFilter" = None
    self.m_strCurrentPath: "CString" = None

    # public:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnNMRclick(self, pNMHDR, pResult) -> "afx_msg void": ...

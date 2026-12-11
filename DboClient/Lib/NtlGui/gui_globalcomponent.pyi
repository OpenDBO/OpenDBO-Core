# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_globalcomponent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_globalcomponent.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CGlobalComponent
# Desc: GUI Library내에서사용되는 Component 관리.
#		 Phase에 관계없이 전역으로 생성되야할 Component의 관리.
#
# 2006.03.6 Peessi@hitel.net
#
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_GLOBALCOMPONENT_H__  (preprocessor? i barely know her)
__GUI_GLOBALCOMPONENT_H__ = True

START_GUI

class CGlobalComponent:
    # public:  (we are all consenting adults here)
    #! Destructor:
    def __del__(self, arg1): ...

    #! Attributes:
    def GetInstance(self) -> "CGlobalComponent": ...

    #! Operations:
    def SetToolTip(self, pToolTip) -> "VOID": ...  # 주의!! : new로 생성한 포인터만 넘겨야 한다.
    def SetToolTip(self, strName) -> "VOID": ...  # 주의!! : CreateComponent가 선행되어야 한다.
    def GetToolTip(self) -> "CToolTip":
        return m_pToolTip

    def CreateComponent(self, rsrFile, srfFile, frmFile, pRsrMgr, pSrfMgr, pFrmMgr, pGuiMgr) -> "VOID": ...
    def DeleteComponent(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pToolTip: "CToolTip" = None
    self.m_hComponentPage: "COMPPAGE_HANDLE" = None

    self.m_pRsrMgr: "CResourceManager" = None
    self.m_pSrfMgr: "CSurfaceManager" = None
    self.m_pFrmMgr: "CComponentManager" = None
    self.m_pGuiMgr: "CComponent" = None

    self.m_strRsr: "str" = None
    self.m_strSrf: "str" = None

    #! Etc:
    def __init__(self, arg1): ...
    def __init__(self, copy): ...

def GetGlobalComponent(arg0) -> "CGlobalComponent":
    return CGlobalComponent.GetInstance()

END_GUI

# #endif//__GUI_GLOBALCOMPONENT_H__

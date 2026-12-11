# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/IconMoveManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/IconMoveManager.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: IconMoveManager.h
# Desc: IconMove
#
# 2006.05.30 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __ICON_MOVE_MANAGER_H__  (preprocessor? i barely know her)
__ICON_MOVE_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)

ICONPICKUP_SIZE = 36
ICONPUSH_SIZEDIFF = 2

class CIconMoveManager(RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    # public:  (we are all consenting adults here)
    def __del__(self, arg1): ...

    #! Access
    def CreateInstance(self, pGuiManager) -> "VOID": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CIconMoveManager": ...

    #! Attribute
    def IsActive(self, arg1) -> "RwBool":  # TRUE : PickUp, FALSE : Empty
        return m_bActive
    def IsEnable(self, arg1) -> "RwBool": ...
    def GetSrcSerial(self, arg1) -> "RwUInt32":
        return m_hSrcSerial
    def GetSrcPlace(self, arg1) -> "RwUInt32":
        return m_eSrcPlace
    def GetSrcSlotIdx(self, arg1) -> "RwUInt32":
        return m_uiSrcSlotIdx
    def GetStackCount(self, arg1) -> "RwUInt32":
        return m_uiStackCount
    def GetImage(self, arg1) -> "VOID":
        return m_surIcon.GetTexture()
    def GetEXData1(self, arg1) -> "RwUInt32":
        return m_ExData1
    def GetEXData2(self, arg1) -> "RwUInt32":
        return m_ExData2
    def GetEXData3(self, arg1) -> "RwUInt32":
        return m_ExData3
    def GetEXData4(self, arg1) -> "RwUInt32":
        return m_ExData4
    def GetEXData5(self, arg1) -> "RwUInt32":
        return m_ExData5

    def IsActiveZenny(self, arg1) -> "RwBool": ...

    #! Operation
    def IconMovePickUp(self, hSrcSerial, eSrcPlace, uiSrcSlotIdx, uiStackCount, pTexture, EXData1=0, EXData2=0, EXData3=0, EXData4=0, EXData5=0) -> "RwBool": ...
    def IconMovePutDown(self, eDestPlace, hDestParentSerial, uiDestSlotIdx) -> "RwBool": ...
    def IconMoveEnd(self, arg1) -> "VOID": ...

    def Render(self, arg1) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! CallBack
    def OnCaptureEndMouseDown(self, key) -> "VOID": ...

    self.m_slotCaptureEndMouseDown: "gui.CSlot" = None

    #! Variable
    self.m_bActive: "RwBool" = None  # DragDrop상태

    self.m_hSrcSerial: "RwUInt32" = None
    self.m_eSrcPlace: "RwUInt32" = None
    self.m_uiSrcSlotIdx: "RwUInt32" = None

    self.m_uiStackCount: "RwUInt32" = None  # 나눈갯수 0 이면 전체.

    self.m_surIcon: "CSurfaceGui" = None

    self.m_ExData1: "RwUInt32" = None  # 확장데이터.
    self.m_ExData2: "RwUInt32" = None
    self.m_ExData3: "RwUInt32" = None
    self.m_ExData4: "RwUInt32" = None
    self.m_ExData5: "RwUInt32" = None

    self.m_pInstance: "CIconMoveManager" = None

def GetIconMoveManager(arg0) -> "CIconMoveManager":
    return CIconMoveManager.GetInstance()

# #endif//__ICON_MOVE_MANAGER_H__

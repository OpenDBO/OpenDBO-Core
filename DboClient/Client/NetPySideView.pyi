# -*- coding: utf-8 -*-
"""
DboClient/Client/NetPySideView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/NetPySideView.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from Windowby3 import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from DBOEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief NetPy 정보를 표시하는 Side View
#
# \date 2009-04-20
# \author agebreak
class CNetPySideViewGui(CSideViewBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class ENetPySideViewHeight(IntEnum):
        NETPY_SIDEVIEW_HEIGHT_NORMAL = 60
        NETPY_SIDEVIEW_HEIGHT_PCBANG = 140
        NETPY_SIDEVIEW_HEIGHT_NFY = 60

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def OnPressESC(self) -> "VOID": ...
    def OnSideViewOpen(self, pData) -> "VOID": ...
    def OnSideViewClose(self) -> "VOID": ...
    def OnSideViewLocate(self, rectSideIcon) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def LocateComponent(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    def SetState(self, type) -> "VOID": ...
    def OnShowInfo(self) -> "VOID": ...  #/< 현재 NetPy 정보를 출력한다
    def OnShowNotify(self) -> "VOID": ...  #/< NetPy 습득 정보를 출력한다.

    # protected:  (we are all consenting adults here)
    self.m_BackPanel: "CWindowby3" = None  #/< 배경
    self.m_type: "eNetPySideViewType" = None  #/< 현재 보여지는 타입

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None

    # 현재 NetPy 정보
    self.m_pstbRemainTimeTitle: "gui.CStaticBox" = None
    self.m_pstbRemainTimeData: "gui.CStaticBox" = None
    self.m_pstbGetTitle: "gui.CStaticBox" = None
    self.m_pstbGetData: "gui.CStaticBox" = None
    self.m_pstbCurrentTitle: "gui.CStaticBox" = None
    self.m_pstbCurrentData: "gui.CStaticBox" = None

    # NetPy 획득 정보
    self.m_pstbGetPoint: "gui.CStaticBox" = None

    self.m_UpdateNetPyInfo: "SDboEventUpdateNetPy" = None  #/< 서버로 부터 받은 NetPy 업데이트 정보
    self.m_dwUpdateNetPyPoint: "DWORD" = None  #/< 획득 포인트
    self.m_fRemainTime: "RwReal" = None  #/< 다음 NetPy 획득까지의 남은 시간
    self.m_fNotifyShowTime: "RwReal" = None  #/< Notify 표시 시간
    self.m_bIsPCBang: "RwBool" = None  #/< PC방인지를 판단한다.

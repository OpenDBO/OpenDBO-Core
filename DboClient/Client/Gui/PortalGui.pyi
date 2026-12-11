# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PortalGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PortalGui.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PortalGui.h
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2007. 10. 22
# Abstract		:
#
# Desc			: CPortalGui
# 포탈 NPC를 클릭하면 나오는 Portal GUI
# 포탈맵에서 가고 싶은 장소를 클릭하면 순간이동 된다.
#

# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from surfaceGui import *  # noqa: F403 (it is fine)


SNtlEventPortalInfoRes = object  # forward declaration (python: "what is a forward declaration")


#The type of icon to be used in the Portal UI
class EPortalIconType(IntEnum):
    E_PORTAL_ICON_START_POINT = auto()  #/< Icon to display the current point
    E_PORTAL_ICON_START_POINT_FOCUS = auto()

    E_PORTAL_ICON_CAMP_ENABLE = auto()  #/< Currently movable icon (camp)
    E_PORTAL_ICON_CAMP_ENABLE_FOCUS = auto()

    E_PORTAL_ICON_TOWN_ENABLE = auto()  #/< Currently movable icon (town)
    E_PORTAL_ICON_TOWN_ENABLE_FOCUS = auto()

    MAX_ICON_TYPE_CNT = auto()

    MAX_ICON_TYPE_NOT = auto()

#/ Structure to pass when displaying portal tooltips
@dataclass  # was a struct
class SPortalTooltip:
    self.nPortalID: "RwUInt32" = None
    self.ePortalIconType: "RwInt32" = None
    self.nZenny: "DWORD" = None

# Status by Portal (The ID of the portal is the key value of the map.)
@dataclass  # was a struct
class SPortalInfo:
    self.m_nIndex: "RwInt32" = None  #/< ID of Portal
    self.m_surIcon: "CSurfaceGui" = None  #/< Surface to display ICon
    self.m_eIconType: "EPortalIconType" = None  #/< Current portal status and icon type
    self.m_nZenny: "DWORD" = None  #/< Consumer zeni (0 if you can not go)
    self.m_bRegist: "RwBool" = None  #/< Whether it is registered
    self.m_bCamp: "bool" = None  # true = camp, false = town
    self.worldId: "RwUInt32" = None

class CPortalGui(CNtlPLGui, RWS.CEventHandler):
    FEARLAND_ID = 14

    class EPortalSearch(IntEnum):
        E_PORTAL_SEARCH_WORLD = auto()
        E_PORTAL_SEARCH_FEARLAND = auto()

        E_PORTAL_SEARCH_COUNT = auto()

    class EPortalGrade(IntEnum):
        E_PORTAL_GRADE_CAMP = 1
        E_PORTAL_GRADE_TOWN = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> "VOID": ...
    def Init(self) -> "VOID": ...

    def SetupPortalInfo(self) -> "VOID": ...  #/< 포탈들의 정보들을 세팅한다 (최초에 한번만 호출)
    def UpdatePortalInfo(self) -> "VOID": ...  #/< 포탈들의 정보들을 업데이트한다.
    def CheckRegist(self, hNPCSerialID) -> "RwBool": ...  #/< 현재 포탈 포인트가 등록되어 있는 곳인지를 체크하고, 등록되어 있지않으면 등록한다.
    def IsConnect(self, nPortalID, nZenny) -> "RwBool": ...  #/< 현재 포인트와 연결되어 있는 포인트인지 확인한다. (등록되어 있으면 True와 필요 Zenny를 반환한다)

    def FindPointIndex(self, nCurrPortalID, nTargetPortalID) -> "RwInt32": ...  #/< 타겟 포탈의 현재포인트에서의 인덱스를 찾아서 반환한다.

    def SetCurrentPortalIndex(self, hNPCSerialID) -> None: ...
    def SetWorldMapSurface(self) -> None: ...

    def HasPortalRegistered(self, portalid) -> "bool": ...  # if avatar has portal registered

    def UpdatePortalIcon(self) -> None: ...  # shows portal icons from current selected map

    def IsRegist(self, nPortalID) -> "RwBool": ...  #/< 현재 등록되어 있는지 확인한다.;

    # CallBack
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnClickExitBtn(self, pComponent) -> "VOID": ...

    def OnSearchWorldSelect(self, nIndex) -> "VOID": ...
    def OnSearchWorldToggled(self, bToggled, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    MAPPortalInfo = dict
    PAIRPortalInfo = std.pair<RwUInt32, SPortalInfo>

    self.m_mapPortalInfo: "MAPPortalInfo" = None  #/< Maps with information on portals

    self.m_nCurrentWorldSearch: "int" = None

    self.m_nCurrIdx: "RwInt32" = None  #/< Index of current portal
    self.m_nSelectIdx: "RwInt32" = None  #/< The index of the portal currently selected (with the cursor at the top).
    self.m_hNPCSerialID: "RwUInt32" = None  #/< NPC handle
    self.m_bTeleportSuccess: "RwBool" = None  #/< Successful Teleport

    self.m_hNPCPortalAddSerialID: "RwUInt32" = None

    self.m_aSurIcon = [None] * MAX_ICON_TYPE_CNT  # was gui.CSurface[MAX_ICON_TYPE_CNT]  #/<Surfaces to be used for icons

    # Control
    self.m_pBtnExit: "gui.CButton" = None


    self.m_srfPortalMap = [None] * E_PORTAL_SEARCH_COUNT  # was gui.CSurface[E_PORTAL_SEARCH_COUNT]


    # Icon Legend Text
    self.m_pSttStartPoint: "gui.CStaticBox" = None
    self.m_ppnlStartPoint: "gui.CPanel" = None

    self.m_ppnlTownPoint: "gui.CPanel" = None
    self.m_ppnlCampPoint: "gui.CPanel" = None

    self.m_pSttEnablePoint: "gui.CStaticBox" = None

    self.m_pcbbSearchWorld: "gui.CComboBox" = None

    # slot
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotBtnExit: "gui.CSlot" = None

    self.m_slotSearchWorldSelect: "gui.CSlot" = None
    self.m_slotSearchWorldToggled: "gui.CSlot" = None

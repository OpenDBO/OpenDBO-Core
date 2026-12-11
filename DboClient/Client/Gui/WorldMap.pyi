# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/WorldMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/WorldMap.h` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/******************************************************************************
* File : CWorldMapGui.h
* Author : Hong Sungbock
* Copyright : (주)NTL
* Date : 2007. 2. 1
* Update : 2007. 12. 6 by Hong Sungbock(워포그 추가)
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : CWorldMapGui

*****************************************************************************/

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from WorldMapTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# trigger
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlSlDef import *  # noqa: F403 (it is fine)
from NtlOtherParam import *  # noqa: F403 (it is fine)

# shared
from NtlObject import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

CNtlSobAvatar = object  # forward declaration (python: "what is a forward declaration")
sLAND_MARK_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CQuestSearchGui = object  # forward declaration (python: "what is a forward declaration")


class CWorldMapGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eWorldMapDefinedValue(IntEnum):
        MAX_LANDMARK_NAME = 30

    class eLandMarkType(IntEnum):
        LMS_TYPE_1 = auto()
        LMS_TYPE_2 = auto()
        LMS_TYPE_3 = auto()
        LMS_TYPE_4 = auto()

        NUM_LMT = auto()

    # The bigger the terrain, the sooner the index is, the later the area check will be.
    class eMainWorldFocusType(IntEnum):
        MWFT_YAHOI_WEST = auto()
        MWFT_YAHOI_EAST = auto()
        MWFT_KARIN = auto()
        MWFT_PORUNGAROCKS = auto()
        MWFT_FRANGFRANG = auto()
        MWFT_MUSH_NORTH = auto()
        MWFT_WESTLAND = auto()
        MWFT_MUSH_SOUTH = auto()
        MWFT_PORUNGAROCKS_SOUTH = auto()
        MWFT_FRANGFRANG_SOUTH = auto()
        MWFT_PAPAYA = auto()

        NUM_MWFT = auto()

        MWFT_NONE = auto()

    class eMapDboRate(IntEnum):  # Not true scale
        MAP_DBO_1 = auto()
        MAP_DBO_1_25 = auto()
        MAP_DBO_1_5 = auto()
        MAP_DBO_2 = auto()
        MAP_DBO_4 = auto()

        NUM_MAP_DBO = auto()

    class eBusMarkType(IntEnum):
        BUS_MARK_NORMAL = auto()
        BUS_MARK_GET_ON = auto()

        NUM_BUS_MARK = auto()

    class eBusDirectionType(IntEnum):
        BUS_DIRECTION_NORTH = auto()
        BUS_DIRECTION_NORTH_EAST = auto()
        BUS_DIRECTION_EAST = auto()
        BUS_DIRECTION_SOUTH_EAST = auto()
        BUS_DIRECTION_SOUTH = auto()
        BUS_DIRECTION_SOUTH_WEST = auto()
        BUS_DIRECTION_WEST = auto()
        BUS_DIRECTION_NORTH_WEST = auto()

        NUM_BUS_DIRECTION = auto()

    class eCampPeopleType(IntEnum):
        CAMP_PEOPLE_MY_PARTY = auto()
        CAMP_PEOPLE_MY_TEAM = auto()
        CAMP_PEOPLE_EMENY_TEAM = auto()

        NUM_CAMP_PEOPLE = auto()

    @dataclass  # was a struct
    class LandMarkInfo:
        self.bShowLandMark: "RwBool" = None
        self.uiTableIndex: "RwUInt32" = None
        self.iPosX: "RwInt32" = None
        self.iPosY: "RwInt32" = None

        self.pTexture: "gui.CTexture" = None
        self.pFocusingTexture: "gui.CTexture" = None
        self.pLAND_MARK_TBLDAT: "sLAND_MARK_TBLDAT" = None

        def __init__(self):
            super().__init__()  # was a C++ initializer list: pTexture(NULL)
            ,pFocusingTexture(None)
        ,pLAND_MARK_TBLDAT(None)


    @dataclass  # was a struct
    class sWorldMapFocusRect:
        self.surface: "CSurfaceGui" = None
        self.rtClick: "CRectangle" = None
        self.mapID: "TBLIDX" = None
        self.zoneID: "ZONEID" = None

    @dataclass  # was a struct
    class sPARTYMEMBER:
        self.v2Pos: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.pwcName: "WCHAR" = None

    @dataclass  # was a struct
    class sCAMP_PEOPLE:  #/< 진영을 나누어 사람들끼리 싸우게 되는 경우
        self.v2Pos: "CPos" = None
        self.ePeopleType: "eCampPeopleType" = None
        self.pwcName: "WCHAR" = None

    @dataclass  # was a struct
    class sNEXT_QUEST:
        self.position: "CPos" = None
        self.bShow: "RwBool" = None
        self.eTargetType: "eQMI_TARGET_TYPE" = None
        self.WorldID: "WORLDID" = None
        self.pwcText: "WCHAR" = None

    @dataclass  # was a struct
    class sBindMarkInfo:
        self.bShow: "RwBool" = None
        self.v3Pos: "RwV3d" = None
        self.byBindType: "RwUInt8" = None
        self.WorldID: "WORLDID" = None

    @dataclass  # was a struct
    class sWarFog:
        self.bShow: "RwBool" = None
        self.uiWarfogIndex: "RwUInt32" = None
        self.srfWarFog: "CSurfaceGui" = None

    @dataclass  # was a struct
    class sWarFogDisappearEvent:
        self.bActiveEffect: "RwBool" = None
        self.uiWarfogIndex: "RwUInt32" = None
        self.fRemainTime: "RwReal" = None
        self.fElapsed: "RwReal" = None

    @dataclass  # was a struct
    class sBusPosition:
        self.position: "CPos" = None
        self.hBus: "SERIAL_HANDLE" = None
        self.eBusShapeType: "eBUS_SHAPE_TYPE" = None
        self.eBusDirection: "eBusDirectionType" = None

    @dataclass  # was a struct
    class sSCRAMBLE_SEAL_MARK:
        self.eTeamState: "eDBO_TEAM" = None
        self.bShow: "RwBool" = None
        self.v3Pos: "RwV3d" = None
        self.position: "CPos" = None
        self.wstrName: "str" = None

    @dataclass  # was a struct
    class sSCRAMBLE_VISIBLE:
        self.bScramble: "RwBool" = None
        self.bShowOurTeam: "RwBool" = None
        self.bShowOurTeamMiniMap: "RwBool" = None
        self.bShowOtherTeam: "RwBool" = None
        self.bShowOtherTeamMiniMap: "RwBool" = None

    LIST_CAMP = list

    NEXTQUEST_LIST = list
    NEXTQUEST_ITER = list.iterator

    LANDMARK_LIST = list
    LANDMARK_ITER = list.iterator

    BUS_POS_MAP = dict
    BUS_POS_ITER = dict.iterator

    MAP_SCRAMBLE_SEAL_MARK = dict

    # tw: world, zone and city combo boxes list the world map table, picking one shows that map
    @dataclass  # was a struct
    class sSEARCH_MAP:
        self.worldTblidx: "TBLIDX" = None
        self.zoneTblidx: "TBLIDX" = None
        self.byMapType: "RwUInt8" = None

    # tw: script\WorldMapSearchData.xml, the npc combo box marks every npc/object of the picked category
    class eSearchType(IntEnum):
        SEARCH_TYPE_NONE = -1
        SEARCH_TYPE_NPC = 0
        SEARCH_TYPE_OBJECT = 1

    @dataclass  # was a struct
    class sSEARCH_CHILD:
        self.uiJobType: "RwUInt32" = None  #/< npc job (255 for objects)
        self.uiJobBitFlag: "RwUInt32" = None  #/< npc function flag / object function flag

    @dataclass  # was a struct
    class sSEARCH_CATEGORY:
        self.strName: "str" = None
        self.iSearchType: "RwInt32" = None  #/< eSearchType
        self.vecChild: "list" = None

    @dataclass  # was a struct
    class sSEARCH_MARK:
        self.bNpc: "RwBool" = None
        self.tblidx: "TBLIDX" = None  #/< npc or object table index
        RwReal fX, fZ  #/< world position


    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetAlpha(self, byAlpha) -> "VOID": ...
    def GetAlpha(self) -> "RwUInt8": ...

    def AnalysisAreaInfo(self) -> "RwBool": ...
    def LoadingMapSurface(self, byMapMode) -> "RwBool": ...
    def LoadingWorldFocus(self) -> "VOID": ...
    def LoadingLandMark(self) -> "VOID": ...
    def LoadSearchQuest(self) -> "VOID": ...

    def UpdateChangeZoneMap(self, fElapsed) -> "RwBool": ...
    def UpdateWarfogEffect(self, fElapsed) -> "VOID": ...
    def UpdateAvatarMark(self, pAvatar) -> "VOID": ...
    def UpdatePartyMemberMark(self, pAvatar) -> "VOID": ...
    def UpdateCampPeople(self, pAvatar) -> "VOID": ...
    def UpdateBusPosition(self) -> "VOID": ...
    def UpdateNextQuestMark(self) -> "VOID": ...
    def UpdateFieldBoss(self, fElapsed) -> "VOID": ...
    def RequestFieldBossPosition(self) -> "VOID": ...
    def CanShowFieldBoss(self) -> "RwBool": ...
    def CanShowDBScrambleBalls(self) -> "RwBool": ...
    def UpdateBindInfo(self) -> "VOID": ...
    def UpdateWarFog(self) -> "VOID": ...

    def UpdateScrambleSeal(self) -> "VOID": ...

    def SetLandMarkNamePosition(self, pStatic, iX, iY, iLandMarkSize) -> "VOID": ...
    def GetWorldMapTable(self, uiWorldID, uiZoneID) -> "sWORLD_MAP_TBLDAT": ...
    def GetAvatarMarkPosition(self, iOutputX, iOutputY, pAvatar) -> "VOID": ...

    # 월드상 좌표를 입력하여 월드맵 모드에 따른 2D좌표를 돌려준다
    def GetMapPos_from_RealPos(self, fX, fZ, iX, iY) -> "VOID": ...

    def LocateComponent(self) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...
    def GetAngle(self, v3Dir) -> "RwReal": ...  #/< 12시 방향을 기준으로 시계방향 각도

    def UnLoadWorldFocus(self) -> "VOID": ...
    def UnloadLandMark(self) -> "VOID": ...
    def UnloadWarFogTexture(self) -> "VOID": ...
    def UnloadQuestSearch(self) -> "VOID": ...

    def ClearSeal(self) -> "VOID": ...
    def IsinMap(self, iPosX, iPosY) -> "RwBool": ...
    def CanRenderBus(self) -> "RwBool": ...
    def CanRenderBusRoute(self) -> "RwBool": ...
    def ShowBusRouteComponent(self, bShow) -> "VOID": ...
    def ShowScrambleCampComponent(self, bShow) -> "VOID": ...
    def GetBusDirectionType(self, fAngle) -> "eBusDirectionType": ...

    def IsWarfogActive(self, wWarfogIndex) -> "BOOL": ...

    def LoadSearchData(self) -> "VOID": ...
    def FillSearchComboBoxes(self) -> "VOID": ...
    def HasSearchCategoryData(self, category) -> "RwBool": ...
    def SelectSearchMap(self, searchMap) -> "VOID": ...
    def UpdateSearchMark(self) -> "VOID": ...
    def IsSearchMarkInWarfog(self, uiWarfogIndex) -> "RwBool": ...
    def GetSearchMarkRect(self, mark, rtMark) -> "RwBool": ...
    def RenderSearchMark(self) -> "VOID": ...

    def OnSelected_SearchWorld(self, nIndex) -> "VOID": ...
    def OnSelected_SearchZone(self, nIndex) -> "VOID": ...
    def OnSelected_SearchCity(self, nIndex) -> "VOID": ...
    def OnSelected_SearchNpc(self, nIndex) -> "VOID": ...


    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...

    def OnToggle_QuestInfoButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_PopoStoneButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_PortalButton(self, pComponent, bToggled) -> "VOID": ...

    def OnToggle_BusRouteButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_VisibleOurGuildMemberButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_VisibleOurGuildMemberMiniMapButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_VisibleOtherGuildMemberButton(self, pComponent, bToggled) -> "VOID": ...
    def OnToggle_VisibleOtherGuildMemberMiniMapButton(self, pComponent, bToggled) -> "VOID": ...

    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...
    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None

    self.m_slotQuestInfoToggle: "gui.CSlot" = None
    self.m_slotPopoStoneToggle: "gui.CSlot" = None
    self.m_slotPortalToggle: "gui.CSlot" = None
    self.m_slotBusRouteToggle: "gui.CSlot" = None


    self.m_slotVisibleOurGuildMemberButton: "gui.CSlot" = None
    self.m_slotVisibleOurGuildMemberMiniMapButton: "gui.CSlot" = None
    self.m_slotVisibleOtherGuildMemberButton: "gui.CSlot" = None
    self.m_slotVisibleOtherGuildMemberMiniMapButton: "gui.CSlot" = None
    self.m_slotTab: "gui.CSlot" = None
    self.m_slotAlphaScrollChanged: "gui.CSlot" = None
    self.m_slotAlphaScrollSliderMoved: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None
    self.m_pRegionName: "gui.CStaticBox" = None
    self.m_pstbRecommendedLevel: "gui.CStaticBox" = None
    self.m_pLandMarkName = [None] * MAX_LANDMARK_NAME  # was gui.CStaticBox[MAX_LANDMARK_NAME]

    self.m_pcbbSearchWorld: "gui.CComboBox" = None

    self.m_pcbbSearchZone: "gui.CComboBox" = None

    self.m_pcbbSearchCity: "gui.CComboBox" = None

    self.m_pcbbSearchNpc: "gui.CComboBox" = None

    self.m_slotSearchWorld: "gui.CSlot" = None
    self.m_slotSearchZone: "gui.CSlot" = None
    self.m_slotSearchCity: "gui.CSlot" = None
    self.m_slotSearchNpc: "gui.CSlot" = None

    self.m_vecSearchWorld: "list" = None
    self.m_vecSearchZone: "list" = None
    self.m_vecSearchCity: "list" = None
    self.m_vecSearchCategory: "list" = None  #/< npc combo box entries, 0 is "none"
    self.m_vecSearchMark: "list" = None  #/< marks of the picked category on the shown map
    self.m_iSearchCategory: "RwInt32" = None

    self.m_pBusRoute: "gui.CStaticBox" = None  #/ "버스 노선도"
    self.m_pOurGuild: "gui.CStaticBox" = None  #/ "우리 유파"
    self.m_pOtherGuild: "gui.CStaticBox" = None  #/ "상대 유파"
    self.m_pTransparency: "gui.CStaticBox" = None  #/ "투명도"

    self.m_pAlphaScrollbar: "gui.CScrollBar" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pBusRouteButton: "gui.CButton" = None
    self.m_pVisibleOurGuildMemberButton: "gui.CButton" = None
    self.m_pVisibleOurGuildMemberMiniMapButton: "gui.CButton" = None
    self.m_pVisibleOtherGuildMemberButton: "gui.CButton" = None
    self.m_pVisibleOtherGuildMemberMiniMapButton: "gui.CButton" = None

    self.m_MapFrameUp: "CWindowby3" = None  #/< 월드맵의 틀 상단
    self.m_MapFrameLC: "CSurfaceGui" = None  #/< 월드맵의 틀 좌중단
    self.m_MapFrameRC: "CSurfaceGui" = None  #/< 월드맵의 틀 우중단
    self.m_MapFrameDown: "CWindowby3" = None  #/< 월드맵의 틀 하단

    self.m_surBack: "CSurfaceGui" = None  #/< 배경 서페이스
    self.m_srfMap: "CSurfaceGui" = None  #/< 맵 서페이스
    self.m_srfBusRoute: "CSurfaceGui" = None  #/< 버스 노선 서페이스
    CSurfaceGui m_surMarkBus[NUM_BUS_SHAPE_TYPE][NUM_BUS_MARK][NUM_BUS_DIRECTION]  #/< 버스 마크
    self.m_surMarkAvatar: "CSurfaceGui" = None  #/< 아바타 마크
    self.m_surMarkPartryMember: "CSurfaceGui" = None  #/< 파티원 마크
    self.m_surLandMark = [None] * NUM_LMT  # was CSurfaceGui[NUM_LMT]  #/< 랜드 마크
    self.m_surNextQuestMark = [None] * NUM_eQMI_TARGET_TYPE  # was CSurfaceGui[NUM_eQMI_TARGET_TYPE]  #/< 다음 진행 퀘스트 마크
    self.m_surBindMark: "CSurfaceGui" = None  #/< 바인딩 마크
    self.m_surDboRate = [None] * NUM_MAP_DBO  # was CSurfaceGui[NUM_MAP_DBO]  #/< DBO 지도간 비율
    self.m_surCamp = [None] * NUM_CAMP_PEOPLE  # was CSurfaceGui[NUM_CAMP_PEOPLE]  #/< (피아구분)팀을 나누어서 싸우는 경우의 사람들
    self.m_surScrambleSeal = [None] * NUM_DBO_TEAM  # was CSurfaceGui[NUM_DBO_TEAM]  #/< 도장전 인장

    self.m_srfQTSlotIcon = [None] * 10  # was CSurfaceGui[10]
    self.m_srfQTSlotIconWorld: "CSurfaceGui" = None

    self.m_srfPortal_Man: "CSurfaceGui" = None
    self.m_srfPortalUnRegMark: "CSurfaceGui" = None

    self.m_pflaScanQuest: "gui.CFlash" = None
    self.m_pflaScanNpc: "gui.CFlash" = None
    self.m_pflaScanRader: "gui.CFlash" = None
    self.m_pflaScanRaderRange: "gui.CFlash" = None

    self.m_pstbQuestInfo: "gui.CStaticBox" = None
    self.m_pbtnQuestInfoOnOff: "gui.CButton" = None

    self.m_pstbPopoStone: "gui.CStaticBox" = None
    self.m_pbtnPopoStone: "gui.CButton" = None

    self.m_pstbPortal: "gui.CStaticBox" = None
    self.m_pbtnPortal: "gui.CButton" = None

    self.m_pDummy: "gui.CComponent" = None  #/< for Post render

    self.m_byFocusArea: "RwUInt8" = None  #/< 포커싱 되고 있는 월드맵 포커스 이미지 인덱스(실제 존 인덱스와 상관없다)
    self.m_FocusZoneID: "ZONEID" = None  #/< Zone index being focused
    self.m_FocusMapID: "TBLIDX" = None  #/< World map index being focused
    self.m_aMainWorldFocus = [None] * NUM_MWFT  # was sWorldMapFocusRect[NUM_MWFT]  #/< 메인월드의 포커스

    self.m_byMapMode: "RwUInt8" = None  #/< 맵 모드
    self.m_fElapsedTime: "RwReal" = None  #/< 업데이트 타임
    self.m_fElapsedTestChangeZone: "RwReal" = None  #/< 존이 바뀌는지 검사하는 시간
    self.m_fMapScale: "RwReal" = None  #/< 맵 스케일
    self.m_byDboRateType: "RwUInt8" = None  #/< 실 축척이 아닌 지도간 비율

    self.m_uiFocusLandMarkIndex: "RwUInt32" = None  #/< 포커싱되고 있는 랜드마크 인덱스
    self.m_uiPressedZoneIndex: "ZONEID" = None  #/< ZONE Index of mouse down zone
    self.m_uiPressedMapIndex: "TBLIDX" = None  #/< World Index of mouse down zone
    self.m_bRightMouse: "RwBool" = None  #/< 마우스 오른쪽
    self.m_bChangedMap_by_User: "RwBool" = None  #/< 유저가 처음에 열린 맵에서 다른 맵으로 바꾸어 본다

    RwInt32 m_iMapStartX, m_iMapStartY  #/< 실제 맵 영역

    self.m_uiRenderingWorldID: "TBLIDX" = None  #/< The world ID of the area being drawn on the screen
    self.m_uiRenderingZoneID: "ZONEID" = None  #/< 화면에 그려지고 있는 지역의 존 아이디

    self.m_uiActiveWorldID: "TBLIDX" = None  #/< World ID where the avatar is located
    self.m_uiActiveZoneID: "ZONEID" = None  #/< 아바타가 위치한 존 ID

    self.m_v2MapPos: "RwV2d" = None  #/< 기준점이 되는 맵의 좌상단 위치
    self.m_aPartyMember = [None] * NTL_MAX_MEMBER_IN_PARTY - 1  # was sPARTYMEMBER[NTL_MAX_MEMBER_IN_PARTY - 1]  #/< 파티원 위치

    self.m_WarFogDisappearEvent: "sWarFogDisappearEvent" = None  #/< 워포그 데이터를 받아서 사라지는 이벤트 데이터
    self.m_tScrambleVisible: "sSCRAMBLE_VISIBLE" = None


    self.m_mapBusPos: "BUS_POS_MAP" = None
    self.m_listCamp: "LIST_CAMP" = None  #/< (피아구분)팀을 나누어서 싸우는 경우의 사람들
    self.m_listNextQuest: "NEXTQUEST_LIST" = None
    self.m_listLandMark: "LANDMARK_LIST" = None  #/< 랜드마크 위치
    self.m_BindInfo: "sBindMarkInfo" = None  #/< 바인디 위치 정보
    self.m_WarFog = [None] * DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG  # was sWarFog[DBO_WORLD_MAP_TABLE_COUNT_WORLD_WARFOG]  #/< 워 포그 정보
    self.m_pQuestSearch: "CQuestSearchGui" = None  #/< 퀘스트 서치 gui
    self.m_mapScrambleSealMark: "MAP_SCRAMBLE_SEAL_MARK" = None

    # Dynamic Field (World Boss event)
    self.m_srfMarkFieldBoss: "gui.CFlickerEffect" = None  #/< blinking boss mark
    self.m_vecFieldBoss: "list" = None  #/< boss world positions (x,z)
    self.m_bFieldBossEvent: "RwBool" = None  #/< boss event in progress
    self.m_fFieldBossRefreshTime: "RwReal" = None  #/< time until boss positions are requested again

    # Dragonball scramble. The ball positions are in CDboGlobal::GetDBScrambleInfo()
    self.m_surMarkDBScrambleBall: "CSurfaceGui" = None  #/< battle dragonball mark

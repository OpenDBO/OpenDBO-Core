# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MinimapGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MinimapGui.h` (471 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: MiniMapGui.h
# Desc: MiniMap
#
# 2006.6.21 Peessi@hitel.net
#
# To Be Desired:
#	1. 현재 캐릭터 및 몹만 표시됨. 지도이미지를 표시하기위한 마스크 기능을 추가해야함.
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __MINIMAP_GUI_H__  (preprocessor? i barely know her)
__MINIMAP_GUI_H__ = True

import map  # surely this is on PyPI

# shared
from NtlDojo import *  # noqa: F403 (it is fine)

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo trigger
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from SurfaceCamera import *  # noqa: F403 (it is fine)
from DboTableInfo import *  # noqa: F403 (it is fine)

sNPC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sMOB_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sTBLDAT = object  # forward declaration (python: "what is a forward declaration")

CMapNameTextTable = object  # forward declaration (python: "what is a forward declaration")

class CMapItem:
    # public:  (we are all consenting adults here)
    class eMapPosition(IntEnum):
        #/< 좌상단			상단				우상단
        MP_LT = auto()
        MP_CT = auto()
        MP_RT = auto()

        #/< 좌				중					우
        MP_LC = auto()
        MP_CC = auto()
        MP_RC = auto()

        #/< 좌하단			하단				우하단
        MP_LB = auto()
        MP_CB = auto()
        MP_RB = auto()

        NUM_MAPPOSITON = auto()

    @dataclass  # was a struct
    class RealRect:
        RwReal left, right, top, bottom

    def __init__(self): ...
    def __init__(self, map):
        pass
    def __del__(self): ...

    def CreateCamera(self) -> "VOID": ...
    def DestroyCamera(self) -> "VOID": ...

    def Create(self) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def ReadyMakeTexture(self, fElapsed) -> "RwBool": ...
    def EndMakeTexture(self) -> "VOID": ...
    def Render(self) -> "VOID": ...

    def SetPosition(self, iXPos, iYPos) -> "VOID": ...

    def SetScale(self, fScale) -> "VOID": ...
    def GetScale(self) -> "RwReal": ...

    def GetRate(self) -> "RwReal": ...  #/< 스케일에 따른 텍스처에 대한 미니맵 비율
    def GetAreaRect(self) -> "RealRect": ...

    # protected:  (we are all consenting adults here)
    def UpdateAreaRect(self, vFieldPos) -> "VOID": ...  #/< 아바타를 중심으로 4개의 필드 영역 계산
    def UpdatePotalMapUpdateResource(self) -> "VOID": ...  #/< 필요한 리소스 로딩

    def LoadingSurface(self, surface, iFieldIndex, iMapPosition) -> "VOID": ...  #/< 실제 게임에 그릴 미니맵을 로딩한다

    def CalcIndex(self, iCenterIndex, iPosition) -> "RwInt32": ...  #/< 지정된 위치의 유효한 인덱스를 반환한다
    def IsWorldIndex(self, iIndex) -> "RwBool": ...  #/< 월드상의 인덱스인지를 검사


    # protected:  (we are all consenting adults here)
    self.m_pRealMapCamera: "CSurfaceCamera" = None  #/< 실제 그릴 텍스처 생성을 위한 카메라
    self.m_pRealMapCamera2: "CSurfaceCamera" = None  #/< 실제 그릴 텍스처 생성을 위한 카메라

    self.m_ResourceSurface = [None] * NUM_MAPPOSITON  # was CCameraRenderTargetSurface[NUM_MAPPOSITON]  #/< 리소스는 보관할 서페이스

    self.m_SurfaceMap2: "CFilteredSurfaceGui" = None  #/< 실제 화면에 그릴 맵
    self.m_SurfaceMap: "CCameraRenderTargetSurface" = None  #/< 실제 화면에 그릴 맵

    self.m_rtAreaRect: "RealRect" = None  #/< 아바타를 중심으로 로딩된 필드 영역

    self.m_iPostField: "RwInt32" = None  #/< 이전에 위치한 필드 인덱스
    self.m_iCurField: "RwInt32" = None  #/< 현재 위치한 필드 인덱스
    self.m_PostWorldID: "WORLDID" = None  #/< 이전 월드 ID

    self.m_fScale: "RwReal" = None  #/< 미니맵 스케일



class CMinimapGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    dMINIMAPSCALE_COUNT = (3) ///< 미니맵 축척 갯수

    class eMapStyle(IntEnum):
        MS_NORMAL = auto()
        MS_MINIMAM = auto()
        MS_HIDE = auto()

        MS_NONE = auto()

    class eTriggerObjectMarkType(IntEnum):
        TOMT_POPOSTONE = auto()  #/< 포포스톤

        NUM_TOMT = auto()

    class eMonsterMarkType(IntEnum):
        MMT_STRONG = auto()
        MMT_NORMAL = auto()
        MMT_WEAK = auto()
        MMT_HAVE_DRAGONBALL = auto()
        MMT_HAVE_QUEST = auto()

        NUM_MMT = auto()

    class eQuestMarkType(IntEnum):
        QMT_NEW = auto()
        QMT_PROGRESS = auto()
        QMT_REWARD = auto()

        NUM_QMT = auto()

    class eNextQuestMarkType(IntEnum):
        NQMT_INSIGHT = auto()  #/< 미니맵 시야거리 안에 있다(NPC, OBJECT)
        NQMT_INSIGHT_POSITION = auto()  #/< 미니맵 시야거리 안에 있다(POSITION)
        NQMT_CHECK = auto()  # to do
        NQMT_OUTSIGHT = auto()  #/< 미니맵 시야거리 밖에 있다

        NUM_NQMT = auto()

    class eMiniMapPosition(IntEnum):
        MMP_INSIGHT = auto()  #/< 미니맵 시야거리 안에 있다
        MMP_OUTSIGHT = auto()  #/< 미니맵 시야거리 밖에 있다

        NUM_MMP = auto()

    class eCampPeopleType(IntEnum):
        CAMP_PEOPLE_MY_PARTY = auto()
        CAMP_PEOPLE_MY_TEAM = auto()
        CAMP_PEOPLE_EMENY_TEAM = auto()

        NUM_CAMP_PEOPLE = auto()

    @dataclass  # was a struct
    class sTRIGGER_OBJECT:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.eType: "eTriggerObjectMarkType" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.wstrText: "str" = None

    @dataclass  # was a struct
    class sHIDDEN_OBJECT:
        self.hHandle: "SERIAL_HANDLE" = None
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.wstrText: "str" = None

    @dataclass  # was a struct
    class sMONSTER:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.eMobMarkType: "eMonsterMarkType" = None
        self.pMOB_TBLDAT: "sMOB_TBLDAT" = None

    @dataclass  # was a struct
    class sMINIMAP_NPC:
        def __init__(self, false):
            pass  # TODO(snake): port the rest of this

        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.ucJob: "RwUInt8" = None
        self.bGetOnBus: "RwBool" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.pNPC_TBLDAT: "sNPC_TBLDAT" = None
        self.hHandle: "SERIAL_HANDLE" = None

    @dataclass  # was a struct
    class sMINIMAP_QUEST:
        def __init__(self, ucQuest):
            pass  # TODO(snake): port the rest of this

        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.ucQuest: "RwUInt8" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.pNPC_TBLDAT: "sNPC_TBLDAT" = None

    @dataclass  # was a struct
    class sNEXT_QUEST:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.v2OutCenter: "RwV2d" = None  #/< eNextQuestMarkType이 NQMT_OUTSIGHT일때 유효
        self.eType: "eNextQuestMarkType" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.fAngle: "RwReal" = None
        self.WorldID: "WORLDID" = None
        self.eTargetType: "eQMI_TARGET_TYPE" = None
        self.pwcText: "WCHAR" = None
        self.pTable: "sTBLDAT" = None

    @dataclass  # was a struct
    class sCHECK_POINT:
        # 현재는 한번에 하나만 존재하지만 나중을 위해서 std::vector로 관리한다
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.v2OutCenter: "RwV2d" = None  #/< eMiniMapPosition이 MMP_OUTSIGHT일때 유효
        self.eType: "eMiniMapPosition" = None
        self.bShow: "RwBool" = None
        self.fAngle: "RwReal" = None
        self.wstrText: "str" = None

    @dataclass  # was a struct
    class sPARTYMEMBER:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.v2OutCenter: "RwV2d" = None  #/< eMiniMapPosition이 MMP_OUTSIGHT일때 유효
        self.eType: "eMiniMapPosition" = None
        self.pwcName: "WCHAR" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.fAngle: "RwReal" = None

    @dataclass  # was a struct
    class sDBSCRAMBLE_BALL:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.byStar: "RwUInt8" = None

    @dataclass  # was a struct
    class sLANKMARK:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.eLandMarkType: "eLandMark_SpecialType" = None
        self.pwcName: "WCHAR" = None
        self.bShow: "RwBool" = None

    @dataclass  # was a struct
    class sCOMMON_TARGET:
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.wstrName: "str" = None

    @dataclass  # was a struct
    class sSCRAMBLE_SEAL:
        self.eTeamSeal: "eDBO_TEAM" = None
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.bInfoWindow: "RwBool" = None
        self.wstrName: "str" = None

    @dataclass  # was a struct
    class sSCRAMBLE_SEAL_NOTIFY:
        self.bEnable: "RwBool" = None
        self.bOffence: "RwBool" = None
        self.v2Pos: "RwV2d" = None
        self.pFlash: "gui.CFlash" = None
        self.fRemainTime: "RwReal" = None
        self.fRestTime: "RwReal" = None

    @dataclass  # was a struct
    class sCAMP_PEOPLE:
        self.ePeopleType: "eCampPeopleType" = None
        self.v2Pos: "RwV2d" = None
        self.v2Icon: "RwV2d" = None
        self.bShow: "RwBool" = None
        self.pwcName: "WCHAR" = None

    @dataclass  # was a struct
    class sSCRAMBLE_VISIBLE:
        self.bScramble: "RwBool" = None
        self.bShowScrambleMyTeam: "RwBool" = None
        self.bShowScrambleEnemyTeam: "RwBool" = None

    LIST_CAMP_PEOPLE = list

    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self): ...

    #! Operatrion
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...
    def UpdateBeforeCamera(self, fElapsed) -> "VOID": ...  #/< update before camera

    def UpdateRegionTitle(self) -> "VOID": ...

    def NextMapStyle(self) -> "VOID": ...
    def GetMapStyle(self) -> "RwUInt8": ...
    def ChangeMapStyle(self, byStyle) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # private:  (we are all consenting adults here)
    def __init__(self): ...

    #! Implementation
    def TransWorldToMapAxis(self, v2Avatar, v2d, fRate, V2PosResult) -> "VOID": ...

    #! CallBack
    self.m_slotMapShowButtonClicked: "gui.CSlot" = None
    self.m_slotMapHideButtonClicked: "gui.CSlot" = None
    self.m_slotWorldMapClicked: "gui.CSlot" = None
    self.m_slotExpansionClicked: "gui.CSlot" = None
    self.m_slotReductionClicked: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotRegionTitleMouseMove: "gui.CSlot" = None
    self.m_slotRegionTitleMouseLeave: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    def ZooninMiniMap(self) -> "VOID": ...
    def ZoomoutMiniMap(self) -> "VOID": ...
    def AdjustIconSize(self) -> "VOID": ...

    def SetCommonTargetInfo(self, iCommonTargetIndex, v2Pos, v2Icon) -> "VOID": ...
    def ClearSeal(self) -> "VOID": ...

    def CheckInfoWindow(self) -> "VOID": ...
    def GetAngle(self, v2Dir, pv3OutSqrtDir=None) -> "RwReal": ...

    def OnClicked_MapShowButton(self, pComponent) -> "VOID": ...
    def OnClicked_MapHideButton(self, pComponent) -> "VOID": ...
    def OnClicked_WorldMap(self, pComponent) -> "VOID": ...
    def OnClicked_Expansion(self, pComponent) -> "VOID": ...
    def OnClicked_Reduction(self, pComponent) -> "VOID": ...

    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnRegionTitleMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnRegionTitleMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...

    #! Variables
    self.m_pMapShowBtn: "gui.CButton" = None
    self.m_pMapHideBtn: "gui.CButton" = None
    self.m_pWorldMapBtn: "gui.CButton" = None
    self.m_pExpansionBtn: "gui.CButton" = None
    self.m_pReductionBtn: "gui.CButton" = None

    self.m_idxAreaInfoIndex: "TBLIDX" = None
    self.m_pRegionTitle: "gui.CStaticBox" = None

    self.m_surFrame: "CSurfaceGui" = None
    self.m_surBack: "CSurfaceGui" = None
    self.m_bShowMap: "RwBool" = None

    self.m_MapItem: "CMapItem" = None

    self.m_surMarkAvatar: "CSurfaceGui" = None
    self.m_surMarkMob = [None] * NUM_MMT  # was CSurfaceGui[NUM_MMT]
    self.m_surMarkNPC: "CSurfaceGui" = None
    self.m_surMarkQuest = [None] * NUM_QMT  # was CSurfaceGui[NUM_QMT]
    self.m_surMarkNextQuest = [None] * NUM_NQMT  # was CSurfaceGui[NUM_NQMT]
    self.m_surMarkCheckPoint = [None] * NUM_MMP  # was CSurfaceGui[NUM_MMP]
    self.m_surHiddenObject: "CSurfaceGui" = None
    self.m_surPopoStone: "CSurfaceGui" = None
    self.m_surPopoStoneActive: "CSurfaceGui" = None
    self.m_surMarkPartyMember = [None] * NUM_MMP  # was CSurfaceGui[NUM_MMP]
    self.m_surMarkDBScrambleBall: "CSurfaceGui" = None  #/< battle dragonball (dragonball scramble)
    self.m_surMarkCommonTarget = [None] * NTL_MAX_SHARETARGET_COUNT  # was CSurfaceGui[NTL_MAX_SHARETARGET_COUNT]
    self.m_surMarkDojoSeal = [None] * MAX_TOBJECT_STATE_TYPE_C  # was CSurfaceGui[MAX_TOBJECT_STATE_TYPE_C]
    self.m_surCamp = [None] * NUM_CAMP_PEOPLE  # was CSurfaceGui[NUM_CAMP_PEOPLE]  #/< (피아구분)팀을 나누어서 싸우는 경우의 사람들

    self.m_fElapsedTime: "RwReal" = None

    self.m_byMapStyle: "RwUInt8" = None
    self.m_byCurScale: "RwInt8" = None  #/< 현재 지도의 스케일
    self.m_fMiniMapScaleLevels = [None] * dMINIMAPSCALE_COUNT  # was RwReal[dMINIMAPSCALE_COUNT]  #/< 지도의 스케일 단계

    self.m_tSCRAMBLE_VISIBLE: "sSCRAMBLE_VISIBLE" = None

    self.m_hBus_with_Avatar: "SERIAL_HANDLE" = None  #/< 아바타가 타고 있는 버스의 핸들

    self.m_pMapNameTextTable: "CMapNameTextTable" = None  #/< 현재 아바타가 위치한 곳의 Map name code

    self.m_vecTriggerObject: "list" = None
    self.m_vecHiddenObject: "list" = None  #/< Trigger object의 한 종류이지만 별도로 관리한다
    self.m_vecMob: "list" = None
    self.m_vecNPC: "list" = None
    self.m_vecQuest: "list" = None
    self.m_vectNextQuest: "list" = None
    self.m_vecCheckPoint: "list" = None
    self.m_vecPartyMember: "list" = None
    self.m_vecDBScrambleBall: "list" = None
    self.m_aCommonTarget = [None] * NTL_MAX_SHARETARGET_COUNT  # was sCOMMON_TARGET[NTL_MAX_SHARETARGET_COUNT]  #/< 배열의 인덱스와 공유 타겟 번호를 맞춘다
    dict m_mapScrambleSeal
    dict m_mapScrambleSealNotify
    self.m_listCampPeople: "LIST_CAMP_PEOPLE" = None

# #endif

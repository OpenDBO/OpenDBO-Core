# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MinimapGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MinimapGui.cpp` (3151 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MinimapGui import *  # noqa: F403 (it is fine)

import algorithm  # surely this is on PyPI

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# share
from NPCTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NtlTeleport import *  # noqa: F403 (it is fine)
from LandMarkTable import *  # noqa: F403 (it is fine)
from SpawnTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NpcServerTable import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlOtherParam import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from DboTSEntityFastFinder import *  # noqa: F403 (it is fine)
from NtlWorldConceptScramble import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


CSurfaceCamera* CMapItem.m_pRealMapCamera = None
CSurfaceCamera* CMapItem.m_pRealMapCamera2 = None

MINIMAP_BAR_Y = 1

MINIMAP_BAR_HEIGHT = 47
MINIMAP_BACK_HEIGHT = 136

MINIMAP_CENTER_X = 96
MINIMAP_CENTER_Y = 109

MINIMAP_UPDATETIME = 0.1

dMINIMAP_MAINWORLD_TBLIDX = 1 ///< the battle dragonballs are spread over the main world

dLENGTH_VISIBLE_PARTY_ARROW = 100. ///< 일정 거리 이상 떨어진 파티원의 화살표는 보여주지 않는다

dONE_SIZE_RESOURCE_COUNT = 3 ///< 한 축의 리소스 갯수

dFIELD_RESOURCE_SIZE = 128 ///< 필드맵 리소스 한 면의 사이즈
dRENDER_TARGET_MAP_SIZE = 384 ///< 백버퍼에 저장된 전체 지도의 한 면의 사이즈
dRESULT_DEFUALT_SIZE = 256 ///< 최종 텍스처의 기본 사이즈

dSURFACE_SIZE = 150 ///< 미니맵 서페이스 사이즈

# avooo's comment : Adjusting the icons with the actual map ratio is too small or too large. Adjust it arbitrarily.
dICON_RATE_0 = 1.5
dICON_RATE_1 = 1.
dICON_RATE_2 = 0.9

dMAP_SCALE_0 = 2.0
dMAP_SCALE_1 = 1.3
dMAP_SCALE_2 = 1.0

dNEXTQUEST_ICON_DISTANCE_FROM_CENTER = 59.
dNEXTQUEST_ICON_RADIUS = 9.

dSEAL_REMAIN_TIME = (3.) ///< 인장 플래쉬가 보여지는 시간
dSEAL_REST_TIME = (5.) ///< 인장 플래쉬가 보여지고 나서 일정시간은 다시 보여주지 않는다
dSEAL_ENEMY_FLASH_FILE = "Minimap_Signal_Effect_Red.swf"
dSEAL_MY_TEAM_FLASH_FILE = "Minimap_Signal_Effect_Blue.swf"


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_iCurField(INVALID_INDEX)
    ,m_iPostField(INVALID_INDEX)
,m_PostWorldID(INVALID_WORLDID)
,m_fScale(dMAP_SCALE_1)
    m_rtAreaRect.left = 0.0
    m_rtAreaRect.right = 0.0
    m_rtAreaRect.top = 0.0
    m_rtAreaRect.bottom = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> "VOID":
    NTL_FUNCTION("CMapItem::Destroy")

    m_SurfaceMap2.UnsetTexture()
    Logic_DeleteTexture( m_SurfaceMap2.GetFilterTexture() )

    m_SurfaceMap.UnsetTexture()

    for i in range(0, NUM_MAPPOSITON):
        Logic_DeleteTexture(m_ResourceSurface[i].GetTexture())
        m_ResourceSurface[i].UnsetTexture()

    NTL_RETURNVOID()

def CreateCamera(self) -> "VOID":
    NTL_FUNCTION("CMapItem::CreateCamera")

    m_pRealMapCamera = NTL_NEW CSurfaceCamera
    m_pRealMapCamera.Create(dRENDER_TARGET_MAP_SIZE, dRENDER_TARGET_MAP_SIZE)

    m_pRealMapCamera2 = NTL_NEW CSurfaceCamera
    m_pRealMapCamera2.Create(dRESULT_DEFUALT_SIZE, dRESULT_DEFUALT_SIZE)

    NTL_RETURNVOID()

def DestroyCamera(self) -> "VOID":
    NTL_FUNCTION("CMapItem::DestroyCamera")

    m_pRealMapCamera.Destroy()
    NTL_DELETE(m_pRealMapCamera)

    m_pRealMapCamera2.Destroy()
    NTL_DELETE(m_pRealMapCamera2)

    NTL_RETURNVOID()

def Create(self) -> "VOID":
    NTL_FUNCTION("CMapItem::Create")

    # Real minimap surface
    m_SurfaceMap.SetRectWH(0, 0, dRESULT_DEFUALT_SIZE, dRESULT_DEFUALT_SIZE)

    m_SurfaceMap2.SetFilterTexture( Logic_CreateTexture("minimapMask.png") )
    m_SurfaceMap2.SetRectWH(860, 30, dSURFACE_SIZE, dSURFACE_SIZE)

    NTL_RETURNVOID()

def SetPosition(self, iXPos, iYPos) -> "VOID":
    m_SurfaceMap2.SetPosition(iXPos, iYPos)

def SetScale(self, fScale) -> "VOID":
    m_fScale = fScale

def GetScale(self) -> "RwReal":
    return m_fScale

def GetRate(self) -> "RwReal":
    return dSURFACE_SIZE / (dRESULT_DEFUALT_SIZE*m_fScale)

def ReadyMakeTexture(self, fElapsed) -> "RwBool":
    # 아직 서버로 부터 EnterWorld 패킷을 받지 않았다
    uiWorldID = Logic_GetActiveWorldId()
    if uiWorldID == 0:
        return False

    vFieldPos: "RwV3d" = None
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
    iFieldIndex = pWorldEntity.GetWorldFieldIdx( pAvatar.GetPosition(), vFieldPos )

    if iFieldIndex == -1:
        return False

    if m_iCurField != iFieldIndex or uiWorldID != m_PostWorldID:
        m_iPostField = m_iCurField
        m_iCurField = iFieldIndex

        UpdateAreaRect(vFieldPos)
        UpdatePotalMapUpdateResource()


    # Create Texture
    if not m_pRealMapCamera.CameraBeginUpdate():
        return False

    # UV 조정 : 오른손 좌표계를 쓰기에 좌상단 방향이 + 이다.
    vAvatarPos = pAvatar.GetPosition()
    iAreaSize = dGET_WORLD_PARAM().WorldFieldSize * dONE_SIZE_RESOURCE_COUNT
    fHalfSize = dRESULT_DEFUALT_SIZE / 2.
    fU_R = (m_rtAreaRect.left - vAvatarPos.x + fHalfSize*m_fScale) / iAreaSize
    fU_L = (m_rtAreaRect.left - vAvatarPos.x - fHalfSize*m_fScale) / iAreaSize
    fV_B = (m_rtAreaRect.top - vAvatarPos.z + fHalfSize*m_fScale) / iAreaSize
    fV_T = (m_rtAreaRect.top - vAvatarPos.z - fHalfSize*m_fScale) / iAreaSize

    m_SurfaceMap.GetSurface().m_SnapShot.UVs[0] = fU_L
    m_SurfaceMap.GetSurface().m_SnapShot.UVs[1] = fV_T
    m_SurfaceMap.GetSurface().m_SnapShot.UVs[2] = fU_R
    m_SurfaceMap.GetSurface().m_SnapShot.UVs[3] = fV_B

    for i in range(0, NUM_MAPPOSITON):
        if m_ResourceSurface[i].GetTexture():
            m_ResourceSurface[i].Render()

    return True

def EndMakeTexture(self) -> "VOID":
    m_pRealMapCamera.CameraEndUpdate()

    m_pRealMapCamera.CreateTexture()

    m_SurfaceMap.SetTexture(m_pRealMapCamera.GetTexture())

    # Create Texture
    if m_pRealMapCamera2.CameraBeginUpdate():
        m_SurfaceMap.Render()

        m_pRealMapCamera2.CameraEndUpdate()

        m_pRealMapCamera2.CreateTexture()

    m_SurfaceMap2.SetTexture(m_pRealMapCamera2.GetTexture())

def Render(self) -> "VOID":
    m_SurfaceMap2.Render()

def UpdateAreaRect(self, vFieldPos) -> "VOID":
    m_rtAreaRect.left = vFieldPos.x + dGET_WORLD_PARAM().WorldFieldSize * 2
    m_rtAreaRect.right = vFieldPos.x - dGET_WORLD_PARAM().WorldFieldSize
    m_rtAreaRect.top = vFieldPos.z + dGET_WORLD_PARAM().WorldFieldSize * 2
    m_rtAreaRect.bottom = vFieldPos.z - dGET_WORLD_PARAM().WorldFieldSize

def UpdatePotalMapUpdateResource(self) -> "VOID":
    curWorldID = Logic_GetActiveWorldId()

    if m_PostWorldID != curWorldID:
        m_PostWorldID = curWorldID

        for i in range(0, NUM_MAPPOSITON):
            # 월드가 바뀌면 리소스를 전부 다시 읽어들인다
            Logic_DeleteTexture(m_ResourceSurface[i].GetTexture())
            m_ResourceSurface[i].UnsetTexture()
            LoadingSurface(m_ResourceSurface[i], CalcIndex(m_iCurField, i), i)
    else:
        iFieldIndex: "RwInt32" = None
        dict mapResourceSurface
        dict.iterator it_resource

        # 기존의 리소스를 보관
        for i in range(0, NUM_MAPPOSITON):
            iFieldIndex = CalcIndex(m_iPostField, i)

            if iFieldIndex != INVALID_INDEX and m_ResourceSurface[i].GetTexture() != None:
                mapResourceSurface[iFieldIndex] = m_ResourceSurface[i].GetTexture()

            m_ResourceSurface[i].UnsetTexture()

        for i in range(0, NUM_MAPPOSITON):
            iFieldIndex = CalcIndex(m_iCurField, i)
            it_resource = mapResourceSurface.find(iFieldIndex)

            if it_resource == mapResourceSurface.end():
                # 새로운 리소스를 로딩한다
                LoadingSurface(m_ResourceSurface[i], iFieldIndex, i)
            else:
                # 기존 리소스를 활용한다
                m_ResourceSurface[i].SetTexture(it_resource.second)
                mapResourceSurface.erase(it_resource)

        # 재활용되지 않는 리소스는 삭제한다
        it_resource = mapResourceSurface.begin()
        while True:  # was: for(; it_resource != mapResourceSurface.end() ; ++it_resource)  TODO(snake): figure out what this loop does
            Logic_DeleteTexture(it_resource.second)

def LoadingSurface(self, surface, iFieldIndex, iMapPosition) -> "VOID":
    if iFieldIndex == INVALID_INDEX:
        return

    acPathName = ""
    acFileName = ""
    pWorldTable = API_GetTableContainer().GetWorldTable()
    pWORLD_TBLDAT = sWORLD_TBLDAT( pWorldTable.FindData(Logic_GetActiveWorldTableId()) )

    # 미니맵의 리소스는 4자리의 숫자로 된 파일이름으로 되어 있다
    # 확장자는 DDS 이며 현재 프로젝트에서 DDS는 확장자를 붙이지 않고 쓴다
    sprintf_s(acFileName, "%04d", iFieldIndex)

    .WideCharToMultiByte(GetACP(), 0, pWORLD_TBLDAT.wszResourceFolder, -1, acPathName, 256, None, None)


    surface.SetTexture( Logic_CreateTexture(acFileName, TEXTYPE_MAP, acPathName ) )
    surface.SetRectWH((iMapPosition%dONE_SIZE_RESOURCE_COUNT) * dFIELD_RESOURCE_SIZE, (iMapPosition/dONE_SIZE_RESOURCE_COUNT) * dFIELD_RESOURCE_SIZE, dFIELD_RESOURCE_SIZE, dFIELD_RESOURCE_SIZE)

def CalcIndex(self, iCenterIndex, iPosition) -> "RwInt32":
    iResult: "RwInt32" = None

    # 월드의 한 축의 사이즈
    iWorldEdgeSize = dGET_WORLD_PARAM().WorldFieldNum

    match iPosition:
        case MP_LT:
            iCompare = iCenterIndex + iWorldEdgeSize
            iResult = iCompare + 1

            # 세로축이 다르면 가장 좌측이라 이보다 좌측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case MP_CT:
            iCompare = iCenterIndex + iWorldEdgeSize
            iResult = iCompare

            break
        case MP_RT:
            iCompare = iCenterIndex + iWorldEdgeSize
            iResult = iCompare - 1

            # 세로축이 다르면 가장 우측이라 이보다 우측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case MP_LC:
            iCompare = iCenterIndex
            iResult = iCompare + 1

            # 세로축이 다르면 가장 좌측이라 이보다 좌측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case MP_CC:
            iResult = iCenterIndex
            break
        case MP_RC:
            iCompare = iCenterIndex
            iResult = iCompare - 1

            # 세로축이 다르면 가장 우측이라 이보다 우측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case MP_LB:
            iCompare = iCenterIndex - iWorldEdgeSize
            iResult = iCompare + 1

            if iCompare < 0:
                iResult = INVALID_INDEX
                break

            # 세로축이 다르면 가장 좌측이라 이보다 좌측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case MP_CB:
            iCompare = iCenterIndex - iWorldEdgeSize
            iResult = iCompare

            if iCompare < 0:
                iResult = INVALID_INDEX
                break

            break
        case MP_RB:
            iCompare = iCenterIndex - iWorldEdgeSize
            iResult = iCompare - 1

            if iCompare < 0:
                iResult = INVALID_INDEX
                break

            # 세로축이 다르면 가장 우측이라 이보다 우측의 필드는 없음을 나타낸다
            if (iCompare/iWorldEdgeSize) != (iResult/iWorldEdgeSize):
                iResult = INVALID_INDEX
                break

            break
        case _:
            DBO_FAIL("wrong index")
            iResult = INVALID_INDEX
            break

    if not IsWorldIndex(iResult):
        iResult = INVALID_INDEX

    return iResult

def GetAreaRect(self) -> "CMapItem.RealRect":
    return m_rtAreaRect

def IsWorldIndex(self, iIndex) -> "RwBool":
    if 0 <= iIndex and iIndex < dGET_WORLD_PARAM().WorldHeightfieldNum:
        return True

    return False

#//////////////////////////////////////////////////////////////////////////////
# CMinimapGui
#//////////////////////////////////////////////////////////////////////////////

def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    ,m_pMapShowBtn(None)
,m_pMapHideBtn(None)
,m_pWorldMapBtn(None)
,m_pExpansionBtn(None)
,m_pReductionBtn(None)
,m_fElapsedTime(0.0)
,m_byMapStyle(MS_NORMAL)
,m_byCurScale(1)
,m_idxAreaInfoIndex(0xffffffff)
    m_tSCRAMBLE_VISIBLE.bScramble = False
    m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam = False
    m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam = False

    m_fMiniMapScaleLevels[0] = dMAP_SCALE_0
    m_fMiniMapScaleLevels[1] = dMAP_SCALE_1
    m_fMiniMapScaleLevels[2] = dMAP_SCALE_2

    m_pMapNameTextTable = API_GetTableContainer().GetTextAllTable().GetMapNameTbl()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////
# Operation

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION("CMinimapGui::Create")

    if not CNtlPLGui.Create("", "gui\\Minimap.srf", "gui\\Minimap.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    acBuffer = ""

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    m_pMapShowBtn = (gui.CButton*)GetComponent( "btnMapShow" )
    m_pMapHideBtn = (gui.CButton*)GetComponent( "btnMapHide" )
    m_pWorldMapBtn = (gui.CButton*)GetComponent( "btnWorldMap" )
    m_pExpansionBtn = (gui.CButton*)GetComponent( "btnZoomIn" )
    m_pReductionBtn = (gui.CButton*)GetComponent( "btnZoomOut" )
    m_pRegionTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )

    m_pRegionTitle.CreateFontStd(DEFAULT_FONT, 105, DEFAULT_FONT_ATTR)

    m_pMapShowBtn .SetToolTip(GetDisplayStringManager().GetString("DST_MINIMAP_SHOW_MINIMAP"))
    m_pMapHideBtn .SetToolTip(GetDisplayStringManager().GetString("DST_MINIMAP_MINIMIZE"))
    m_pWorldMapBtn .SetToolTip(GetDisplayStringManager().GetString("DST_MINIMAP_SHOW_WORLDMAP"))
    m_pExpansionBtn .SetToolTip(GetDisplayStringManager().GetString("DST_MINIMAP_ZOOM_IN"))
    m_pReductionBtn .SetToolTip(GetDisplayStringManager().GetString("DST_MINIMAP_ZOOM_OUT"))

    rtScreen = m_pThis.GetScreenRect()
    m_surBack.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfMiniMapBack" ) )
    m_surBack.SetPositionfromParent(9, 31)
    m_surFrame.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfMiniMapTitleBar" ) )
    m_surFrame.SetPosition( rtScreen.left, rtScreen.top + MINIMAP_BAR_Y )

    m_surMarkAvatar.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfMarkAvatarMinimap" ) )

    # Create mini-map items
    m_MapItem.Create()

    # Mob mark
    m_surMarkMob[MMT_STRONG] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkMobStrong" ) )
    m_surMarkMob[MMT_NORMAL] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkMobNormal" ) )
    m_surMarkMob[MMT_WEAK] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkMobWeak" ) )
    m_surMarkMob[MMT_HAVE_DRAGONBALL] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkMobHaveDragonBall" ) )
    m_surMarkMob[MMT_HAVE_QUEST].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfMarkMobQuest"))

    # Quest Mark
    m_surMarkQuest[QMT_NEW] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfNewQuest" ) )
    m_surMarkQuest[QMT_PROGRESS] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfProgressQuest" ) )
    m_surMarkQuest[QMT_REWARD] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRewardQuest" ) )

    # Next Quest Mark
    m_surMarkNextQuest[NQMT_INSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfNextQuest" ) )
    m_surMarkNextQuest[NQMT_INSIGHT_POSITION] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfNextQuest_Position" ) )
    m_surMarkNextQuest[NQMT_CHECK].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("Minimap.srf", "srsNextQuestCheck"))
    m_surMarkNextQuest[NQMT_OUTSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfNextQuestArrow" ) )

    # Checkpoint mark
    m_surMarkCheckPoint[MMP_INSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfNextQuest" ) )
    m_surMarkCheckPoint[MMP_OUTSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfNextQuestArrow" ) )

    # Party member mark
    m_surMarkPartyMember[MMP_INSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkPartyMember" ) )
    m_surMarkPartyMember[MMP_OUTSIGHT] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfMarkPartyMemberArrow" ) )

    # Battle dragonball mark (dragonball scramble)
    m_surMarkDBScrambleBall.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "WorldMap.srf", "srfBattleDragonBallIconWorld" ) )

    #Hidden Objects
    m_surHiddenObject.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfHiddenObject" ) )

    # 포포스톤
    m_surPopoStone.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfPopoStone" ) )
    m_surPopoStoneActive.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfBindPopoStone"))

    # 공유 타겟
    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        sprintf_s(acBuffer, 64, "srfCommonTargetMark_%d", i+1)
        m_surMarkCommonTarget[i].SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", acBuffer ) )

    # 도장 인장
    m_surMarkDojoSeal[DBO_TEAM_MY_TEAM] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfSealMyTeamTeam" ) )
    m_surMarkDojoSeal[DBO_TEAM_ENEMY] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfSealEnemyTeam" ) )
    m_surMarkDojoSeal[DBO_TEAM_NEUTRAILITY] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfSealNoTeam" ) )

    # (피아구분)팀을 나누어서 싸우는 경우의 사람들
    m_surCamp[CAMP_PEOPLE_MY_PARTY] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfScrambleCampPartyTeam" ) )
    m_surCamp[CAMP_PEOPLE_MY_TEAM] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfScrambleCampMyTeam" ) )
    m_surCamp[CAMP_PEOPLE_EMENY_TEAM] .SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "Minimap.srf", "srfScrambleCampEnemyTeam" ) )


    # default value
    m_pRegionTitle.SetText(L"")

    m_slotMapShowButtonClicked = m_pMapShowBtn.SigClicked().Connect( self, CMinimapGui.OnClicked_MapShowButton )
    m_slotMapHideButtonClicked = m_pMapHideBtn.SigClicked().Connect( self, CMinimapGui.OnClicked_MapHideButton )
    m_slotWorldMapClicked = m_pWorldMapBtn.SigClicked().Connect( self, CMinimapGui.OnClicked_WorldMap )
    m_slotExpansionClicked = m_pExpansionBtn.SigClicked().Connect( self, CMinimapGui.OnClicked_Expansion )
    m_slotReductionClicked = m_pReductionBtn.SigClicked().Connect( self, CMinimapGui.OnClicked_Reduction )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CMinimapGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CMinimapGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CMinimapGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CMinimapGui.OnMouseLeave )
    m_slotRegionTitleMouseMove = m_pRegionTitle.SigMouseMove().Connect( self, CMinimapGui.OnRegionTitleMouseMove )
    m_slotRegionTitleMouseLeave = m_pRegionTitle.SigMouseLeave().Connect( self, CMinimapGui.OnRegionTitleMouseLeave )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CMinimapGui.OnCaptureWheelMove )

    AdjustIconSize()

    GetNtlGuiManager().AddUpdateFunc( self )

    # Link updatebefore
    GetNtlGuiManager().AddUpdateBeforeFunc( self )

    LinkMsg(g_EventMap)
    LinkMsg(g_EventDirectionNfy)
    LinkMsg(g_EventChangeWorldConceptState)
    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventDojoStateNotify)

    NTL_RETURN(True)

def Destroy(self, arg1) -> None:
    NTL_FUNCTION("CMinimapGui::Destroy")

    #for each( sLANKMARK* pLandMark in m_listLandMark )
    #	NTL_DELETE(pLandMark);

    ClearSeal()

    CheckInfoWindow()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    # Unlink updatebefore
    GetNtlGuiManager().RemoveUpdateBeforeFunc( self )

    m_MapItem.Destroy()

    UnLinkMsg(g_EventMap)
    UnLinkMsg(g_EventDirectionNfy)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventDojoStateNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def ClearSeal(self) -> "VOID":
    dict.iterator it_Seal = m_mapScrambleSeal.begin()
    while True:  # was: for(; it_Seal != m_mapScrambleSeal.end() ; ++it_Seal)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL = it_Seal.second
        NTL_DELETE(pSCRAMBLE_SEAL)
    m_mapScrambleSeal.clear()


    dict.iterator it_SealNotify = m_mapScrambleSealNotify.begin()
    while True:  # was: for(; it_SealNotify != m_mapScrambleSealNotify.end() ; ++it_SealNotify)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL_NOTIFY = it_SealNotify.second

        if pSCRAMBLE_SEAL_NOTIFY.pFlash:
            pSCRAMBLE_SEAL_NOTIFY.pFlash.Unload()

        NTL_DELETE(pSCRAMBLE_SEAL_NOTIFY)
    m_mapScrambleSealNotify.clear()

def Update(self, fElapsed) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return

    if not IsShow() or MS_NORMAL != m_byMapStyle:
        return


    dict.iterator it_SealNotify = m_mapScrambleSealNotify.begin()
    while True:  # was: for(; it_SealNotify != m_mapScrambleSealNotify.end(); it_SealNotify++)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL_NOTIFY = it_SealNotify.second

        if pSCRAMBLE_SEAL_NOTIFY and pSCRAMBLE_SEAL_NOTIFY.pFlash:
            pSCRAMBLE_SEAL_NOTIFY.pFlash.Update(fElapsed)


    m_fElapsedTime += fElapsed

    # 연산량을 줄이기 위해 일정시간마다 Update
    if m_fElapsedTime < MINIMAP_UPDATETIME:
        return

    # m_fElapsedTime 초기화는 UpdateBeforeCamera()함수에서

    pGuild = pAvatar.GetGuild()
    pwcAvatarGuildName = pGuild.GetGuildName()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )
    pBeData = CNtlBeCharData(pAvatar.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_hBus_with_Avatar = pCtrlStuff.sRide.hTargetSerialId

    m_vecTriggerObject.clear()
    m_vecMob.clear()
    m_vecNPC.clear()
    m_vecQuest.clear()
    m_vectNextQuest.clear()
    m_vecPartyMember.clear()
    m_vecDBScrambleBall.clear()
    m_listCampPeople.clear()

    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        m_aCommonTarget[i].bShow = False
        m_aCommonTarget[i].bInfoWindow = False


    # 대상의 위치를 임시 저장
    v3TempPos: "RwV3d" = None
    rtScreen = m_pThis.GetScreenRect()

    v3Avatar = pAvatar.GetPosition()
    v2Avatar: "RwV2d" = None
    v2Avatar.x = v3Avatar.x
    v2Avatar.y = v3Avatar.z

    # 아바타
    if m_hBus_with_Avatar == INVALID_SERIAL_ID:
        vDirAvatar = pAvatar.GetDirection()
        v2DirAvatar: "RwV2d" = None
        v2DirAvatar.x = vDirAvatar.x
        v2DirAvatar.y = vDirAvatar.z

        m_surMarkAvatar.SetZRot( GetAngle(v2DirAvatar) )

    pSobGroup = None
    fRealRate = m_MapItem.GetRate()

    fLimitedDistance: "RwReal" = None

    if m_MapItem.GetScale() < 1.0:
        fLimitedDistance = (dRESULT_DEFUALT_SIZE/2 * m_MapItem.GetScale()) - 5  # : Adjust
    else:
        fLimitedDistance = (dRESULT_DEFUALT_SIZE/2 * m_MapItem.GetScale()) - 14  # : Adjust


    ahBus_with_Party = [None] * NTL_MAX_MEMBER_IN_PARTY  # was SERIAL_HANDLE[NTL_MAX_MEMBER_IN_PARTY]
    pParty = pAvatar.GetParty()

    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        ahBus_with_Party[i] = INVALID_SERIAL_ID


    if m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam or m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam:
        # 도장전 팀
        pSobGroup = GetNtlSobManager().GetSobGroup( SLCLASS_PLAYER )
        if pSobGroup:
            pWorldConcept = CNtlWorldConceptScramble( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DOJO_SCRAMBLE) )
            if pWorldConcept:
                it: "CNtlSobGroup.MapObject.iterator" = None
                for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
                    pSobPlayer = CNtlSobPlayer( it.second )
                    pSobPlayerAttr = CNtlSobPlayerAttr( pSobPlayer.GetSobAttr() )
                    pwcGuildName = pSobPlayer.GetGuildName()
                    v3Pos = pSobPlayer.GetPosition()

                    tCAMP_PEOPLE: "sCAMP_PEOPLE" = None

                    tCAMP_PEOPLE.v2Pos.x = v3Pos.x
                    tCAMP_PEOPLE.v2Pos.y = v3Pos.z
                    tCAMP_PEOPLE.pwcName = pSobPlayerAttr.GetName()

                    TransWorldToMapAxis( v2Avatar, tCAMP_PEOPLE.v2Pos, fRealRate, tCAMP_PEOPLE.v2Icon )

                    if pWorldConcept.IsEnemy(pwcAvatarGuildName, pwcGuildName):
                        if not m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam:
                            continue

                        tCAMP_PEOPLE.ePeopleType = CAMP_PEOPLE_EMENY_TEAM
                    else:
                        if not m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam:
                            continue

                        if Logic_IsMyPartyMember( pSobPlayer.GetSerialID() ):
                            tCAMP_PEOPLE.ePeopleType = CAMP_PEOPLE_MY_PARTY
                        else:
                            tCAMP_PEOPLE.ePeopleType = CAMP_PEOPLE_MY_TEAM

                    m_listCampPeople.push_back(tCAMP_PEOPLE)

    if not m_tSCRAMBLE_VISIBLE.bScramble:
        # 파티 맴버 위치 업데이트
        byPartyMemberIndex = 0
        it_party = pParty.Begin()
        while True:  # was: for(; it_party != pParty->End() ; ++it_party)  TODO(snake): figure out what this loop does
            pMember = sPartyMember( *it_party )

            ahBus_with_Party[byPartyMemberIndex] = pMember.hBusSerial
            byPartyMemberIndex += 1


            if pMember.hSerial == pAvatar.GetSerialID():
                continue

            if pMember.uiWorldID != Logic_GetActiveWorldId():
                continue

            partyMember: "sPARTYMEMBER" = None

            partyMember.v2Pos.x = pMember.vPos.x
            partyMember.v2Pos.y = pMember.vPos.z
            partyMember.pwcName = pMember.wszMemberName

            if pMember.hBusSerial == INVALID_SERIAL_ID:
                partyMember.bShow = True
                partyMember.bInfoWindow = True
            else:
                partyMember.bShow = False
                partyMember.bInfoWindow = True

            if IsV2MoreLength(partyMember.v2Pos, v2Avatar, fLimitedDistance):
                # 일정 거리 떨어진 파티원의 화살표 아이콘은 아예 보여주지 않는다
                if Logic_InFollowRange(pAvatar, pMember.vPos, dLENGTH_VISIBLE_PARTY_ARROW ):
                    continue

                partyMember.eType = MMP_OUTSIGHT

                v2Dir: "RwV2d" = None

                RwV2dSub(v2Dir, partyMember.v2Pos, v2Avatar)
                partyMember.fAngle = GetAngle(v2Dir, v2Dir)

                # GUI는 x, y가 +방향이 반대방향
                v2Dir *= -1.

                partyMember.v2OutCenter = v2Dir * dNEXTQUEST_ICON_DISTANCE_FROM_CENTER

                partyMember.v2OutCenter.x += MINIMAP_CENTER_X
                partyMember.v2OutCenter.y += MINIMAP_CENTER_Y

            else:
                partyMember.eType = MMP_INSIGHT
                TransWorldToMapAxis( v2Avatar, partyMember.v2Pos, fRealRate, partyMember.v2Icon )


                iCommonTargetIndex = Logic_isPartyShareTarget(pMember.hSerial)
                if iCommonTargetIndex >= 0:
                    partyMember.bShow = True
                    SetCommonTargetInfo(iCommonTargetIndex, partyMember.v2Pos, partyMember.v2Icon)

            m_vecPartyMember.push_back(partyMember)

    # Battle dragonballs (dragonball scramble). They are spread over the main world.
    pDBScrambleInfo = GetDboGlobal().GetDBScrambleInfo()
    if pDBScrambleInfo.bSeason and pDBScrambleInfo.bBallLocation and Logic_GetActiveWorldTableId() == dMINIMAP_MAINWORLD_TBLIDX:
        for byBall in range(0, NTL_ITEM_MAX_DRAGONBALL):
            ball: "sDBSCRAMBLE_BALL" = None

            ball.v2Pos.x = pDBScrambleInfo.avBallLoc[byBall].x
            ball.v2Pos.y = pDBScrambleInfo.avBallLoc[byBall].z
            ball.byStar = byBall + 1

            if IsV2MoreLength(ball.v2Pos, v2Avatar, fLimitedDistance):
                continue

            TransWorldToMapAxis( v2Avatar, ball.v2Pos, fRealRate, ball.v2Icon )

            m_vecDBScrambleBall.push_back(ball)

    # 트리거 오브젝트 위치 업데이트
    pSobGroup = GetNtlSobManager().GetSobGroup( SLCLASS_TRIGGER_OBJECT )
    if pSobGroup:
        pOtherParam = pAvatar.GetOtherParam()
        pBindInfo = pOtherParam.GetBindInfo()
        it: "CNtlSobGroup.MapObject.iterator" = None
        for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
            pTriggerObject = CNtlSobTriggerObject( it.second )
            if not pTriggerObject:
                DBO_FAIL("Not exist trigger object of handle : " << it.second)
                continue

            pTriggerObjectAttr = CNtlSobTriggerObjectAttr( pTriggerObject.GetSobAttr() )
            pOBJECT_TBLDAT = pTriggerObjectAttr.GetTriggerObjectTbl()

            if BIT_FLAG_TEST(pOBJECT_TBLDAT.dwFunction,eDBO_TRIGGER_OBJECT_FUNC_BIND):
                if pBindInfo.byBindType == REVIVAL_TYPE_BIND_POINT and pBindInfo.BindedWorldID == Logic_GetActiveWorldId():
                    v3TempPos = pTriggerObject.GetPosition()

                    triggerObject: "sTRIGGER_OBJECT" = None

                    triggerObject.v2Pos.x = v3TempPos.x
                    triggerObject.v2Pos.y = v3TempPos.z
                    TransWorldToMapAxis( v2Avatar, triggerObject.v2Pos, fRealRate, triggerObject.v2Icon )
                    triggerObject.eType = TOMT_POPOSTONE
                    triggerObject.bShow = (pBindInfo.uiBindedObejcTblIdx == pOBJECT_TBLDAT.tblidx) ? True : False
                    triggerObject.bInfoWindow = True
                    triggerObject.wstrText = GetDisplayStringManager().GetString("DST_MINIMAP_POPOSTONE")

                    iCommonTargetIndex = Logic_isPartyShareTarget( pTriggerObject.GetSerialID() )
                    if iCommonTargetIndex >= 0:
                        triggerObject.bShow = False
                        SetCommonTargetInfo(iCommonTargetIndex, triggerObject.v2Pos, triggerObject.v2Icon)

                    m_vecTriggerObject.push_back( triggerObject )

    # 몬스터 위치 업데이트
    pSobGroup = GetNtlSobManager().GetSobGroup( SLCLASS_MONSTER )
    if pSobGroup:
        pQuestAgency = API_GetQuestAgency()

        it: "CNtlSobGroup.MapObject.iterator" = None
        for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
            pMonster = CNtlSobMonster( it.second )
            pMonsterAttr = CNtlSobMonsterAttr( pMonster.GetSobAttr() )

            if NTL_FSMSID_DIE == Logic_GetActorStateId(pMonster):
                continue


            v3TempPos = pMonster.GetPosition()

            monster: "sMONSTER" = None

            monster.eMobMarkType = MMT_NORMAL
            monster.bShow = True
            monster.bInfoWindow = True

            # tw: dragon ball first, then mobs a progressing quest still needs, then the strength grade
            if pMonsterAttr.IsHaveDragonBall() and Logic_ExistScouterEffect(ACTIVE_SCOUTER_CHECK_DRAGONBALL):
                monster.eMobMarkType = MMT_HAVE_DRAGONBALL
            elif pQuestAgency and pQuestAgency.IsQuestMob(pMonsterAttr.GetMobTbl()):
                monster.eMobMarkType = MMT_HAVE_QUEST
            else:
                byCGType = Logic_GetCounterpartGradeType(pAvatarAttr, pMonsterAttr)

                if byCGType == CGT_STRONG_1:
                    monster.eMobMarkType = MMT_STRONG
                elif byCGType == CGT_WEAK_1:
                    monster.eMobMarkType = MMT_WEAK
                else:
                    monster.eMobMarkType = MMT_NORMAL

            monster.v2Pos.x = v3TempPos.x
            monster.v2Pos.y = v3TempPos.z
            monster.pMOB_TBLDAT = pMonsterAttr.GetMobTbl()

            TransWorldToMapAxis( v2Avatar, monster.v2Pos, fRealRate, monster.v2Icon )

            iCommonTargetIndex = Logic_isPartyShareTarget( pMonster.GetSerialID() )
            if iCommonTargetIndex >= 0:
                monster.bShow = False
                SetCommonTargetInfo(iCommonTargetIndex, monster.v2Pos, monster.v2Icon)

            m_vecMob.push_back( monster )

    # NPC, 퀘스트 위치 업데이트
    pSobGroup = GetNtlSobManager().GetSobGroup( SLCLASS_NPC )

    pNpcServerTbl = API_GetTableContainer().GetNpcServerTable()

    if pSobGroup:
        it: "CNtlSobGroup.MapObject.iterator" = None

        for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
            pNpc = CNtlSobNpc( (*it).second )
            pNpcAttr = CNtlSobNpcAttr( pNpc.GetSobAttr() )

            v3TempPos = pNpc.GetPosition()

            if pNpc.GetQuestMark():
                sQuest: "sMINIMAP_QUEST" = None

                sQuest.v2Pos.x = v3TempPos.x
                sQuest.v2Pos.y = v3TempPos.z
                sQuest.ucQuest = pNpc.GetQuestMark()
                sQuest.pNPC_TBLDAT = pNpcAttr.GetNpcTbl()
                sQuest.bShow = True
                sQuest.bInfoWindow = True
                TransWorldToMapAxis( v2Avatar, sQuest.v2Pos, fRealRate, sQuest.v2Icon )

                iCommonTargetIndex = Logic_isPartyShareTarget( pNpc.GetSerialID() )
                if iCommonTargetIndex >= 0:
                    sQuest.bShow = False
                    SetCommonTargetInfo(iCommonTargetIndex, sQuest.v2Pos, sQuest.v2Icon)

                m_vecQuest.push_back( sQuest )
            else:
                pNPC_TBLDAT = pNpcAttr.GetNpcTbl()

                if pNPC_TBLDAT.byJob == NPC_JOB_TALKER or pNPC_TBLDAT.byJob == NPC_JOB_GATE_KEEPER or pNPC_TBLDAT.byJob == NPC_JOB_COMIC_NPC or pNPC_TBLDAT.bValidity_Able == False:
                    continue

                pNpcServerTbldat = sNPC_SERVER_TBLDAT(pNpcServerTbl.FindData(pNPC_TBLDAT.tblidx))
                if pNpcServerTbldat.bValidity_Able == False:
                    continue

                sNPC: "sMINIMAP_NPC" = None

                sNPC.v2Pos.x = v3TempPos.x
                sNPC.v2Pos.y = v3TempPos.z
                sNPC.ucJob = pNPC_TBLDAT.byJob
                sNPC.bGetOnBus = False
                sNPC.bShow = True
                sNPC.bInfoWindow = True
                sNPC.pNPC_TBLDAT = pNpcAttr.GetNpcTbl()
                sNPC.hHandle = pNpc.GetSerialID()
                TransWorldToMapAxis( v2Avatar, sNPC.v2Pos, fRealRate, sNPC.v2Icon )

                iCommonTargetIndex = Logic_isPartyShareTarget( pNpc.GetSerialID() )
                if iCommonTargetIndex >= 0:
                    sNPC.bShow = False
                    SetCommonTargetInfo(iCommonTargetIndex, sNPC.v2Pos, sNPC.v2Icon)
                elif Logic_IsBus( CNtlSobActor(pNpc) ):
                    # 아바타가 타고 있는 버스
                    if pNpc.GetSerialID() == m_hBus_with_Avatar:
                        sNPC.bGetOnBus = True
                    else:
                        # 파티원이 타고 있는 버스인지 검사
                        for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
                            if ahBus_with_Party[i] == pNpc.GetSerialID():
                                sNPC.bGetOnBus = True
                                break

                m_vecNPC.push_back( sNPC )

    # Sob 객체는 없지만 테이블상에 미니맵 영역에 위치하는 NPC를 찾는다
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE) == False:
        pTCSMain = GetTSCMain()
        pEntityFastFinder = pTCSMain.GetEntityFastFinder()
        if pEntityFastFinder:
            pWorldMng = pEntityFastFinder.FindWorldMng( Logic_GetActiveWorldTableId() )
            if pWorldMng:
                pNPCSpawnTbl = API_GetTableContainer().GetNpcSpawnTable( Logic_GetActiveWorldTableId() )

                if pNPCSpawnTbl:
                    pNPCTable = API_GetTableContainer().GetNpcTable()
                    list FindEntityList

                    pWorldMng.FindEntity( v3Avatar.x, v3Avatar.z, fLimitedDistance, FindEntityList )

                    # avooo's commnet : Will be modified by finding data in this partial preprocessed file
                    for each( sTSEntity* pTSEntity in FindEntityList )
                        bExist = False

                        for i in range(0, m_vecNPC.size()):
                            pstNPC = &m_vecNPC[i]

                            if pTSEntity.uiTSEntityID == pstNPC.pNPC_TBLDAT.tblidx:
                                bExist = True
                                break

                        for i in range(0, m_vecQuest.size()):
                            pstQuest = &m_vecQuest[i]

                            if pTSEntity.uiTSEntityID == pstQuest.pNPC_TBLDAT.tblidx:
                                bExist = True
                                break

                        if not bExist:
                            pNPC_TBLDAT = sNPC_TBLDAT( pNPCTable.FindData(pTSEntity.uiTSEntityID) )
                            if pNPC_TBLDAT:
                                if BIT_FLAG_TEST(pNPC_TBLDAT.dwFunc_Bit_Flag, NPC_FUNC_FLAG_MOVING_NPC):
                                    continue

                                if pNPC_TBLDAT.byJob == NPC_JOB_TALKER or pNPC_TBLDAT.byJob == NPC_JOB_GATE_KEEPER or pNPC_TBLDAT.byJob == NPC_JOB_COMIC_NPC or pNPC_TBLDAT.bValidity_Able == False:
                                    continue

                                pNpcServerTbldat = sNPC_SERVER_TBLDAT(pNpcServerTbl.FindData(pNPC_TBLDAT.tblidx))
                                if pNpcServerTbldat.bValidity_Able == False:
                                    continue


                                sNPC: "sMINIMAP_NPC" = None
                                it_Spawn = pNPCSpawnTbl.Begin()

                                while True:  # was: for(; it_Spawn != pNPCSpawnTbl->End() ; ++it_Spawn)  TODO(snake): figure out what this loop does
                                    pSPAWN_TBLDAT = sSPAWN_TBLDAT( it_Spawn.second )
                                    if pSPAWN_TBLDAT and pSPAWN_TBLDAT.mob_Tblidx == pNPC_TBLDAT.tblidx:
                                        sNPC.v2Pos.x = pSPAWN_TBLDAT.vSpawn_Loc.x
                                        sNPC.v2Pos.y = pSPAWN_TBLDAT.vSpawn_Loc.z
                                        sNPC.ucJob = pNPC_TBLDAT.byJob
                                        sNPC.bGetOnBus = False
                                        sNPC.pNPC_TBLDAT = pNPC_TBLDAT
                                        TransWorldToMapAxis( v2Avatar, sNPC.v2Pos, fRealRate, sNPC.v2Icon )

                                        m_vecNPC.push_back( sNPC )
                                        break
                            else:
                                DBO_FAIL("When searching NPC position, Can not find NPC table of index : " << pTSEntity.uiTSEntityID)


    # Update the next quest location
    pOtherParam = GetNtlSLGlobal().GetSobAvatar().GetOtherParam()
    for it in range(pOtherParam.GetNextQuestBegin(), pOtherParam.GetNextQuestEnd()):
        nextQuest: "sNEXT_QUEST" = None
        SLNextQuest = it.second

        # It does not show if it exists in another world.
        if Logic_GetActiveWorldId() != SLNextQuest.WorldID:
            continue
        else:
            nextQuest.bShow = SLNextQuest.bShow
            nextQuest.bInfoWindow = SLNextQuest.bShow

        hHandle = INVALID_SERIAL_ID

        if SLNextQuest.eTargetType == eQMI_TARGET_TYPE_NPC:
            hHandle = GetNtlSobManager().GetNpcTriggerSerialFromId(SLNextQuest.Tblidx)
            pNPC = CNtlSobNpc( GetNtlSobManager().GetSobObject(hHandle) )

            if pNPC:
                # If there is an NPC nearby, it gets its location from the Sob object
                v3TempPos = pNPC.GetPosition()
            else:
                # if there is no Sob object, it fetches position data of spawn table stored in ts side
                pPos = GetTSCMain().FindNPCPosition(SLNextQuest.WorldID, SLNextQuest.Tblidx)

                v3TempPos.x = pPos.x
                v3TempPos.y = pPos.y
                v3TempPos.z = pPos.z

            nextQuest.pTable = SLNextQuest.pNPC_TBLDAT
        else:
            v3TempPos.x = SLNextQuest.v3RealPosition.x
            v3TempPos.z = SLNextQuest.v3RealPosition.z

        nextQuest.v2Pos.x = v3TempPos.x
        nextQuest.v2Pos.y = v3TempPos.z

        if IsV2MoreLength(nextQuest.v2Pos, v2Avatar, fLimitedDistance):
            nextQuest.eType = NQMT_OUTSIGHT

            v2Dir: "RwV2d" = None

            RwV2dSub(v2Dir, nextQuest.v2Pos, v2Avatar)
            nextQuest.fAngle = GetAngle(v2Dir, v2Dir)

            # GUI는 x, y가 +방향이 반대방향
            v2Dir *= -1.

            nextQuest.v2OutCenter = v2Dir * dNEXTQUEST_ICON_DISTANCE_FROM_CENTER

            nextQuest.v2OutCenter.x += MINIMAP_CENTER_X
            nextQuest.v2OutCenter.y += MINIMAP_CENTER_Y
        else:
            if SLNextQuest.eTargetType == eQMI_TARGET_TYPE_POSITION:
                nextQuest.eType = NQMT_INSIGHT_POSITION
                nextQuest.bInfoWindow = False
            else:
                nextQuest.eType = NQMT_INSIGHT

            TransWorldToMapAxis( v2Avatar, nextQuest.v2Pos, fRealRate, nextQuest.v2Icon )

            if hHandle != INVALID_SERIAL_ID:
                iCommonTargetIndex = Logic_isPartyShareTarget( hHandle )
                if iCommonTargetIndex >= 0:
                    nextQuest.bShow = False
                    SetCommonTargetInfo(iCommonTargetIndex, nextQuest.v2Pos, nextQuest.v2Icon)

        nextQuest.WorldID = SLNextQuest.WorldID
        nextQuest.eTargetType = SLNextQuest.eTargetType
        nextQuest.pwcText = SLNextQuest.wstrName.c_str()

        m_vectNextQuest.push_back(nextQuest)

    # 체크 포인트
    it_CheckPoint = m_vecCheckPoint.begin()
    while True:  # was: for(; it_CheckPoint != m_vecCheckPoint.end() ; ++it_CheckPoint)  TODO(snake): figure out what this loop does
        checkPoint = *it_CheckPoint

        checkPoint.bShow = True

        if IsV2MoreLength(checkPoint.v2Pos, v2Avatar, fLimitedDistance):
            checkPoint.eType = MMP_OUTSIGHT

            v2Dir: "RwV2d" = None

            RwV2dSub(v2Dir, checkPoint.v2Pos, v2Avatar)
            checkPoint.fAngle = GetAngle(v2Dir, v2Dir)

            # GUI는 x, y가 +방향이 반대방향
            v2Dir *= -1.

            checkPoint.v2OutCenter = v2Dir * dNEXTQUEST_ICON_DISTANCE_FROM_CENTER

            checkPoint.v2OutCenter.x += MINIMAP_CENTER_X
            checkPoint.v2OutCenter.y += MINIMAP_CENTER_Y
        else:
            checkPoint.eType = MMP_INSIGHT
            TransWorldToMapAxis( v2Avatar, checkPoint.v2Pos, fRealRate, checkPoint.v2Icon )

    # 랜드마크
    # for each( sLANKMARK* pLandMark in m_listLandMark )
    # {
    # if( IsV2MoreLength(&pLandMark->v2Pos, &v2Avatar, fLimitedDistance) )
    # {
    # pLandMark->bShow = false;
    # continue;
    # }
    #
    # pLandMark->bShow = true;
    # TransWorldToMapAxis( v2Avatar, pLandMark->v2Pos, fRealRate, pLandMark->v2Icon );
    # }

    # 공유 타겟 : 혹시 위의 로직에 포함되지 않지만 공유 타겟을 가리키는 정보가 남아있는지 검사
    #			   예) 플레이어
    pSHARETARGET_INFO = pAvatar.GetParty().GetShareTargetInfos()
    if pSHARETARGET_INFO:
        for i in range(0, NTL_MAX_SHARETARGET_COUNT):
            if m_aCommonTarget[i].bShow:
                continue

            if pSHARETARGET_INFO[i].hTarget == INVALID_SERIAL_ID:
                continue

            if pSHARETARGET_INFO[i].hTarget == pAvatar.GetSerialID():
                continue

            pSob = GetNtlSobManager().GetSobObject(pSHARETARGET_INFO[i].hTarget)
            if not pSob:
                continue

            v3Pos = pSob.GetPosition()
            m_aCommonTarget[i].v2Pos.x = v3Pos.x
            m_aCommonTarget[i].v2Pos.y = v3Pos.z

            if IsV2MoreLength(m_aCommonTarget[i].v2Pos, v2Avatar, fLimitedDistance):
                continue

            m_aCommonTarget[i].bShow = True
            m_aCommonTarget[i].bInfoWindow = True
            TransWorldToMapAxis( v2Avatar, m_aCommonTarget[i].v2Pos, fRealRate, m_aCommonTarget[i].v2Icon )

            pSobAttr = pSob.GetSobAttr()

            if pSob.GetClassID() == SLCLASS_PLAYER:
                pSobPlayerAttr = CNtlSobPlayerAttr( pSobAttr )
                m_aCommonTarget[i].wstrName = pSobPlayerAttr.GetName()

    # 도장 인장
    dict.iterator it_Seal = m_mapScrambleSeal.begin()
    while True:  # was: for(; it_Seal != m_mapScrambleSeal.end() ; ++it_Seal)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL = it_Seal.second

        if IsV2MoreLength(pSCRAMBLE_SEAL.v2Pos, v2Avatar, fLimitedDistance):
            pSCRAMBLE_SEAL.bShow = False
            pSCRAMBLE_SEAL.bInfoWindow = False
            continue

        pSCRAMBLE_SEAL.bShow = True
        pSCRAMBLE_SEAL.bInfoWindow = True
        TransWorldToMapAxis( v2Avatar, pSCRAMBLE_SEAL.v2Pos, fRealRate, pSCRAMBLE_SEAL.v2Icon )

    it_SealNotify = m_mapScrambleSealNotify.begin()
    while True:  # was: for(; it_SealNotify != m_mapScrambleSealNotify.end() ; ++it_SealNotify)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL_NOTIFY = it_SealNotify.second

        if not pSCRAMBLE_SEAL_NOTIFY.pFlash:
            continue

        # only ping while an enemy is taking the seal and it is in range of the minimap
        if not pSCRAMBLE_SEAL_NOTIFY.bEnable or IsV2MoreLength(pSCRAMBLE_SEAL_NOTIFY.v2Pos, v2Avatar, fLimitedDistance):
            pSCRAMBLE_SEAL_NOTIFY.pFlash.Show(False)
            continue

        # blink: show for a while, then rest, then show again until the attack ends
        if pSCRAMBLE_SEAL_NOTIFY.fRemainTime > 0.:
            pSCRAMBLE_SEAL_NOTIFY.fRemainTime -= fElapsed
        else:
            pSCRAMBLE_SEAL_NOTIFY.fRestTime -= fElapsed
            if pSCRAMBLE_SEAL_NOTIFY.fRestTime <= 0.:
                pSCRAMBLE_SEAL_NOTIFY.fRemainTime = dSEAL_REMAIN_TIME
                pSCRAMBLE_SEAL_NOTIFY.fRestTime = dSEAL_REST_TIME

            pSCRAMBLE_SEAL_NOTIFY.pFlash.Show(False)
            continue

        v2Icon: "RwV2d" = None
        TransWorldToMapAxis( v2Avatar, pSCRAMBLE_SEAL_NOTIFY.v2Pos, fRealRate, v2Icon )

        rtFlash = pSCRAMBLE_SEAL_NOTIFY.pFlash.GetFrameResolution()
        rtFlash.SetCenterRect(v2Icon.x, v2Icon.y, rtFlash.GetWidth(), rtFlash.GetHeight())

        pSCRAMBLE_SEAL_NOTIFY.pFlash.SetPosition(rtFlash)
        pSCRAMBLE_SEAL_NOTIFY.pFlash.Show(True)

        if False == pSCRAMBLE_SEAL_NOTIFY.pFlash.IsPlayMovie():
            pSCRAMBLE_SEAL_NOTIFY.pFlash.PlayMovie(True)

def UpdateRegionTitle(self) -> "VOID":
    wstrText: "str" = None
    pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
    idxAreaInfoIndex = pWorldEntity.GetMapNameCode( GetNtlSLGlobal().GetSobAvatar().GetPosition() )

    if m_idxAreaInfoIndex != idxAreaInfoIndex:
        m_idxAreaInfoIndex = idxAreaInfoIndex

        if m_pMapNameTextTable.GetAreaName( m_idxAreaInfoIndex, wstrText ) == False:
            if m_pMapNameTextTable.GetSectorName( m_idxAreaInfoIndex, wstrText ) == False:
                if m_pMapNameTextTable.GetZoneName( m_idxAreaInfoIndex, wstrText ) == False:
                    if Logic_IsUIDevInfoVisible() == False:
                        wstrText = GetDisplayStringManager().GetString("DST_MINIMAP_UNKNOWN")

        m_pRegionTitle.SetText( wstrText.c_str() )

def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    if MS_HIDE == m_byMapStyle:
        return

    UpdateRegionTitle()

    # 연산량을 줄이기 위해 일정시간마다 Update
    if m_fElapsedTime < MINIMAP_UPDATETIME:
        return


    m_fElapsedTime = 0.0

    if m_MapItem.ReadyMakeTexture(fElapsed):
        if MS_NORMAL == m_byMapStyle:
            i = 0
            rtScreen = m_pThis.GetScreenRect()
            rtArea = m_MapItem.GetAreaRect()
            fRate = (dGET_WORLD_PARAM().WorldFieldSize * dONE_SIZE_RESOURCE_COUNT)
            / dRENDER_TARGET_MAP_SIZE

            # 랜드마크
            # for each( sLANKMARK* pLandMark in m_listLandMark )
            # {
            # if( !pLandMark->bShow )
            # continue;
            #
            # m_surMarkLandMark[pLandMark->eLandMarkType].SetCenterPosition((RwInt32)((RwReal)(rtArea.left - pLandMark->v2Pos.x)/fRate), (RwInt32)((RwReal)(rtArea.top - pLandMark->v2Pos.y)/fRate));
            # m_surMarkLandMark[pLandMark->eLandMarkType].Render();
            # }

            # 트리거 오브젝트
            for i in range(0, m_vecTriggerObject.size()):
                triggerObject = m_vecTriggerObject[i]

                if triggerObject.bShow:
                    m_surPopoStoneActive.SetCenterPosition(((rtArea.left - triggerObject.v2Pos.x)/fRate), ((rtArea.top - triggerObject.v2Pos.y)/fRate))
                    m_surPopoStoneActive.Render()
                else:
                    m_surPopoStone.SetCenterPosition(((rtArea.left - triggerObject.v2Pos.x) / fRate), ((rtArea.top - triggerObject.v2Pos.y) / fRate))
                    m_surPopoStone.Render()

            # 히든 오브젝트
            for i in range(0, m_vecHiddenObject.size()):
                hiddenObject = m_vecHiddenObject[i]

                if hiddenObject.bShow:
                    m_surHiddenObject.SetCenterPosition(((rtArea.left - hiddenObject.v2Pos.x)/fRate), ((rtArea.top - hiddenObject.v2Pos.y)/fRate))
                    m_surHiddenObject.Render()

            # 도장 인장
            dict.iterator it_Seal = m_mapScrambleSeal.begin()
            while True:  # was: for(; it_Seal != m_mapScrambleSeal.end() ; ++it_Seal)  TODO(snake): figure out what this loop does
                pSCRAMBLE_SEAL = it_Seal.second

                if pSCRAMBLE_SEAL.bShow:
                    m_surMarkDojoSeal[pSCRAMBLE_SEAL.eTeamSeal].SetCenterPosition(((rtArea.left - pSCRAMBLE_SEAL.v2Pos.x)/fRate), ((rtArea.top - pSCRAMBLE_SEAL.v2Pos.y)/fRate))
                    m_surMarkDojoSeal[pSCRAMBLE_SEAL.eTeamSeal].Render()

            # 몬스터
            for i in range(0, m_vecMob.size()):
                monster = m_vecMob[i]

                if not monster.bShow:
                    continue

                if monster.eMobMarkType >= NUM_MMT:
                    DBO_FAIL("Invalid mob mark type")
                    continue

                m_surMarkMob[monster.eMobMarkType].SetCenterPosition(((rtArea.left - monster.v2Pos.x)/fRate), ((rtArea.top - monster.v2Pos.y)/fRate))
                m_surMarkMob[monster.eMobMarkType].Render()

            # NPC
            fNPCMarkRate = dICON_RATE_0

            match m_byCurScale:
                case 0:
                    fNPCMarkRate = dICON_RATE_0
                    break
                case 1:
                    fNPCMarkRate = dICON_RATE_1
                    break
                case 2:
                    fNPCMarkRate = dICON_RATE_2
                    break

            for i in range(0, m_vecNPC.size()):
                pstNPC = &m_vecNPC[i]
                pSurface: "gui.CSurface" = None

                if not pstNPC.bShow:
                    continue

                if pstNPC.bGetOnBus:
                    m_surMarkNPC.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRideOnBus" ) )
                else:
                    m_surMarkNPC.SetSurface( Logic_GetNPCClassIconSurface(pstNPC.ucJob, False) )

                pSurface = m_surMarkNPC.GetSurface()

                m_surMarkNPC.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fNPCMarkRate))
                m_surMarkNPC.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fNPCMarkRate))

                m_surMarkNPC.SetCenterPosition(((rtArea.left - pstNPC.v2Pos.x)/fRate), ((rtArea.top - pstNPC.v2Pos.y)/fRate))
                m_surMarkNPC.Render()

            # Quest
            pOtherParam = GetNtlSLGlobal().GetSobAvatar().GetOtherParam()
            for i in range(0, m_vecQuest.size()):
                pstQuest = &m_vecQuest[i]

                if not pstQuest.bShow:
                    continue

                if pOtherParam.IsExistNextQuest_of_NPC(pstQuest.pNPC_TBLDAT.tblidx) == False:
                    continue

                nType: "RwInt32" = None

                if pstQuest.ucQuest == EQuestMarkReward:
                    nType = 2
                elif pstQuest.ucQuest == EQuestMarkProgress:
                    nType = 1
                else:
                    nType = 0

                m_surMarkQuest[nType].SetCenterPosition(((rtArea.left - pstQuest.v2Pos.x)/fRate), ((rtArea.top - pstQuest.v2Pos.y)/fRate))
                m_surMarkQuest[nType].Render()

            # 다음 퀘스트
            for i in range(0, m_vectNextQuest.size()):
                pNextQuest = &m_vectNextQuest[i]

                if pNextQuest.bShow == False:
                    continue

                if pNextQuest.WorldID != Logic_GetActiveWorldId():
                    continue

                if NQMT_OUTSIGHT != pNextQuest.eType:
                    m_surMarkNextQuest[pNextQuest.eType].SetCenterPosition(((rtArea.left - pNextQuest.v2Pos.x)/fRate), ((rtArea.top - pNextQuest.v2Pos.y)/fRate))
                    m_surMarkNextQuest[pNextQuest.eType].Render()
                # avooo's comment : Outwardly pointing icons are drawn in the OnPaint () function.

            # 체크 포인트
            for i in range(0, m_vecCheckPoint.size()):
                pCheckPoint = &m_vecCheckPoint[i]

                if pCheckPoint.bShow == False:
                    continue

                if pCheckPoint.eType == MMP_INSIGHT:
                    m_surMarkCheckPoint[MMP_INSIGHT].SetCenterPosition(((rtArea.left - pCheckPoint.v2Pos.x)/fRate), ((rtArea.top - pCheckPoint.v2Pos.y)/fRate))
                    m_surMarkCheckPoint[MMP_INSIGHT].Render()
                # avooo's comment : Outwardly pointing icons are drawn in the OnPaint () function.

            # 파티맴버
            if not m_tSCRAMBLE_VISIBLE.bScramble:
                for i in range(0, m_vecPartyMember.size()):
                    pPartyMember = &m_vecPartyMember[i]

                    if pPartyMember.bShow == False:
                        continue

                    if pPartyMember.eType == MMP_INSIGHT:
                        m_surMarkPartyMember[MMP_INSIGHT].SetCenterPosition(((rtArea.left - pPartyMember.v2Pos.x)/fRate), ((rtArea.top - pPartyMember.v2Pos.y)/fRate))
                        m_surMarkPartyMember[MMP_INSIGHT].Render()
                    # avooo's comment : Outwardly pointing icons are drawn in the OnPaint () function.

            # Battle dragonballs (dragonball scramble)
            for i in range(0, m_vecDBScrambleBall.size()):
                pBall = &m_vecDBScrambleBall[i]

                m_surMarkDBScrambleBall.SetCenterPosition(((rtArea.left - pBall.v2Pos.x)/fRate), ((rtArea.top - pBall.v2Pos.y)/fRate))
                m_surMarkDBScrambleBall.Render()

            # (Pia Division) People who fight in separate teams
            it_CampPeople = m_listCampPeople.begin()
            while True:  # was: for(; it_CampPeople != m_listCampPeople.end() ; ++it_CampPeople)  TODO(snake): figure out what this loop does
                rCAMP_PEOPLE = *it_CampPeople

                m_surCamp[rCAMP_PEOPLE.ePeopleType].SetCenterPosition(((rtArea.left - rCAMP_PEOPLE.v2Pos.x)/fRate), ((rtArea.top - rCAMP_PEOPLE.v2Pos.y)/fRate))
                m_surCamp[rCAMP_PEOPLE.ePeopleType].Render()

            # Shared target
            for i in range(0, NTL_MAX_SHARETARGET_COUNT):
                if not m_aCommonTarget[i].bShow:
                    continue

                m_surMarkCommonTarget[i].SetCenterPosition(((rtArea.left - m_aCommonTarget[i].v2Pos.x)/fRate), ((rtArea.top - m_aCommonTarget[i].v2Pos.y)/fRate))
                m_surMarkCommonTarget[i].Render()

        m_MapItem.EndMakeTexture()

def TransWorldToMapAxis(self, v2Avatar, v2d, fRate, V2PosResult) -> "VOID":
    V2PosResult.x = MINIMAP_CENTER_X - (v2d.x - v2Avatar.x)*fRate
    V2PosResult.y = MINIMAP_CENTER_Y - (v2d.y - v2Avatar.y)*fRate

def NextMapStyle(self) -> "VOID":
    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if pWorldConcept:
        if pWorldConcept.GetConceptType() == WORLD_PLAY_RANK_BATTLE:
            return

        if pWorldConcept.GetConceptType() == WORLD_PLAY_TUTORIAL:
            pTutorialConcept = CNtlWorldConceptTutorial( pWorldConcept )
            if pTutorialConcept.IsDisableMinimap():
                return


    byMapMode = GetMapStyle()

    byMapMode += 1

    if byMapMode == MS_NONE:
        byMapMode = MS_NORMAL

    if byMapMode == MS_MINIMAM:
        Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CLICK)

    ChangeMapStyle(byMapMode)

#//////////////////////////////////////////////////////////////////////////////
# Event function

def ChangeMapStyle(self, byStyle) -> "VOID":
    m_byMapStyle = byStyle

    match m_byMapStyle:
        case MS_NORMAL:
            rect = m_pThis.GetScreenRect()
            rect.SetRectWH( rect.left, rect.top, rect.GetWidth(), MINIMAP_BAR_HEIGHT + MINIMAP_BACK_HEIGHT )

            m_pMapShowBtn.Show( False )
            m_pMapHideBtn.Show( True )
            m_pExpansionBtn.Show( True )
            m_pReductionBtn.Show( True )

            SetPosition( rect )

            bPlaySound = True

            GetDialogManager().OpenDialog(DIALOG_MINIMAP, INVALID_SERIAL_ID, bPlaySound)

            break
        case MS_MINIMAM:
            rect = m_pThis.GetScreenRect()
            rect.SetRectWH( rect.left, rect.top, rect.GetWidth(), MINIMAP_BAR_HEIGHT )

            m_pMapShowBtn.Show( True )
            m_pMapHideBtn.Show( False )
            m_pExpansionBtn.Show( False )
            m_pReductionBtn.Show( False )

            SetPosition( rect )

            CheckInfoWindow()

            break
        case MS_HIDE:
            GetDialogManager().CloseDialog(DIALOG_MINIMAP)

            break
        case _:
            DBO_FAIL("Wrong map style : " << m_byMapStyle)
            break

def GetMapStyle(self) -> "RwUInt8":
    return m_byMapStyle

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_RANK_BATTLE)
        if pWorldConcept:
            if pWorldConcept.GetState() == WORLD_STATE_ENTER or pWorldConcept.GetState() == WORLD_STATE_IDLE:
                return -1

        pWorldConcept = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_T_BUDOKAI)
        if pWorldConcept:
            if pWorldConcept.GetState() == WORLD_STATE_ENTER or pWorldConcept.GetState() == WORLD_STATE_IDLE:
                return -1

        UpdateRegionTitle()
        Show( True )
    else:
        Show( False )

        CheckInfoWindow()

    return 1

def ZooninMiniMap(self) -> "VOID":
    if m_byCurScale == (dMINIMAPSCALE_COUNT - 1) or m_byCurScale >= dMINIMAPSCALE_COUNT:
        return

    m_byCurScale += 1
    m_MapItem.SetScale(m_fMiniMapScaleLevels[m_byCurScale])

    AdjustIconSize()

def ZoomoutMiniMap(self) -> "VOID":
    if m_byCurScale == 0:
        return

    m_byCurScale -= 1
    m_MapItem.SetScale(m_fMiniMapScaleLevels[m_byCurScale])

    AdjustIconSize()

def AdjustIconSize(self) -> "VOID":
    pSurface: "gui.CSurface" = None
    rtScreen = m_pThis.GetScreenRect()
    fRate = 1.0

    match m_byCurScale:
        case 0:
            fRate = dICON_RATE_0
        break
        case 1:
            fRate = dICON_RATE_1
        break
        case 2:
            fRate = dICON_RATE_2
        break

    pSurface = m_surMarkAvatar.GetSurface()
    m_surMarkAvatar.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) / fRate))
    m_surMarkAvatar.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) / fRate))
    m_surMarkAvatar.SetCenterPosition(rtScreen.left + MINIMAP_CENTER_X, rtScreen.top + MINIMAP_CENTER_Y)

    pSurface = m_surMarkMob[0].GetSurface()
    for i in range(0, NUM_MMT):
        fNewRate = (i == MMT_HAVE_DRAGONBALL) ? fRate * 2. : fRate

        # tw: the quest mark keeps its own (16x16) size, shrunk to the 6x6 mob dot it can not be seen
        pMarkSurface = (i == MMT_HAVE_QUEST) ? m_surMarkMob[i].GetSurface() : pSurface

        m_surMarkMob[i].SetWidth(((pMarkSurface.m_Original.rtRect.right - pMarkSurface.m_Original.rtRect.left) * fNewRate))
        m_surMarkMob[i].SetHeight(((pMarkSurface.m_Original.rtRect.bottom - pMarkSurface.m_Original.rtRect.top) * fNewRate))

    pSurface = m_surMarkQuest[0].GetSurface()
    for i in range(0, NUM_QMT):
        m_surMarkQuest[i].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
        m_surMarkQuest[i].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surMarkNextQuest[NQMT_INSIGHT].GetSurface()
    m_surMarkNextQuest[NQMT_INSIGHT].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surMarkNextQuest[NQMT_INSIGHT].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surMarkNextQuest[NQMT_INSIGHT_POSITION].GetSurface()
    m_surMarkNextQuest[NQMT_INSIGHT_POSITION].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surMarkNextQuest[NQMT_INSIGHT_POSITION].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surMarkCheckPoint[MMP_INSIGHT].GetSurface()
    m_surMarkCheckPoint[MMP_INSIGHT].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surMarkCheckPoint[MMP_INSIGHT].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surHiddenObject.GetSurface()
    m_surHiddenObject.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surHiddenObject.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surPopoStone.GetSurface()
    m_surPopoStone.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surPopoStone.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surPopoStoneActive.GetSurface()
    m_surPopoStoneActive.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surPopoStoneActive.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surMarkPartyMember[MMP_INSIGHT].GetSurface()
    m_surMarkPartyMember[MMP_INSIGHT].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
    m_surMarkPartyMember[MMP_INSIGHT].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    # the world map icon is a bit large for the minimap
    pSurface = m_surMarkDBScrambleBall.GetSurface()
    m_surMarkDBScrambleBall.SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate * 0.8))
    m_surMarkDBScrambleBall.SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate * 0.8))

    pSurface = m_surMarkCommonTarget[0].GetSurface()
    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        m_surMarkCommonTarget[i].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
        m_surMarkCommonTarget[i].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

    pSurface = m_surMarkDojoSeal[0].GetSurface()
    for i in range(0, NUM_DBO_TEAM):
        m_surMarkDojoSeal[i].SetWidth(((pSurface.m_Original.rtRect.right - pSurface.m_Original.rtRect.left) * fRate))
        m_surMarkDojoSeal[i].SetHeight(((pSurface.m_Original.rtRect.bottom - pSurface.m_Original.rtRect.top) * fRate))

def SetCommonTargetInfo(self, iCommonTargetIndex, v2Pos, v2Icon) -> "VOID":
    m_aCommonTarget[iCommonTargetIndex].bShow = True
    m_aCommonTarget[iCommonTargetIndex].v2Pos = v2Pos
    m_aCommonTarget[iCommonTargetIndex].v2Icon = v2Icon

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_MINIMAP and GetInfoWndManager().GetRequestGui() == DIALOG_MINIMAP:
        GetInfoWndManager().ShowInfoWindow( False )

def GetAngle(self, v2Dir, pv3OutSqrtDir=None */) -> "RwReal":
    v2North = [0., 1.]
    v2Temp = v2Dir
    fSQRT = sqrt(v2Temp.x*v2Temp.x + v2Temp.y*v2Temp.y)

    v2Temp.x /= fSQRT
    v2Temp.y /= fSQRT

    if pv3OutSqrtDir:
        *pv3OutSqrtDir = v2Temp

    fTheta = acos( RwV2dDotProduct( v2North, v2Temp ) )

    if v2Temp.x >= 0.0:
        return NTL_RAD2DEG( fTheta )

    return NTL_RAD2DEG( -fTheta )

#//////////////////////////////////////////////////////////////////////////////
# Callback function

def OnClicked_MapShowButton(self, pComponent) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TUTORIAL):
        return

    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MINIMAP ):
        return

    ChangeMapStyle(MS_NORMAL)

def OnClicked_MapHideButton(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MINIMAP ):
        return

    ChangeMapStyle(MS_MINIMAM)

def OnClicked_WorldMap(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MINIMAP ):
        return

    GetDialogManager().OpenDialog(DIALOG_WORLDMAP)

def OnClicked_Expansion(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MINIMAP ):
        return

    ZooninMiniMap()

def OnClicked_Reduction(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_MINIMAP ):
        return

    ZoomoutMiniMap()

def OnPaint(self, arg1) -> "VOID":
    if MS_NORMAL == m_byMapStyle:
        rtScreen = m_pThis.GetScreenRect()
        i = 0
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            return

        m_MapItem.Render()

        # 다음 퀘스트
        for i in range(0, m_vectNextQuest.size()):
            pNextQuest = &m_vectNextQuest[i]

            if pNextQuest.bShow == False:
                continue

            if pNextQuest.WorldID != Logic_GetActiveWorldId():
                continue

            if pNextQuest.eType == NQMT_OUTSIGHT:
                m_surMarkNextQuest[NQMT_OUTSIGHT].SetCenterPosition(rtScreen.left + MINIMAP_CENTER_X, rtScreen.top + MINIMAP_CENTER_Y)
                m_surMarkNextQuest[NQMT_OUTSIGHT].SetZRot(pNextQuest.fAngle)
                m_surMarkNextQuest[NQMT_OUTSIGHT].Render()

            # avooo's commnet :The inner icon is drawn in UpdateBeforeCamera ()

        # Checkpoint
        for i in range(0, m_vecCheckPoint.size()):
            pCheckPoint = &m_vecCheckPoint[i]

            if pCheckPoint.bShow == False:
                continue

            if pCheckPoint.eType == MMP_OUTSIGHT:
                m_surMarkCheckPoint[MMP_OUTSIGHT].SetCenterPosition(rtScreen.left + MINIMAP_CENTER_X, rtScreen.top + MINIMAP_CENTER_Y)
                m_surMarkCheckPoint[MMP_OUTSIGHT].SetZRot(pCheckPoint.fAngle)
                m_surMarkCheckPoint[MMP_OUTSIGHT].Render()

            # avooo's commnet : The inner icon is drawn in UpdateBeforeCamera ()

        # 파티원
        if not m_tSCRAMBLE_VISIBLE.bScramble:
            for i in range(0, m_vecPartyMember.size()):
                partyMember = &m_vecPartyMember[i]

                if partyMember.bShow == False:
                    continue

                if partyMember.eType == MMP_OUTSIGHT:
                    m_surMarkPartyMember[MMP_OUTSIGHT].SetCenterPosition(rtScreen.left + MINIMAP_CENTER_X, rtScreen.top + MINIMAP_CENTER_Y)
                    m_surMarkPartyMember[MMP_OUTSIGHT].SetZRot(partyMember.fAngle)
                    m_surMarkPartyMember[MMP_OUTSIGHT].Render()

                # avooo's commnet : The inner icon is drawn in UpdateBeforeCamera ()


        if m_hBus_with_Avatar == INVALID_SERIAL_ID:
            m_surMarkAvatar.Render()

        m_surBack.Render()

    m_surFrame.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_surBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_surFrame.SetPosition( rtScreen.left, rtScreen.top + MINIMAP_BAR_Y )

    m_surMarkAvatar.SetCenterPosition( rtScreen.left + MINIMAP_CENTER_X, rtScreen.top + MINIMAP_CENTER_Y )

    m_MapItem.SetPosition(rtScreen.left + 20, rtScreen.top + 35)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    i = 0
    RwInt32 iHalfWidth, iHalfHeight
    listMarkInfo: "MINIMAPINFO_LIST" = None
    fRate: "RwReal" = None
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    match m_byCurScale:
        case 0:
            fRate = dICON_RATE_0
            break
        case 1:
            fRate = dICON_RATE_1
            break
        case 2:
            fRate = dICON_RATE_2
            break
        case _:
            fRate = dICON_RATE_1
            break

    rtScreen = m_pThis.GetScreenRect()

    # 아바타
    if m_surMarkAvatar.PtInRect(rtScreen.left + nX, rtScreen.top + nY):
        pParty = pAvatar.GetParty()
        info: "sMINIMAPINFO" = None

        if pParty.IsHaveGroup():
            info.iType = MMIT_PARTY
        else:
            info.iType = MMIT_NPC

        info.wcsString = Logic_GetAvatarName()

        listMarkInfo.push_back(info)

    # 몬스터
    pMonsterTextTable = API_GetTableContainer().GetTextAllTable().GetMobTbl()

    iHalfWidth = ((m_surMarkMob[MMT_NORMAL].GetWidth() / 2. / fRate))
    iHalfHeight = ((m_surMarkMob[MMT_NORMAL].GetHeight() / 2. / fRate))

    for i in range(0, m_vecMob.size()):
        sMonster = m_vecMob[i]

        if not sMonster.bInfoWindow:
            continue

        if sMonster.v2Icon.x - iHalfWidth <= nX and nX <= sMonster.v2Icon.x + iHalfWidth and sMonster.v2Icon.y - iHalfHeight <= nY and nY <= sMonster.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_MOB

            bCanSeeName = Logic_IsValidScouterEquipped(sMonster.pMOB_TBLDAT.bShow_Name)

            if bCanSeeName:
                info.wcsString = pMonsterTextTable.GetText(sMonster.pMOB_TBLDAT.Name)
            else:
                info.wcsString = GetDisplayStringManager().GetString( "DST_STATUS_UNIDENTIFIED_NAME" )

            listMarkInfo.push_back(info)

    # NPC
    pNPCTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()

    iHalfWidth = ((m_surMarkNPC.GetWidth() / 2.))
    iHalfHeight = ((m_surMarkNPC.GetHeight() / 2.))

    for i in range(0, m_vecNPC.size()):
        sNPC = m_vecNPC[i]

        if not sNPC.bInfoWindow:
            continue

        if sNPC.v2Icon.x - iHalfWidth <= nX and nX <= sNPC.v2Icon.x + iHalfWidth and sNPC.v2Icon.y - iHalfHeight <= nY and nY <= sNPC.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_NPC
            info.wcsString = pNPCTextTable.GetText(sNPC.pNPC_TBLDAT.Name)

            wchJobName = Logic_GetNPCJobName(sNPC.ucJob)
            if wchJobName:
                info.wcsString += L" : "
                info.wcsString += wchJobName

            listMarkInfo.push_back(info)

    # 퀘스트
    iHalfWidth = ((m_surMarkQuest[0].GetWidth() / 2. / fRate))
    iHalfHeight = ((m_surMarkQuest[0].GetHeight() / 2. / fRate))

    pOtherParam = GetNtlSLGlobal().GetSobAvatar().GetOtherParam()
    for i in range(0, m_vecQuest.size()):
        sQuest = m_vecQuest[i]

        if not sQuest.bInfoWindow:
            continue

        if pOtherParam.IsExistNextQuest_of_NPC(sQuest.pNPC_TBLDAT.tblidx):
            continue

        if sQuest.v2Icon.x - iHalfWidth <= nX and nX <= sQuest.v2Icon.x + iHalfWidth and sQuest.v2Icon.y - iHalfHeight <= nY and nY <= sQuest.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_QUEST
            info.wcsString = pNPCTextTable.GetText(sQuest.pNPC_TBLDAT.Name)

            wchJobName = Logic_GetNPCJobName(sQuest.pNPC_TBLDAT.byJob)
            if wchJobName:
                info.wcsString += L" : "
                info.wcsString += wchJobName

            listMarkInfo.push_back(info)

    # 다음 진행 퀘스트
    for i in range(0, m_vectNextQuest.size()):
        nextQuest = m_vectNextQuest[i]

        if not nextQuest.bInfoWindow:
            continue

        bInIcon = False

        if NQMT_INSIGHT == nextQuest.eType or NQMT_INSIGHT_POSITION == nextQuest.eType:
            iHalfWidth = ((m_surMarkNextQuest[nextQuest.eType].GetWidth() / 2. / fRate))
            iHalfHeight = ((m_surMarkNextQuest[nextQuest.eType].GetHeight() / 2. / fRate))

            if nextQuest.v2Icon.x - iHalfWidth <= nX and nX <= nextQuest.v2Icon.x + iHalfWidth and nextQuest.v2Icon.y - iHalfHeight <= nY and nY <= nextQuest.v2Icon.y + iHalfHeight:
                bInIcon = True
        else:
            v2Mouse: "RwV2d" = None
            v2Mouse.x = nX
            v2Mouse.y = nY

            bInIcon = IsV2MoreLength(v2Mouse, nextQuest.v2OutCenter, dNEXTQUEST_ICON_RADIUS)
            bInIcon = not bInIcon

        if bInIcon:
            info: "sMINIMAPINFO" = None

            # ex) [metatag =5]재배맨 ==> 재배맨
            pwcText = wcschr(nextQuest.pwcText, L']')
            if pwcText:
                info.wcsString = pwcText + 1
            else:
                info.wcsString = nextQuest.pwcText

            if nextQuest.eTargetType == eQMI_TARGET_TYPE_NPC:
                info.iType = MMIT_QUEST

                pNPC_TBLDAT = sNPC_TBLDAT( nextQuest.pTable )

                wchJobName = Logic_GetNPCJobName(pNPC_TBLDAT.byJob)
                if wchJobName:
                    info.wcsString += L" : "
                    info.wcsString += wchJobName
            else:
                info.iType = MMIT_NEXTQUEST_POSITION

            listMarkInfo.push_back(info)

    # Checkpoint
    for i in range(0, m_vecCheckPoint.size()):
        checkPoint = m_vecCheckPoint[i]

        if checkPoint.bShow == False:
            continue

        bInIcon = False

        if checkPoint.eType == MMP_INSIGHT:
            iHalfWidth = ((m_surMarkCheckPoint[MMP_INSIGHT].GetWidth() / 2. / fRate))
            iHalfHeight = ((m_surMarkCheckPoint[MMP_INSIGHT].GetHeight() / 2. / fRate))

            if checkPoint.v2Icon.x - iHalfWidth <= nX and nX <= checkPoint.v2Icon.x + iHalfWidth and checkPoint.v2Icon.y - iHalfHeight <= nY and nY <= checkPoint.v2Icon.y + iHalfHeight:
                bInIcon = True
        else:
            v2Mouse: "RwV2d" = None
            v2Mouse.x = nX
            v2Mouse.y = nY

            bInIcon = IsV2MoreLength(v2Mouse, checkPoint.v2OutCenter, dNEXTQUEST_ICON_RADIUS)
            bInIcon = not bInIcon

        if bInIcon:
            rtScreen = m_pThis.GetScreenRect()
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_QUEST
            info.wcsString = checkPoint.wstrText

            listMarkInfo.push_back(info)

    # Trigger object
    for i in range(0, m_vecTriggerObject.size()):
        triggerObject = m_vecTriggerObject[i]

        if not triggerObject.bInfoWindow:
            continue

        iHalfWidth = m_surPopoStone.GetWidth() / 2
        iHalfHeight = m_surPopoStone.GetHeight() / 2

        if triggerObject.v2Icon.x - iHalfWidth <= nX and nX <= triggerObject.v2Icon.x + iHalfWidth and triggerObject.v2Icon.y - iHalfHeight <= nY and nY <= triggerObject.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_BIND_POS
            info.wcsString = triggerObject.wstrText

            listMarkInfo.push_back(info)

    # Hidden Object
    for i in range(0, m_vecHiddenObject.size()):
        hiddenObject = m_vecHiddenObject[i]

        if not hiddenObject.bInfoWindow:
            continue

        iHalfWidth = m_surHiddenObject.GetWidth() / 2
        iHalfHeight = m_surHiddenObject.GetHeight() / 2

        if hiddenObject.v2Icon.x - iHalfWidth <= nX and nX <= hiddenObject.v2Icon.x + iHalfWidth and hiddenObject.v2Icon.y - iHalfHeight <= nY and nY <= hiddenObject.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_BIND_POS
            info.wcsString = hiddenObject.wstrText

            listMarkInfo.push_back(info)

    if m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam or m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam:
        # 도장전 인원
        it_CampPeople = m_listCampPeople.begin()
        while True:  # was: for(; it_CampPeople != m_listCampPeople.end() ; ++it_CampPeople)  TODO(snake): figure out what this loop does
            rCAMP_PEOPLE = *it_CampPeople

            if rCAMP_PEOPLE.ePeopleType >= NUM_CAMP_PEOPLE:
                continue

            iHalfWidth = m_surCamp[rCAMP_PEOPLE.ePeopleType].GetWidth() / 2
            iHalfHeight = m_surCamp[rCAMP_PEOPLE.ePeopleType].GetHeight() / 2

            if rCAMP_PEOPLE.v2Icon.x - iHalfWidth <= nX and nX <= rCAMP_PEOPLE.v2Icon.x + iHalfWidth and rCAMP_PEOPLE.v2Icon.y - iHalfHeight <= nY and nY <= rCAMP_PEOPLE.v2Icon.y + iHalfHeight:
                info: "sMINIMAPINFO" = None

                if CAMP_PEOPLE_MY_PARTY == rCAMP_PEOPLE.ePeopleType:
                    if not m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam:
                        continue

                    info.iType = MMIT_PARTY
                elif CAMP_PEOPLE_MY_TEAM == rCAMP_PEOPLE.ePeopleType:
                    if not m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam:
                        continue

                    info.iType = MMIT_NPC
                elif CAMP_PEOPLE_EMENY_TEAM == rCAMP_PEOPLE.ePeopleType:
                    if not m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam:
                        continue

                    info.iType = CAMP_PEOPLE_EMENY_TEAM

                info.wcsString = rCAMP_PEOPLE.pwcName

                listMarkInfo.push_back(info)

    if not m_tSCRAMBLE_VISIBLE.bScramble:
        # 파티맴버
        for i in range(0, m_vecPartyMember.size()):
            partyMember = m_vecPartyMember[i]
            if not partyMember.bInfoWindow:
                continue

            bInIcon = False

            if partyMember.eType == MMP_INSIGHT:
                iHalfWidth = ((m_surMarkPartyMember[MMP_INSIGHT].GetWidth() / 2. / fRate))
                iHalfHeight = ((m_surMarkPartyMember[MMP_INSIGHT].GetHeight() / 2. / fRate))

                if partyMember.v2Icon.x - iHalfWidth <= nX and nX <= partyMember.v2Icon.x + iHalfWidth and partyMember.v2Icon.y - iHalfHeight <= nY and nY <= partyMember.v2Icon.y + iHalfHeight:
                    bInIcon = True
            else:
                v2Mouse: "RwV2d" = None
                v2Mouse.x = nX
                v2Mouse.y = nY

                bInIcon = IsV2MoreLength(v2Mouse, partyMember.v2OutCenter, dNEXTQUEST_ICON_RADIUS)
                bInIcon = not bInIcon

            m_surMarkNPC.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfRideOnBus" ) )

            if bInIcon:
                rtScreen = m_pThis.GetScreenRect()
                info: "sMINIMAPINFO" = None

                info.iType = MMIT_PARTY
                info.wcsString = partyMember.pwcName

                listMarkInfo.push_back(info)

    # Battle dragonballs (dragonball scramble)
    for i in range(0, m_vecDBScrambleBall.size()):
        ball = m_vecDBScrambleBall[i]

        iHalfWidth = ((m_surMarkDBScrambleBall.GetWidth() / 2. / fRate))
        iHalfHeight = ((m_surMarkDBScrambleBall.GetHeight() / 2. / fRate))

        if ball.v2Icon.x - iHalfWidth <= nX and nX <= ball.v2Icon.x + iHalfWidth and ball.v2Icon.y - iHalfHeight <= nY and nY <= ball.v2Icon.y + iHalfHeight:
            awcBuffer = [None] * 128  # was WCHAR[128]
            swprintf_s(awcBuffer, 128, GetDisplayStringManager().GetString("DST_DRAGONBALL_SCRAMBLE_TOOLTIP"), ball.byStar)

            info: "sMINIMAPINFO" = None

            info.iType = MMIT_MOB
            info.wcsString = awcBuffer

            listMarkInfo.push_back(info)

    # 랜드마크
    # for each( sLANKMARK* pLandMark in m_listLandMark )
    # {
    # if( !pLandMark->bShow )
    # continue;
    #
    # iHalfWidth = m_surMarkLandMark[pLandMark->eLandMarkType].GetWidth() / 2;
    # iHalfHeight = m_surMarkLandMark[pLandMark->eLandMarkType].GetHeight() / 2;
    #
    # if( pLandMark->v2Icon.x - iHalfWidth  <= nX && nX <= pLandMark->v2Icon.x + iHalfWidth && pLandMark->v2Icon.y - iHalfHeight <= nY && nY <= pLandMark->v2Icon.y + iHalfHeight )
    # {
    # sMINIMAPINFO info;
    #
    # info.iType = MMIT_LANDMARK;
    # info.wcsString = pLandMark->pwcName;
    #
    # listMarkInfo.push_back(info);
    # }
    # }

    # 공유 타겟
    for j in range(0, NTL_MAX_SHARETARGET_COUNT):
        if not m_aCommonTarget[j].bInfoWindow:
            continue

        iHalfWidth = m_surMarkCommonTarget[j].GetWidth() / 2
        iHalfHeight = m_surMarkCommonTarget[j].GetHeight() / 2

        if m_aCommonTarget[j].v2Icon.x - iHalfWidth <= nX and nX <= m_aCommonTarget[j].v2Icon.x + iHalfWidth and m_aCommonTarget[j].v2Icon.y - iHalfHeight <= nY and nY <= m_aCommonTarget[j].v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_NPC
            info.wcsString = m_aCommonTarget[j].wstrName

            listMarkInfo.push_back(info)

    # 도장 인장
    dict.iterator it_Seal = m_mapScrambleSeal.begin()
    while True:  # was: for(; it_Seal != m_mapScrambleSeal.end() ; ++it_Seal)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL = it_Seal.second

        if not pSCRAMBLE_SEAL.bInfoWindow:
            continue

        iHalfWidth = m_surMarkDojoSeal[pSCRAMBLE_SEAL.eTeamSeal].GetWidth() / 2
        iHalfHeight = m_surMarkDojoSeal[pSCRAMBLE_SEAL.eTeamSeal].GetHeight() / 2

        if pSCRAMBLE_SEAL.v2Icon.x - iHalfWidth <= nX and nX <= pSCRAMBLE_SEAL.v2Icon.x + iHalfWidth and pSCRAMBLE_SEAL.v2Icon.y - iHalfHeight <= nY and nY <= pSCRAMBLE_SEAL.v2Icon.y + iHalfHeight:
            info: "sMINIMAPINFO" = None

            info.iType = MMIT_NPC
            info.wcsString = pSCRAMBLE_SEAL.wstrName

            listMarkInfo.push_back(info)

    if listMarkInfo.size() > 0:
        rtScreen = m_pThis.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_MINIMAP, rtScreen.left + nX, rtScreen.top + nY, (VOID*)&listMarkInfo, DIALOG_MINIMAP )
    else:
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnRegionTitleMouseMove(self, nFlags, nX, nY) -> "VOID":
    if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_JUST_WTEXT:
        return


    wstrText = m_pRegionTitle.GetText()
    if wstrText.empty():
        return

    rtScreen = m_pThis.GetScreenRect()
    rtRect = m_pRegionTitle.GetPosition()


    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left + rtRect.left, rtScreen.top + rtRect.top, wstrText.c_str(), DIALOG_MINIMAP )

def OnRegionTitleMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    if m_pThis.GetParent().GetChildComponentReverseAt( pos.x, pos.y ) != m_pThis:
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    if sDelta > 0:
        ZooninMiniMap()
    else:
        ZoomoutMiniMap()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION( "CMinimapGui::HandleEvents" )

    if msg.Id == g_EventMap:
        pEvent = SDboEventMap(msg.pData)

        match pEvent.iMessage:
            case MMT_MINIMAP_ZOON_IN:
                ZooninMiniMap()
                break
            case MMT_MINIMAP_ZOON_OUT:
                ZoomoutMiniMap()
                break
            case MMT_APPEAR_HIDDEN_OBJECT:
                hiddenObject: "sHIDDEN_OBJECT" = None
                pSobTriggerObject = CNtlSobTriggerObject( GetNtlSobManager().GetSobObject(pEvent.uiValue) )
                if not pSobTriggerObject:
                    DBO_FAIL("Not exist sob object of handle : " << pEvent.uiValue)
                    break
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                v3Avatar = pAvatar.GetPosition()
                v2Avatar: "RwV2d" = None

                v2Avatar.x = v3Avatar.x
                v2Avatar.y = v3Avatar.z

                hiddenObject.hHandle = pEvent.uiValue
                hiddenObject.v2Pos.x = pSobTriggerObject.GetPosition().x
                hiddenObject.v2Pos.y = pSobTriggerObject.GetPosition().z
                TransWorldToMapAxis( v2Avatar, hiddenObject.v2Pos, m_MapItem.GetRate(), hiddenObject.v2Icon )
                hiddenObject.bShow = True
                hiddenObject.bInfoWindow = True
                hiddenObject.wstrText = GetDisplayStringManager().GetString("DST_MINIMAP_HIDDEN")

                m_vecHiddenObject.push_back(hiddenObject)
                break
            case MMT_DISAPPEAR_HIDDEN_OBJECT:
                it = m_vecHiddenObject.begin()
                while True:  # was: for(; it != m_vecHiddenObject.end() ; ++it)  TODO(snake): figure out what this loop does
                    hiddenObject = *it
                    if hiddenObject.hHandle == pEvent.uiValue:
                        m_vecHiddenObject.erase(it)
                        break
                break
            case MMT_MINIMAP_SHOW_OUR_TEAM:
                m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam = True
                break
            case MMT_MINIMAP_HIDE_OUR_TEAM:
                m_tSCRAMBLE_VISIBLE.bShowScrambleMyTeam = False
                break
            case MMT_MINIMAP_SHOW_OTHER_TEAM:
                m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam = True
                break
            case MMT_MINIMAP_HIDE_OTHER_TEAM:
                m_tSCRAMBLE_VISIBLE.bShowScrambleEnemyTeam = False
                break
    elif msg.Id == g_EventDirectionNfy:
        pEvent = SNtlEventDirectionNfy( msg.pData )

        if pEvent.bCreate:
            checkPoint: "sCHECK_POINT" = None

            checkPoint.v2Pos.x = pEvent.vLoc.x
            checkPoint.v2Pos.y = pEvent.vLoc.z

            # 체크 포인트
            checkPoint.wstrText = GetDisplayStringManager().GetString("DST_MINIMAP_CHECK_POINT")

            # 기획상 한번에 체크 포인트는 한번에 하나만....
            m_vecCheckPoint.clear()

            m_vecCheckPoint.push_back(checkPoint)
        else:
            m_vecCheckPoint.clear()

            # 차후 기획이 바뀌어 여러개의 체크 포인트가 생길 수 있을 때를 위하여 봉인...
            # std::vector<sCHECK_POINT>::iterator it = m_vecCheckPoint.begin();
            # for( ; it != m_vecCheckPoint.end() ; ++it )
            # {
            # sCHECK_POINT& checkPoint = *it;
            #
            # if( checkPoint.v2Pos.x == pEvent->vLoc.x && checkPoint.v2Pos.y == pEvent->vLoc.z )
            # {
            # m_vecCheckPoint.erase(it);
            # break;
            # }
            # }
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept == WORLD_PLAY_TUTORIAL:
            if pEvent.uiState == WORLD_STATE_EXIT:
                ChangeMapStyle(MS_NORMAL)
        elif pEvent.eWorldConcept == WORLD_PLAY_TIME_MACHINE:
            if pEvent.uiState == WORLD_STATE_EXIT:
                m_vecCheckPoint.clear()
        elif pEvent.eWorldConcept == WORLD_PLAY_T_BUDOKAI or pEvent.eWorldConcept == WORLD_PLAY_RANK_BATTLE:
            if pEvent.uiState == WORLD_STATE_ENTER:
                GetDialogManager().CloseDialog( DIALOG_MINIMAP )
        elif pEvent.eWorldConcept == WORLD_PLAY_DOJO_SCRAMBLE:
            if pEvent.uiState == WORLD_STATE_ENTER:
                m_tSCRAMBLE_VISIBLE.bScramble = True
            elif pEvent.uiState == WORLD_STATE_EXIT or pEvent.uiState == WORLD_STATE_NONE:
                m_tSCRAMBLE_VISIBLE.bScramble = False
                ClearSeal()
        elif pEvent.eWorldConcept == WORLD_PLAY_CCBD:  # hide minimap in ccbd
            if pEvent.uiState == WORLD_STATE_ENTER:
                GetDialogManager().CloseDialog(DIALOG_MINIMAP)
    elif msg.Id == g_EventDojoNotify:
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            NTL_RETURNVOID()

        # 인장 정보는 도장 쟁탈전중 생성되면 도장 쟁탈전이 끝날 때까지 삭제하지 않는다
        pEvent = SNtlEventDojo( msg.pData )

        if DOJO_EVENT_SEAL_ATTACK_BEGIN == pEvent.byDojoEvent:
            pSCRAMBLE_SEAL_NOTIFY = None
            idxSealObject = pEvent.uiParam
            bOffence = *pEvent.pExData
            pV2Loc = pEvent.pExData2

            # the minimap only warns when an enemy is taking one of our seals
            if not bOffence:
                NTL_RETURNVOID()

            dict.iterator it_SealNotify = m_mapScrambleSealNotify.find(idxSealObject)


            if it_SealNotify == m_mapScrambleSealNotify.end():
                pSCRAMBLE_SEAL_NOTIFY = NTL_NEW sSCRAMBLE_SEAL_NOTIFY
                pSCRAMBLE_SEAL_NOTIFY.pFlash = NTL_NEW gui.CFlash(m_pThis, GetNtlGuiManager().GetSurfaceManager())

                if bOffence:
                    pSCRAMBLE_SEAL_NOTIFY.pFlash.Load(dSEAL_ENEMY_FLASH_FILE)
                else:
                    pSCRAMBLE_SEAL_NOTIFY.pFlash.Load(dSEAL_MY_TEAM_FLASH_FILE)

                pSCRAMBLE_SEAL_NOTIFY.pFlash.Enable(False)
                pSCRAMBLE_SEAL_NOTIFY.pFlash.AutoRewind(True)

                rtQuest = pSCRAMBLE_SEAL_NOTIFY.pFlash.GetFrameResolution()
                pSCRAMBLE_SEAL_NOTIFY.pFlash.SetSize(rtQuest.GetWidth(), rtQuest.GetHeight())

                pSCRAMBLE_SEAL_NOTIFY.bEnable = True
                pSCRAMBLE_SEAL_NOTIFY.bOffence = bOffence
                pSCRAMBLE_SEAL_NOTIFY.v2Pos.x = pV2Loc.x
                pSCRAMBLE_SEAL_NOTIFY.v2Pos.y = pV2Loc.z
                pSCRAMBLE_SEAL_NOTIFY.fRemainTime = dSEAL_REMAIN_TIME
                pSCRAMBLE_SEAL_NOTIFY.fRestTime = dSEAL_REST_TIME

                m_mapScrambleSealNotify[idxSealObject] = pSCRAMBLE_SEAL_NOTIFY
            else:
                pSCRAMBLE_SEAL_NOTIFY = it_SealNotify.second

                if pSCRAMBLE_SEAL_NOTIFY.bEnable and B2b(pSCRAMBLE_SEAL_NOTIFY.bOffence) == bOffence:
                    if pSCRAMBLE_SEAL_NOTIFY.fRemainTime > 0. or pSCRAMBLE_SEAL_NOTIFY.fRestTime > 0.:
                        NTL_RETURNVOID()

                if bOffence:
                    pSCRAMBLE_SEAL_NOTIFY.pFlash.Load(dSEAL_ENEMY_FLASH_FILE)
                else:
                    pSCRAMBLE_SEAL_NOTIFY.pFlash.Load(dSEAL_MY_TEAM_FLASH_FILE)

                pSCRAMBLE_SEAL_NOTIFY.pFlash.PlayMovie(True)

                pSCRAMBLE_SEAL_NOTIFY.bEnable = True
                pSCRAMBLE_SEAL_NOTIFY.bOffence = bOffence
                pSCRAMBLE_SEAL_NOTIFY.v2Pos.x = pV2Loc.x
                pSCRAMBLE_SEAL_NOTIFY.v2Pos.y = pV2Loc.z
                pSCRAMBLE_SEAL_NOTIFY.fRemainTime = dSEAL_REMAIN_TIME
                pSCRAMBLE_SEAL_NOTIFY.fRestTime = dSEAL_REST_TIME
        elif DOJO_EVENT_SEAL_ATTACK_END == pEvent.byDojoEvent:
            idxSealObject = pEvent.uiParam
            dict.iterator it_SealNotify = m_mapScrambleSealNotify.find(idxSealObject)
            if it_SealNotify == m_mapScrambleSealNotify.end():
                NTL_RETURNVOID()

            pSCRAMBLE_SEAL_NOTIFY = it_SealNotify.second
            pSCRAMBLE_SEAL_NOTIFY.pFlash.Unload()
            pSCRAMBLE_SEAL_NOTIFY.bEnable = False
        elif DOJO_EVENT_SEAL_ATTACK_STATE == pEvent.byDojoEvent:
            idxObject = pEvent.uiParam
            byState = *pEvent.pExData
            v2Loc = *pEvent.pExData2

            dict.iterator it_Seal = m_mapScrambleSeal.find(idxObject)

            if it_Seal != m_mapScrambleSeal.end():
                DBO_FAIL("Already exist seal of object table index : " << idxObject)
                NTL_RETURNVOID()

            pObjectTable = API_GetTableContainer().GetObjectTable( Logic_GetActiveWorldId() )
            if pObjectTable == None:
                DBO_FAIL("Not exist obejct table of world ID : " << Logic_GetActiveWorldId())
                NTL_RETURNVOID()


            if MAX_TOBJECT_STATE_TYPE_C <= byState:
                DBO_FAIL("Invalid eTOBJECT_STATE_TYPE_C : " << byState)
                byState = TOBJECT_STATE_TYPE_C_DEFENCE_TEAM


            pSCRAMBLE_SEAL = NTL_NEW sSCRAMBLE_SEAL

            pSCRAMBLE_SEAL.eTeamSeal = Logic_GetScrambleTeam(byState)
            pSCRAMBLE_SEAL.v2Pos.x = v2Loc.x
            pSCRAMBLE_SEAL.v2Pos.y = v2Loc.z
            pSCRAMBLE_SEAL.v2Icon.x = 0.
            pSCRAMBLE_SEAL.v2Icon.y = 0.
            pSCRAMBLE_SEAL.bShow = False
            pSCRAMBLE_SEAL.bInfoWindow = False


            pOBJECT_TBLDAT = sOBJECT_TBLDAT( pObjectTable.FindData(idxObject) )
            if pOBJECT_TBLDAT:
                pObjectTextTable = API_GetTableContainer().GetTextAllTable().GetObjectTbl()
                pSCRAMBLE_SEAL.wstrName = pObjectTextTable.GetText(pOBJECT_TBLDAT.dwName)
            else:
                awcBuffer = [None] * 128  # was WCHAR[128]
                swprintf_s(awcBuffer, 128, L"Not exist sOBJECT_TBLDAT of index : %d", idxObject)
                DBO_FAIL(awcBuffer)
                pSCRAMBLE_SEAL.wstrName = awcBuffer

            m_mapScrambleSeal[idxObject] = pSCRAMBLE_SEAL
        elif DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER == pEvent.byDojoEvent:
            # 인장의 상태가 변경되었음을 판단한다
            dojoTblidx = pEvent.uiParam
            idxObject = *pEvent.pExData

            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if not pAvatar:
                NTL_RETURNVOID()

            pDojo = pAvatar.GetDojo()
            pSCRAMBLE_INFO = pDojo.GetScramble()

            if pSCRAMBLE_INFO.uiScrambleDojoTableIndex != dojoTblidx:
                NTL_RETURNVOID()

            it_ScrambleSealInfo = pSCRAMBLE_INFO.mapScrambleSeal.find(idxObject)
            if it_ScrambleSealInfo == pSCRAMBLE_INFO.mapScrambleSeal.end():
                NTL_RETURNVOID()

            dict.iterator it_Seal = m_mapScrambleSeal.find(idxObject)
            if it_Seal == m_mapScrambleSeal.end():
                DBO_FAIL("Not exist seal of object table index : " << idxObject)
                NTL_RETURNVOID()

            pSCRAMBLE_SEAL_INFO = it_ScrambleSealInfo.second
            pSCRAMBLE_SEAL = it_Seal.second

            pSCRAMBLE_SEAL.eTeamSeal = Logic_GetScrambleTeam(pSCRAMBLE_SEAL_INFO.eState)
    if msg.Id == g_EventDojoStateNotify:
        pEvent = SNtlEventDojoMessage( msg.pData )

        if eDBO_DOJO_STATUS_END == pEvent.byDojoState:
            ClearSeal()

    NTL_RETURNVOID()

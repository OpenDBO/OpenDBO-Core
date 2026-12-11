# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestSearchGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestSearchGui.cpp` (398 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestSearchGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# gui
from GuiUtil import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# client
from DialogPriority import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)

dQUEST_MARK = "scouter_radar_scanpoint3.swf"

dADJUST_AREA_LEFT = 8
dADJUST_AREA_RIGHT = 8
dADJUST_AREA_TOP = 27
dADJUST_AREA_BOTTOM = 14

dSEARCH_RADIUS = 1500.
dMAP_DEFAULT_REDUCED_SCALE = 0.125

def __init__(self, pName):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, fMapScale, parentComponent) -> "RwBool":
    NTL_FUNCTION( "CQuestSearchGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\QuestSearch.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_WORLDMAP_QUEST_SEARCH)

    #set parentComponent
    m_pThis.SetParent(parentComponent, True)

    rect: "CRectangle" = None
    fReducedScale = fMapScale/dMAP_DEFAULT_REDUCED_SCALE

    # avooo's commnet : 이 부분을 테이블로 빼자. 월드별로 검색 범위를 다르게...
    if 5 == Logic_GetActiveWorldTableId():
        fReducedScale /= 3.

    # 측정시의 배경
    m_pFlashSearch = (gui.CFlash*)GetComponent("flaQuestSearch")
    m_slotMovieEnd = m_pFlashSearch.SigMovieEnd().Connect( self, CQuestSearchGui.OnMovieEnd )
    rect = m_pFlashSearch.GetFrameResolution()

    m_pFlashSearch.SetSize((rect.GetWidth() * fReducedScale), (rect.GetHeight() * fReducedScale))

    if not SetQuestInfo():
        NTL_RETURN(False)

    # sig
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CQuestSearchGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CQuestSearchGui.OnMouseLeave )

    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CQuestSearchGui::Destroy")

    m_pFlashSearch.Unload()

    it = m_mapQuestInfo.begin()
    while True:  # was: for(; it != m_mapQuestInfo.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestInfo = it.second

        if pQuestInfo.pFlash:
            pQuestInfo.pFlash.Unload()
            NTL_DELETE(pQuestInfo.pFlash)

        NTL_DELETE(pQuestInfo)

    if GetInfoWndManager().GetRequestGui() == DIALOG_UNKNOWN and GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_QUEST_SEARCH:
        GetInfoWndManager().ShowInfoWindow( False )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    m_pFlashSearch.Update(fElapsed)

    it = m_mapQuestInfo.begin()
    while True:  # was: for(; it != m_mapQuestInfo.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestInfo = it.second
        pQuestInfo.pFlash.Update(fElapsed)

def SetArea(self, rtWorldMap, fMapScale, v2MapPos, iAvatarXPos_in_Map, iAvatarYPos_in_Map) -> "VOID":
    m_iAvatarXPos = iAvatarXPos_in_Map - rtWorldMap.left
    m_iAvatarYPos = iAvatarYPos_in_Map - rtWorldMap.top

    ResetArea(rtWorldMap, fMapScale, v2MapPos)

def ResetArea(self, rtWorldMap, fMapScale, v2MapPos) -> "VOID":
    rtScreen: "CRectangle" = None

    # 플래쉬 클리핑을 위한 영역 설정
    rtScreen.left = rtWorldMap.left + dADJUST_AREA_LEFT
    rtScreen.top = rtWorldMap.top + dADJUST_AREA_TOP
    rtScreen.right = rtWorldMap.right - dADJUST_AREA_RIGHT
    rtScreen.bottom = rtWorldMap.bottom - dADJUST_AREA_BOTTOM

    SetPosition(rtScreen)

    m_pFlashSearch.SetPosition(m_iAvatarXPos - m_pFlashSearch.GetWidth()/2 - dADJUST_AREA_LEFT, m_iAvatarYPos - m_pFlashSearch.GetHeight()/2 - dADJUST_AREA_TOP)

    # 퀘스트 마크 위치 보정
    rtQuest: "CRectangle" = None
    it = m_mapQuestInfo.begin()
    while True:  # was: for(; it != m_mapQuestInfo.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestInfo = it.second

        if m_mapQuestInfo.begin() == it:
            rtQuest = pQuestInfo.pFlash.GetFrameResolution()

        if pQuestInfo.pFlash:
            rtMark: "CRectangle" = None
            iMarkX = ((v2MapPos.x - pQuestInfo.fXPos) * fMapScale) - dADJUST_AREA_LEFT
            iMarkY = ((v2MapPos.y - pQuestInfo.fZPos) * fMapScale) - dADJUST_AREA_TOP

            rtMark.SetCenterRect(iMarkX, iMarkY, rtQuest.GetWidth(), rtQuest.GetHeight())
            pQuestInfo.pFlash.SetPosition(rtMark)

def SetQuestInfo(self) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pTSCQAgency = pAvatar.GetQuestAgency()
    if not pTSCQAgency:
        return False

    v3AvatarPos = pAvatar.GetPosition()
    v2AvatarPos: "RwV2d" = None

    v2AvatarPos.x = v3AvatarPos.x
    v2AvatarPos.y = v3AvatarPos.z


    # 아바타와 일정 반경에 있는 퀘스트를 찾는다.

    pSGETQuestInfo = None

    # avooo's commnet : 이 부분을 테이블로 빼자. 월드별로 검색 범위를 다르게...
    if 5 == Logic_GetActiveWorldTableId():
        pSGETQuestInfo = pTSCQAgency.GetQuestInfoList_ForQuestSerarch(Logic_GetActiveWorldTableId(), v3AvatarPos.x, v3AvatarPos.z, dSEARCH_RADIUS/3.)
    else:
        pSGETQuestInfo = pTSCQAgency.GetQuestInfoList_ForQuestSerarch(Logic_GetActiveWorldTableId(), v3AvatarPos.x, v3AvatarPos.z, dSEARCH_RADIUS)

    if not pSGETQuestInfo:
        DBO_FAIL("Not exist quest info, world table ID : " << Logic_GetActiveWorldTableId() << "avatar pos x : " << v3AvatarPos.x << " pos y : " << v3AvatarPos.z)
        return False

    pQuestTable = API_GetTableContainer().GetQuestTextDataTable()
    pNPCTable = API_GetTableContainer().GetNpcTable()
    pNPCTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()

    # 아바타와 같은 존에 존재하는 퀘스트를 찾기 위해
    pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
    if not pWorldEntity:
        DBO_FAIL("Invalid World entity pointer")
        return False

    idxAvatarWorldZone = pWorldEntity.GetMapNameCode(v3AvatarPos)
    if idxAvatarWorldZone == 0xffffffff:
        if Logic_IsUIDevInfoVisible():
            awcBuffer = L""
            swprintf_s(awcBuffer, 256, L"Not exist map code of avatar x : %f,	y : %f", v3AvatarPos.x, v3AvatarPos.z)
            GetAlarmManager().AlarmMessage(awcBuffer)
        return False

    idxAvatarWorldZone /= 1000


    for i in range(0, pSGETQuestInfo.QuestInfoList.size()):
        pNPC_TBLDAT = sNPC_TBLDAT( pNPCTable.FindData(pSGETQuestInfo.QuestInfoList[i].uiNPCTblIdx) )
        if not pNPC_TBLDAT:
            DBO_FAIL("Not exist NPC table of index " << pSGETQuestInfo.QuestInfoList[i].uiNPCTblIdx)
            return False

        it = m_mapQuestInfo.find(pNPC_TBLDAT.Name)
        if it == m_mapQuestInfo.end():
            # quest search에 아직 저장되지 않은 퀘스트를 가지고 있는 NPC이다

            v2QuestPos: "RwV2d" = None

            v2QuestPos.x = pSGETQuestInfo.QuestInfoList[i].fXPos
            v2QuestPos.y = pSGETQuestInfo.QuestInfoList[i].fZPos


            # 아바타와 같은 존에 존재하는 퀘스트를 찾기 위해
            if False == IsSameZoneWithAvatar(idxAvatarWorldZone, v2QuestPos.x, v2QuestPos.y):
                continue


            pQuestInfo = NTL_NEW sQuestInfo()
            m_mapQuestInfo[ pNPC_TBLDAT.Name ] = pQuestInfo

            pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTable.FindData(pSGETQuestInfo.QuestInfoList[i].dwQuestTitle) )
            if not pQUEST_TEXT_DATA_TBLDAT:
                awcBuffer = [None] * 256  # was WCHAR[256]
                swprintf_s(awcBuffer, 256, L"CQuestSearchGui::SetQuestInfo, Not exist Quest text data table of index : %u", pSGETQuestInfo.QuestInfoList[i].dwQuestTitle)
                pQuestInfo.listQuestTitle.push_back(awcBuffer)
            else:
                pQuestInfo.listQuestTitle.push_back( gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size()) )

            pQuestInfo.wstrNPCName = pNPCTextTable.GetText(pNPC_TBLDAT.Name)
            pQuestInfo.fXPos = pSGETQuestInfo.QuestInfoList[i].fXPos
            pQuestInfo.fZPos = pSGETQuestInfo.QuestInfoList[i].fZPos
            pQuestInfo.pFlash = NTL_NEW gui.CFlash(m_pThis, GetNtlGuiManager().GetSurfaceManager())
            pQuestInfo.pFlash.Enable(False)
            pQuestInfo.pFlash.Load(dQUEST_MARK)
            pQuestInfo.pFlash.Show(False)
        else:
            # quest search에 저장된 퀘스트를 가지고 있는 NPC이다

            pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTable.FindData(pSGETQuestInfo.QuestInfoList[i].dwQuestTitle) )
            if not pQUEST_TEXT_DATA_TBLDAT:
                DBO_FAIL("Not exist Quest text data table of index " << pSGETQuestInfo.QuestInfoList[i].dwQuestTitle)
                continue

            pQuestInfo = it.second

            pQuestInfo.listQuestTitle.push_back( gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size()) )


    if m_mapQuestInfo.size() == 0:
        GetAlarmManager().AlarmMessage("DST_SCOUTER_QUEST_SEARCH_NOT_QUEST")

    # 퀘스트 이벤트
    CNtlSLEventGenerator.TSSearchQuest()

    return True

def IsSameZoneWithAvatar(self, uiAvatarMapCode, fXPos, fZPos) -> "RwBool":
    v3Pos: "RwV3d" = None
    pWorldEntity = CNtlPLVisualManager( GetSceneManager() ).GetWorld()
    if not pWorldEntity:
        DBO_FAIL("Invalid World entity pointer")
        return False


    v3Pos.x = fXPos
    v3Pos.y = 0.
    v3Pos.z = fZPos

    idxAreaInfoIndex = pWorldEntity.GetMapNameCode(v3Pos)

    if idxAreaInfoIndex == 0xffffffff:
        return False

    idxAreaInfoIndex /= 1000

    if idxAreaInfoIndex == uiAvatarMapCode:
        return True

    return False

def OnMovieEnd(self, pComponent) -> "VOID":
    it = m_mapQuestInfo.begin()
    while True:  # was: for(; it != m_mapQuestInfo.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestInfo = it.second
        pQuestInfo.pFlash.PlayMovie(True)
        pQuestInfo.pFlash.Show(True)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    listMarkInfo: "QUEST_SEARCH_LIST" = None

    CRectangle rtRect, rtInfo
    it = m_mapQuestInfo.begin()
    while True:  # was: for(; it != m_mapQuestInfo.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestInfo = it.second

        if False == pQuestInfo.pFlash.IsVisible():
            continue

        rtRect = pQuestInfo.pFlash.GetPosition()
        if rtRect.PtInRect(nX, nY):
            info: "sQUEST_SEARCH_INFO" = None

            rtInfo = rtRect

            info.pwstrNPCName = &(pQuestInfo.wstrNPCName)
            info.pListQuestTitle = &(pQuestInfo.listQuestTitle)

            listMarkInfo.push_back(info)

    if listMarkInfo.size() > 0:
        rtScreen = m_pThis.GetScreenRect()
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_QUEST_SEARCH, rtScreen.left + rtInfo.left, rtScreen.top + rtInfo.top, (VOID*)&listMarkInfo, DIALOG_UNKNOWN )
    else:
        GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

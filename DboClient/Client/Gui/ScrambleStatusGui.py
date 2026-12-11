# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScrambleStatusGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ScrambleStatusGui.cpp` (1018 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ScrambleStatusGui import *  # noqa: F403 (it is fine)


# shared
from DojoTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlLuaState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)

# client
from SideDialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from ScrambleBalloonHelper import *  # noqa: F403 (it is fine)

dEMBLEM_SIZE = (45)

dWINNER_SCALE_MARK_POS_X = (28)
dWINNER_SCALE_MARK_POS_Y = (152)
dWINNER_SCALE_MARK_WIDTH = (110)

dWINNER_MAX_POINT = (100)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_eInfoWindowType(INVALID_INFO_WINDOW_TYPE)
,m_hBGMSound(INVALID_SOUND_HANDLE)
,m_pScrambleBalloonHelper(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CScrambleStatusGui::Create" )

    if not CNtlPLGui.Create("gui\\ScrambleStatus.rsr", "gui\\ScrambleStatus.srf", "gui\\ScrambleStatus.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pMinimizeButton = (gui.CButton*)GetComponent( "btnMinimize" )
    m_slotMinimizeButton = m_pMinimizeButton.SigClicked().Connect(self, CScrambleStatusGui.OnClicked_MinimizeButton)

    m_pJoinButton = (gui.CButton*)GetComponent( "btnJoin" )
    m_slotJoinButton = m_pJoinButton.SigClicked().Connect(self, CScrambleStatusGui.OnClicked_JoinButton)

    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pEnemyTeam_GuildName = (gui.CStaticBox*)GetComponent( "stbEnemyTeam_GuildName" )
    m_pEnemyTeam_PeopleCount= (gui.CStaticBox*)GetComponent( "stbEnemyTeamPeopleCount" )
    m_pEnemyTeam_SealCount = (gui.CStaticBox*)GetComponent( "stbEnemyTeamSealCount" )
    m_pEnemyTeam_Point = (gui.CStaticBox*)GetComponent( "stbEnemyTeamPoint" )
    m_pMyTeam_GuildName = (gui.CStaticBox*)GetComponent( "stbMyTeam_GuildName" )
    m_pMyTeam_PeopleCount = (gui.CStaticBox*)GetComponent( "stbMyTeamPeopleCount" )
    m_pMyTeam_SealCount = (gui.CStaticBox*)GetComponent( "stbMyTeamSealCount" )
    m_pMyTeam_Point = (gui.CStaticBox*)GetComponent( "stbMyTeamPoint" )
    m_pTimer = (gui.CStaticBox*)GetComponent( "stbTimer" )

    m_pEnemyTeam_PeoplePanel= (gui.CPanel*)GetComponent( "pnlEnemyTeamPeopleCount" )
    m_pEnemyTeam_SealPanel = (gui.CPanel*)GetComponent( "pnlEnemyTeamSealCount" )
    m_pStatus_Seal[0] = (gui.CPanel*)GetComponent( "pnlOwnerSeal_0" )
    m_pStatus_Seal[1] = (gui.CPanel*)GetComponent( "pnlOwnerSeal_1" )
    m_pStatus_Seal[2] = (gui.CPanel*)GetComponent( "pnlOwnerSeal_2" )
    m_pStatus_Seal[3] = (gui.CPanel*)GetComponent( "pnlOwnerSeal_3" )
    m_pStatus_Seal[4] = (gui.CPanel*)GetComponent( "pnlOwnerSeal_4" )
    m_pMyTeam_PeoplePanel = (gui.CPanel*)GetComponent( "pnlMyTeamPeopleCount" )
    m_pMyTeam_SealPanel = (gui.CPanel*)GetComponent( "pnlMyTeamSealCount" )

    m_pEnemyTeam_PointGause = (gui.CProgressBar*)GetComponent( "pgbEnemyTeamPointGause" )
    m_pMyTeam_PointGause = (gui.CProgressBar*)GetComponent( "pgbMyTeamPointGause" )

    m_pEnemyTeamEmblem = NTL_NEW CRwTextureGui
    m_pEnemyTeamEmblem .SetSize(dEMBLEM_SIZE, dEMBLEM_SIZE)

    m_pMyTeamEmblem = NTL_NEW CRwTextureGui
    m_pMyTeamEmblem .SetSize(dEMBLEM_SIZE, dEMBLEM_SIZE)

    m_srfEnemyTeam_Background .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfEnemyTeamBackground" ))
    m_srfMyTeam_Background .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfMyTeamBackground" ))
    m_srfStatus_Background .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfStatusBackground" ))
    m_srfStatus_Background .SetPositionfromParent(6, 127)

    m_srfEnemyTeam_GauseBack .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfEnemyTeamPointGauseBack" ))
    m_srfEnemyTeam_NoEmblem .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfNoEmblem" ))

    m_srfMyTeam_GauseBack .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfMyTeamPointGauseBack" ))
    m_srfMyTeam_NoEmblem .SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfNoEmblem" ))



    # default value
    m_pDialogName .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_pEnemyTeam_GuildName .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_pMyTeam_GuildName .CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_pEnemyTeam_Point .CreateFontStd(DEFAULT_FONT, 120, DEFAULT_FONT_ATTR)
    m_pMyTeam_Point .CreateFontStd(DEFAULT_FONT, 120, DEFAULT_FONT_ATTR)

    m_pDialogName .SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_TITLE") )

    wstr: "str" = None

    wstr = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_GUILD_MEMBER_COUNT")
    m_pEnemyTeam_PeoplePanel .SetToolTip(wstr)

    wstr = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_OWNER_SEAL_COUNT")
    m_pEnemyTeam_SealPanel .SetToolTip(wstr)

    wstr = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_GUILD_MEMBER_COUNT")
    m_pMyTeam_PeoplePanel .SetToolTip(wstr)

    wstr = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_OWNER_SEAL_COUNT")
    m_pMyTeam_SealPanel .SetToolTip(wstr)

    m_pJoinButton .SetText( GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_ENTER") )

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        NTL_RETURN(False)

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()
    if not pSCRAMBLE_INFO:
        DBO_FAIL("Not exist scmrable info")
        NTL_RETURN(False)

    pDOJO_TBLDAT = sDOJO_TBLDAT( API_GetTableContainer().GetDojoTable().FindData(pSCRAMBLE_INFO.uiScrambleDojoTableIndex) )
    if not pDOJO_TBLDAT:
        DBO_FAIL("Not exist dojo table of index : " << pSCRAMBLE_INFO.uiScrambleDojoTableIndex)
        NTL_RETURN(False)

    m_pEnemyTeam_PointGause .SetRange(0, pDOJO_TBLDAT.dwChargePointGoal)
    m_pMyTeam_PointGause .SetRange(0, pDOJO_TBLDAT.dwChargePointGoal)

    InitEmblem()
    CheckTeleportButton()
    SetScrambleBGM(pSCRAMBLE_INFO.eDojoState)


    m_pScrambleBalloonHelper = NTL_NEW ScrambleBalloonHelper
    if not m_pScrambleBalloonHelper.Create():
        NTL_RETURN(False)


    # 컴포넌트를 배치
    SetComponent_of_Team()
    OnMove(0, 0)

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CScrambleStatusGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CScrambleStatusGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CScrambleStatusGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CScrambleStatusGui.OnPaint )

    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventChangeWorldConceptState)
    LinkMsg(g_EventTeleportConfirmRes)
    LinkMsg(g_EventEndterWorld)
    LinkMsg(g_EventDojoStateNotify)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CScrambleStatusGui::Destroy")

    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_STOP_SCRAMBLE_READY_BGM)
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_SCRAMBLE_START_BGM)

    if INVALID_SOUND_HANDLE != m_hBGMSound:
        GetSoundManager().Stop(m_hBGMSound)

    if m_pScrambleBalloonHelper:
        m_pScrambleBalloonHelper.Destroy()
        NTL_DELETE(m_pScrambleBalloonHelper)

    if m_pEnemyTeamEmblem:
        if False == m_pEnemyTeamEmblem.IsSelfCreatedTexture() and m_pEnemyTeamEmblem.GetTexture():
            GetEmblemMaker().DestoyEmblem( m_pEnemyTeamEmblem.GetTexture() )

        NTL_DELETE(m_pEnemyTeamEmblem)

    if m_pMyTeamEmblem:
        if False == m_pMyTeamEmblem.IsSelfCreatedTexture() and m_pMyTeamEmblem.GetTexture():
            GetEmblemMaker().DestoyEmblem( m_pMyTeamEmblem.GetTexture() )

        NTL_DELETE(m_pMyTeamEmblem)

    GetNtlGuiManager().RemoveUpdateFunc( self )


    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventTeleportConfirmRes)
    UnLinkMsg(g_EventEndterWorld)
    UnLinkMsg(g_EventDojoStateNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    if m_pScrambleBalloonHelper:
        m_pScrambleBalloonHelper.Update(fElapsed)


    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        NTL_RETURNVOID()

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()
    if not pSCRAMBLE_INFO:
        NTL_RETURNVOID()


    if eDBO_DOJO_STATUS_START == pSCRAMBLE_INFO.eDojoState:
        uiLeftTime = pSCRAMBLE_INFO.fLeftTime
        uiSecond = uiLeftTime % 60
        uiMinute = (uiLeftTime - uiSecond) / 60

        if 99 < uiMinute:
            uiMinute = 99

        m_pTimer.Format(L"%02d:%02d", uiMinute, uiSecond)

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == SDIALOG_SCRAMBLE_STATUS:
        m_eInfoWindowType = INVALID_INFO_WINDOW_TYPE
        GetInfoWndManager().ShowInfoWindow( False )

def SetComponent_of_Team(self) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        NTL_RETURNVOID()

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()
    if not pSCRAMBLE_INFO:
        NTL_RETURNVOID()


    if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
        pOFFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
        if pOFFENCE_SCRAMBLE_TEAM:
            m_pMyTeam_GuildName.SetText(pOFFENCE_SCRAMBLE_TEAM.awcGuildName)

        pDEFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
        if pDEFENCE_SCRAMBLE_TEAM:
            m_pEnemyTeam_GuildName.SetText(pDEFENCE_SCRAMBLE_TEAM.awcGuildName)
    else:
        pOFFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
        if pOFFENCE_SCRAMBLE_TEAM:
            m_pEnemyTeam_GuildName.SetText(pOFFENCE_SCRAMBLE_TEAM.awcGuildName)

        pDEFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
        if pDEFENCE_SCRAMBLE_TEAM:
            m_pMyTeam_GuildName.SetText(pDEFENCE_SCRAMBLE_TEAM.awcGuildName)


    # 실제 월드에서 공격팀이 북쪽에 위치한다. GUI도 공격팀의 컴포넌트를 위에 위치한다.
    if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
        # 우리팀
        m_pMyTeamEmblem .SetPositionfromParent(8, 34)
        m_pMyTeam_GuildName .SetPosition(59, 49)
        m_pMyTeam_PeoplePanel .SetPosition(9, 81)
        m_pMyTeam_SealPanel .SetPosition(9, 102)
        m_pMyTeam_PeopleCount .SetPosition(35, 82)
        m_pMyTeam_SealCount .SetPosition(35, 100)
        m_pMyTeam_PointGause .SetPosition(58, 108)
        m_pMyTeam_Point .SetPosition(88, 75)

        m_srfEnemyTeam_Background .SetPositionfromParent(4, 31)
        m_srfMyTeam_GauseBack .SetPositionfromParent(58, 108)
        m_srfMyTeam_NoEmblem .SetPositionfromParent(9, 35)

        # 상대팀
        m_pEnemyTeamEmblem .SetPositionfromParent(8, 204)
        m_pEnemyTeam_GuildName .SetPosition(59, 221)
        m_pEnemyTeam_PeoplePanel .SetPosition(9, 251)
        m_pEnemyTeam_SealPanel .SetPosition(9, 272)
        m_pEnemyTeam_PeopleCount .SetPosition(35, 250)
        m_pEnemyTeam_SealCount .SetPosition(35, 270)
        m_pEnemyTeam_PointGause .SetPosition(58, 278)
        m_pEnemyTeam_Point .SetPosition(88, 245)

        m_srfMyTeam_Background .SetPositionfromParent(4, 201)
        m_srfEnemyTeam_GauseBack .SetPositionfromParent(58, 278)
        m_srfEnemyTeam_NoEmblem .SetPositionfromParent(9, 205)
    else:
        # 상대팀
        m_pEnemyTeamEmblem .SetPositionfromParent(8, 34)
        m_pEnemyTeam_GuildName .SetPosition(59, 49)
        m_pEnemyTeam_PeoplePanel .SetPosition(9, 81)
        m_pEnemyTeam_SealPanel .SetPosition(9, 102)
        m_pEnemyTeam_PeopleCount .SetPosition(35, 82)
        m_pEnemyTeam_SealCount .SetPosition(35, 100)
        m_pEnemyTeam_PointGause .SetPosition(58, 108)
        m_pEnemyTeam_Point .SetPosition(88, 75)

        m_srfMyTeam_Background .SetPositionfromParent(4, 31)
        m_srfEnemyTeam_GauseBack .SetPositionfromParent(58, 108)
        m_srfEnemyTeam_NoEmblem .SetPositionfromParent(9, 35)

        # 우리팀
        m_pMyTeamEmblem .SetPositionfromParent(8, 204)
        m_pMyTeam_GuildName .SetPosition(59, 221)
        m_pMyTeam_PeoplePanel .SetPosition(9, 251)
        m_pMyTeam_SealPanel .SetPosition(9, 272)
        m_pMyTeam_PeopleCount .SetPosition(35, 250)
        m_pMyTeam_SealCount .SetPosition(35, 270)
        m_pMyTeam_PointGause .SetPosition(58, 278)
        m_pMyTeam_Point .SetPosition(88, 245)

        m_srfEnemyTeam_Background .SetPositionfromParent(4, 201)
        m_srfMyTeam_GauseBack .SetPositionfromParent(58, 278)
        m_srfMyTeam_NoEmblem .SetPositionfromParent(9, 205)

def InitEmblem(self) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()
    if not pSCRAMBLE_INFO:
        return


    if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
        pOFFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
        if pOFFENCE_SCRAMBLE_TEAM:
            SetEmblem(False, pOFFENCE_SCRAMBLE_TEAM.tEmblemFactor)

        pDEFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
        if pDEFENCE_SCRAMBLE_TEAM:
            SetEmblem(True, pDEFENCE_SCRAMBLE_TEAM.tEmblemFactor)
    else:
        pOFFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
        if pOFFENCE_SCRAMBLE_TEAM:
            SetEmblem(True, pOFFENCE_SCRAMBLE_TEAM.tEmblemFactor)

        pDEFENCE_SCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
        if pDEFENCE_SCRAMBLE_TEAM:
            SetEmblem(False, pDEFENCE_SCRAMBLE_TEAM.tEmblemFactor)

def SetEmblem(self, bEnemyTeamTeam, pEmblemFactor) -> "VOID":
    if not pEmblemFactor:
        return

    if bEnemyTeamTeam:
        if not m_pEnemyTeamEmblem:
            return

        if False == m_pEnemyTeamEmblem.IsSelfCreatedTexture() and m_pEnemyTeamEmblem.GetTexture():
            GetEmblemMaker().DestoyEmblem( m_pEnemyTeamEmblem.GetTexture() )

        m_pEnemyTeamEmblem.UnsetTexture()
        m_pEnemyTeamEmblem.SetTexture( GetEmblemMaker().CreateEmblem(pEmblemFactor) )
    else:
        if not m_pMyTeamEmblem:
            return

        if False == m_pMyTeamEmblem.IsSelfCreatedTexture() and m_pMyTeamEmblem.GetTexture():
            GetEmblemMaker().DestoyEmblem( m_pMyTeamEmblem.GetTexture() )

        m_pMyTeamEmblem.UnsetTexture()
        m_pMyTeamEmblem.SetTexture( GetEmblemMaker().CreateEmblem(pEmblemFactor) )

def InitSealState(self) -> "VOID":
    # Seal(인장의 GUI 순서)
    # 1					2
    #			3
    # 4					5
    # 이 순서에 맞게 인장 오브젝트 테이블의 인덱스 순서와 배치 순서를 기획쪽과 맞추기로 했다


    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pObjectTextTable = API_GetTableContainer().GetTextAllTable().GetObjectTbl()
    pObjectTable = API_GetTableContainer().GetObjectTable( Logic_GetActiveWorldId() )
    if pObjectTable == None:
        DBO_FAIL("Not exist obejct table of world ID : " << Logic_GetActiveWorldId())


    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()


    byIndex = 0
    wstrSealName: "str" = None
    it_SrambleSeal = pSCRAMBLE_INFO.mapScrambleSeal.begin()
    while True:  # was: for(; it_SrambleSeal != pSCRAMBLE_INFO->mapScrambleSeal.end() ; ++it_SrambleSeal)  TODO(snake): figure out what this loop does
        pSCRAMBLE_SEAL_INFO = it_SrambleSeal.second
        eDBOTeam = Logic_GetScrambleTeam(pSCRAMBLE_SEAL_INFO.eState)

        # 상태 설정
        SetSealState(byIndex, eDBOTeam)

        # 툴팁 설정
        if pObjectTable:
            idxObject = it_SrambleSeal.first
            pOBJECT_TBLDAT = sOBJECT_TBLDAT( pObjectTable.FindData(idxObject) )

            if pOBJECT_TBLDAT:
                wstrSealName = pObjectTextTable.GetText(pOBJECT_TBLDAT.dwName)
                m_pStatus_Seal[byIndex].SetToolTip(wstrSealName)
            else:
                DBO_FAIL("Not exist object table of index " << idxObject)

        byIndex += 1

    # 도장 쟁탈전 대기중 연출 시작
    if eDBO_DOJO_STATUS_READY == pSCRAMBLE_INFO.eDojoState:
        pLuaState = GetLuaState()
        if pLuaState:
            pLuaState.RunString("Dojo_prestage()")
        else:
            DBO_FAIL("Not exist LuaState instance")

    SetScrambleBGM(pSCRAMBLE_INFO.eDojoState)

def SetSealState(self, byObjectIndex, eDBOTeam) -> "VOID":
    if dNUM_SEAL <= byObjectIndex:
        DBO_FAIL("Invalid seal index : " << byObjectIndex)
        return


    pSurfaceList = m_pStatus_Seal[byObjectIndex].GetSurface()
    rtRect = m_pStatus_Seal[byObjectIndex].GetPosition()

    pSurfaceList.clear()

    match eDBOTeam:
        case DBO_TEAM_MY_TEAM:
            m_pStatus_Seal[byObjectIndex].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfMyTeamSeal" ) )
            break
        case DBO_TEAM_ENEMY:
            m_pStatus_Seal[byObjectIndex].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfEnemyTeamSeal" ) )
            break
        case DBO_TEAM_NEUTRAILITY:
            m_pStatus_Seal[byObjectIndex].AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "ScrambleStatus.srf", "srfNoTeamSeal" ) )
            break
        case _:
            DBO_FAIL("Invalid DBO Team type")
            break

    m_pStatus_Seal[byObjectIndex].SetPosition(rtRect.left, rtRect.top)

def SetScrambleBGM(self, byDojoState) -> "VOID":
    if eDBO_DOJO_STATUS_READY == byDojoState:
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            return

        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_SCRAMBLE_READY_BGM)
    elif eDBO_DOJO_STATUS_START == byDojoState:
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            return

        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_SCRAMBLE_START_BGM)
    else:
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_STOP_SCRAMBLE_READY_BGM)
        CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_SCRAMBLE_START_BGM)

def CheckTeleportButton(self) -> "VOID":
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
        GetMsgBoxManager().DeleteMsgBox("DST_DOJO_SCRAMBLE_ASK_TELEPORT")
        m_pJoinButton.ClickEnable(False)
    else:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_FAIL("Not exist avatar instance")
            return

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()

        if TELEPORT_TYPE_INVALID == pSCRAMBLE_INFO.byTeleportProposalIndex:
            return

        m_pJoinButton.ClickEnable(True)

def OnClicked_MinimizeButton(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent(SDIALOG_MESSAGE_MINIMIZE, SDIALOG_SCRAMBLE_STATUS, DIALOG_SIDEDIALOG_CONTROLLER)

def OnClicked_JoinButton(self, pComponent) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()

    if TELEPORT_TYPE_INVALID == pSCRAMBLE_INFO.byTeleportProposalIndex:
        return

    GetAlarmManager().AlarmMessage("DST_DOJO_SCRAMBLE_ASK_TELEPORT")

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_srfMyTeam_Background .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfEnemyTeam_Background .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfStatus_Background .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfEnemyTeam_GauseBack .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfEnemyTeam_NoEmblem .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfMyTeam_GauseBack .SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfMyTeam_NoEmblem .SetPositionbyParent(rtScreen.left, rtScreen.top)

    if m_pEnemyTeamEmblem:
        m_pEnemyTeamEmblem .SetPositionbyParent(rtScreen.left, rtScreen.top)

    if m_pMyTeamEmblem:
        m_pMyTeamEmblem .SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    # 상대편 엠블렘
    if m_srfEnemyTeam_NoEmblem.PtInRect(rtScreen.left + nX, rtScreen.top + nY):
        if INFO_WINDOW_TYPE_DOJO_NAME_IN_UPPER_EMBLEM != m_eInfoWindowType:
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pAvatar:
                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if pSCRAMBLE_INFO:
                    pSCRAMBLE_TEAM = None

                    if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
                        pSCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)
                    else:
                        pSCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)

                    if pSCRAMBLE_TEAM:
                        rtEmblem: "CRectangle" = None
                        m_srfEnemyTeam_NoEmblem.GetRect(rtEmblem)
                        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtEmblem.left, rtEmblem.top, pSCRAMBLE_TEAM.awcGuildName, SDIALOG_SCRAMBLE_STATUS )

                        m_eInfoWindowType = INFO_WINDOW_TYPE_DOJO_NAME_IN_UPPER_EMBLEM

        return
    elif m_srfMyTeam_NoEmblem.PtInRect(rtScreen.left + nX, rtScreen.top + nY):
        if INFO_WINDOW_TYPE_DOJO_NAME_IN_LOWER_EMBLEM != m_eInfoWindowType:
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pAvatar:
                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()

                if pSCRAMBLE_INFO:
                    pSCRAMBLE_TEAM = None

                    if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
                        pSCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_OFFENCE)
                    else:
                        pSCRAMBLE_TEAM = pDojo.GetTeam(SCRAMBLE_TEAM_DEFENCE)

                    if pSCRAMBLE_TEAM:
                        rtEmblem: "CRectangle" = None
                        m_srfMyTeam_NoEmblem.GetRect(rtEmblem)
                        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, rtEmblem.left, rtEmblem.top, pSCRAMBLE_TEAM.awcGuildName, SDIALOG_SCRAMBLE_STATUS )

                        m_eInfoWindowType = INFO_WINDOW_TYPE_DOJO_NAME_IN_LOWER_EMBLEM

        return

    m_eInfoWindowType = INVALID_INFO_WINDOW_TYPE
    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    m_eInfoWindowType = INVALID_INFO_WINDOW_TYPE
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_srfEnemyTeam_Background .Render()
    m_srfEnemyTeam_GauseBack .Render()
    m_srfStatus_Background .Render()
    m_srfMyTeam_Background .Render()
    m_srfMyTeam_GauseBack .Render()


    if m_pEnemyTeamEmblem and m_pEnemyTeamEmblem.GetTexture():
        m_pEnemyTeamEmblem.Render()
    else:
        m_srfEnemyTeam_NoEmblem.Render()


    if m_pMyTeamEmblem and m_pMyTeamEmblem.GetTexture():
        m_pMyTeamEmblem.Render()
    else:
        m_srfMyTeam_NoEmblem.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CScrambleStatusGui::HandleEvents")

    if msg.Id == g_EventDojoNotify:
        pEvent = SNtlEventDojo( msg.pData )

        match pEvent.byDojoEvent:
            case DOJO_EVENT_SCRAMBLE_TELEPORT_PROPOSAL:
                # the proposal can arrive after the window was created (login or leaving the dojo during the war)
                CheckTeleportButton()
                break
            case DOJO_EVENT_SCRAMBLE_SCORE:
                awcBuffer = [None] * 64  # was WCHAR[64]
                pDOJO_SCRAMBLE_POINT = pEvent.pExData

                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    NTL_RETURNVOID()

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()
                if not pSCRAMBLE_INFO:
                    NTL_RETURNVOID()

                if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
                    # 우리 유파 정보
                    m_pMyTeam_PeopleCount .Format("%d / %d", pDOJO_SCRAMBLE_POINT.byAttCount, DBO_DOJO_SCRAMBLE_MAX_MEMBER)
                    m_pMyTeam_SealCount .SetText(pDOJO_SCRAMBLE_POINT.byAttSealCount)
                    swprintf_s(awcBuffer, 64, L"%d", pDOJO_SCRAMBLE_POINT.dwAttCharge)
                    m_pMyTeam_PointGause.SetToolTip(awcBuffer)
                    m_pMyTeam_PointGause.SetPos(pDOJO_SCRAMBLE_POINT.dwAttCharge)
                    m_pMyTeam_Point.SetText(pDOJO_SCRAMBLE_POINT.dwAttPoint)

                    # 상대 유파 정보
                    m_pEnemyTeam_PeopleCount.Format("%d / %d", pDOJO_SCRAMBLE_POINT.byDefCount, DBO_DOJO_SCRAMBLE_MAX_MEMBER)
                    m_pEnemyTeam_SealCount .SetText(pDOJO_SCRAMBLE_POINT.byDefSealCount)
                    swprintf_s(awcBuffer, 64, L"%d", pDOJO_SCRAMBLE_POINT.dwDefCharge)
                    m_pEnemyTeam_PointGause.SetToolTip(awcBuffer)
                    m_pEnemyTeam_PointGause.SetPos(pDOJO_SCRAMBLE_POINT.dwDefCharge)
                    m_pEnemyTeam_Point.SetText(pDOJO_SCRAMBLE_POINT.dwDefPoint)
                else:
                    # 상대 유파 정보
                    m_pEnemyTeam_PeopleCount .Format("%d / %d", pDOJO_SCRAMBLE_POINT.byAttCount, DBO_DOJO_SCRAMBLE_MAX_MEMBER)
                    m_pEnemyTeam_SealCount .SetText(pDOJO_SCRAMBLE_POINT.byAttSealCount)
                    swprintf_s(awcBuffer, 64, L"%d", pDOJO_SCRAMBLE_POINT.dwAttCharge)
                    m_pEnemyTeam_PointGause.SetToolTip(awcBuffer)
                    m_pEnemyTeam_PointGause.SetPos(pDOJO_SCRAMBLE_POINT.dwAttCharge)
                    m_pEnemyTeam_Point.SetText(pDOJO_SCRAMBLE_POINT.dwAttPoint)

                    # 우리 유파 정보
                    m_pMyTeam_PeopleCount.Format("%d / %d", pDOJO_SCRAMBLE_POINT.byDefCount, DBO_DOJO_SCRAMBLE_MAX_MEMBER)
                    m_pMyTeam_SealCount .SetText(pDOJO_SCRAMBLE_POINT.byDefSealCount)
                    swprintf_s(awcBuffer, 64, L"%d", pDOJO_SCRAMBLE_POINT.dwDefCharge)
                    m_pMyTeam_PointGause.SetToolTip(awcBuffer)
                    m_pMyTeam_PointGause.SetPos(pDOJO_SCRAMBLE_POINT.dwDefCharge)
                    m_pMyTeam_Point.SetText(pDOJO_SCRAMBLE_POINT.dwDefPoint)



                break
            case DOJO_EVENT_SCRAMBLE_CHANGE_SEAL_OWNER:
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


                pSCRAMBLE_SEAL_INFO = it_ScrambleSealInfo.second
                eDBOTeam = Logic_GetScrambleTeam(pSCRAMBLE_SEAL_INFO.eState)

                byIndex = 0
                it_SrambleSeal = pSCRAMBLE_INFO.mapScrambleSeal.begin()
                while True:  # was: for(; it_SrambleSeal != pSCRAMBLE_INFO->mapScrambleSeal.end() ; ++it_SrambleSeal)  TODO(snake): figure out what this loop does
                    if idxObject == it_SrambleSeal.first:
                        SetSealState(byIndex, eDBOTeam)
                        break

                    byIndex += 1

                break
    elif msg.Id == g_EventNotifyGuild:
        pEvent = SNtlEventNotifyGuild( msg.pData )

        if SLGE_CHANGE_GUILD_EMBLEM != pEvent.iMessage:
            NTL_RETURNVOID()

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            NTL_RETURNVOID()

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()
        if not pSCRAMBLE_INFO:
            NTL_RETURNVOID()

        emblemFactor: "sEmblemFactor" = None
        if False == Logic_GetEmblemFactor(emblemFactor, GetNtlSLGlobal().GetSobAvatar()):
            NTL_RETURNVOID()


        if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
            SetEmblem(False, emblemFactor)
    elif msg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_DOJO_SCRAMBLE:
            NTL_RETURNVOID()

        CheckTeleportButton()

        if WORLD_STATE_ENTER == pEvent.uiState:
            for i in range(0, dNUM_SEAL):
                m_pStatus_Seal[i].Show(True)
        elif WORLD_STATE_EXIT == pEvent.uiState or WORLD_STATE_NONE == pEvent.uiState:
            for i in range(0, dNUM_SEAL):
                m_pStatus_Seal[i].Show(False)
    elif msg.Id == g_EventTeleportConfirmRes:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_FAIL("Not exist avatar instance")
            NTL_RETURNVOID()

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()

        pResult = SDboEventTeleportConfirmRes(msg.pData)
        if pSCRAMBLE_INFO.byTeleportProposalIndex == pResult.byTeleportIndex:
            pSCRAMBLE_INFO.byTeleportProposalIndex = TELEPORT_TYPE_INVALID
    elif msg.Id == g_EventEndterWorld:
        if False == GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
            NTL_RETURNVOID()

        InitSealState()
    elif msg.Id == g_EventDojoStateNotify:
        pEvent = SNtlEventDojoMessage( msg.pData )

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            NTL_RETURNVOID()

        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()
        if not pSCRAMBLE_INFO:
            NTL_RETURNVOID()

        if pSCRAMBLE_INFO.uiScrambleDojoTableIndex != pEvent.uiDojoTableIndex:
            NTL_RETURNVOID()


        SetScrambleBGM(pEvent.byDojoState)

    NTL_RETURNVOID()

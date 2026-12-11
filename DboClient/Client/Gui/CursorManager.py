# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CursorManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CursorManager.cpp` (482 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)

# share
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlRide import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

# #ifndef GCL_HCURSOR  (preprocessor? i barely know her)
GCL_HCURSOR = (-12)
# #endif

# simulation
from NtlWorldconcept import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobDynamicObject import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)


# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from HpGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)



CURSOR_PATH = ".\\cursor\\"
PICK_FOCUS_TIME = (0.2)


def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_eCurCursor(CS_INVALID_CURSOR)
    ,m_eDesignatedCursor(CS_INVALID_CURSOR)
,m_hFocusSerialId(INVALID_SERIAL_ID)
,m_iOldXPos(0)
,m_iOldYPos(0)
    m_eCurrentRace = RACE_HUMAN
    memset( m_hMouseCursor, 0, len( m_hMouseCursor ) )
    m_bShowCursor = True
    m_bSkillSelectMode = False


def CreateInstance(self, arg1) -> "VOID":
    strPath = CURSOR_PATH
    strFilename: "str" = None

    SetHumanCursor()

    m_hMouseCursor[CS_MOVE_INDUNENTER] = LoadCursor(None, IDC_HELP)

    strFilename = strPath + "01.cur"
    m_hMouseCursor[CS_LOBBY_CURSOR] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "09.cur"
    m_hMouseCursor[CS_BATTLE_TARGET] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "10.cur"
    m_hMouseCursor[CS_BATTLE_ATTACK] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "13.cur"
    m_hMouseCursor[CS_BATTLE_BOUNDARY] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "15.cur"
    m_hMouseCursor[CS_DEAL_VEHICLE] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "15.cur"
    m_hMouseCursor[CS_DEAL_SHOP] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "15.cur"
    m_hMouseCursor[CS_TRIGGER_OBJECT] = LoadCursorFromFile( strFilename.c_str() )

    m_hMouseCursor[CS_OBJECT_DRAGONBALL] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_OBJECT_MAILCHECK] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_OBJECT_RECIPE] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_QUEST_DIALOG] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_QUEST_ACCEPT] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_QUEST_PROCEED] = LoadCursor(None, IDC_HELP)

    m_hMouseCursor[CS_QUEST_COMPLETE] = LoadCursor(None, IDC_HELP)

    strFilename = strPath + "12.cur"
    m_hMouseCursor[CS_SYSTEM_CAMROTATE] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "11.cur"
    m_hMouseCursor[CS_SYSTEM_LOADING] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "14.cur"
    m_hMouseCursor[CS_ITEM_REPAIR] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "17.cur"
    m_hMouseCursor[CS_ITEM_IDENTIFICATION] = LoadCursorFromFile( strFilename.c_str() )

    m_hMouseCursor[CS_SYSTEM_HELP] = LoadCursor(None, IDC_HELP)

    strFilename = strPath + "18.cur"
    m_hMouseCursor[CS_ITEM_GET_ON_BUS] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "19.cur"
    m_hMouseCursor[CS_ITEM_GET_OFF_BUS] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "20.cur"
    m_hMouseCursor[CS_CHAT_RESIZE_HORI] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "21.cur"
    m_hMouseCursor[CS_CHAT_RESIZE_VERT] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "22.cur"
    m_hMouseCursor[CS_CHAT_RESIZE_RIGHTUP] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "23.cur"
    m_hMouseCursor[CS_ITEM_CAN_NOT_GET_ON_BUS] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "24.cur"
    m_hMouseCursor[CS_CHAT_RESIZE_RIGHTDOWN] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "25.cur"
    m_hMouseCursor[CS_ITEM_USE_SKILL_RESET] = LoadCursorFromFile(strFilename.c_str())

    strFilename = strPath + "26.ani"
    m_hMouseCursor[CS_SKILL_ATTACK] = LoadCursorFromFile(strFilename.c_str())

    strFilename = strPath + "28.cur"
    m_hMouseCursor[CS_ITEM_USE_DOGIBALL] = LoadCursorFromFile(strFilename.c_str())

    strFilename = strPath + "32.cur"
    m_hMouseCursor[CS_ITEM_DISASSEMBLE] = LoadCursorFromFile(strFilename.c_str())


    LinkMsg(g_EventSkillSelectMode)

def DeleteInstance(self, arg1) -> "VOID":
    UnLinkMsg(g_EventSkillSelectMode)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSkillSelectMode:
        pMode = pMsg.pData

        if pMode.bSelect:
            if m_bSkillSelectMode == True:
                DBO_WARNING_MESSAGE("Already skill already select mode on")

            m_bSkillSelectMode = True
            GetDialogManager().OffMode()
            GetDialogManager().OnMode(DIALOGMODE_SKILL_SELECT)
        else:
            if m_bSkillSelectMode == False:
                DBO_WARNING_MESSAGE("Already already after select mode off")

            m_bSkillSelectMode = False
            GetDialogManager().OffMode()
            GetDialogManager().OnMode(DIALOGMODE_UNKNOWN)

def Update(self, fElapsed, pWorldPickInfo_for_Cursor) -> "VOID":
    if CNtlPLGuiManager.GetInstance().IsGuiFocus():
        GUICursorProc()
    else:
        if pWorldPickInfo_for_Cursor and pWorldPickInfo_for_Cursor.bWorldPick:
            if pWorldPickInfo_for_Cursor.pSobObj:
                if not (pWorldPickInfo_for_Cursor.pSobObj.GetFlags() & SLFLAG_NOT_HIGHLIGHTED):
                    WorldCursorProc(pWorldPickInfo_for_Cursor.pSobObj)
                    return

        if GetDialogManager():
            eMode = GetDialogManager().GetMode()

            if eMode == DIALOGMODE_ITEM_REPAIR or eMode == DIALOGMODE_ITEM_IDENTIFICATION or eMode == DIALOGMODE_ITEM_DISASSEMBLE or eMode == DIALOGMODE_ITEM_BEAD or eMode == DIALOGMODE_SKILL_SELECT:
                return

        if m_bSkillSelectMode == False:
            SetMouseCursor(CS_MOVE_NORMAL)

def GUICursorProc(self) -> "VOID":
    if m_eDesignatedCursor != CS_INVALID_CURSOR:
        return

    if CNtlPLGuiManager.GetInstance().IsGuiFocus() == False:
        return

    SetMouseCursor( CCursorManager.CS_MOVE_NORMAL )

def WorldCursorProc(self, pSobObj) -> None:
    if m_eDesignatedCursor != CS_INVALID_CURSOR:
        return

    uiClassId = pSobObj.GetClassID()
    hHandle = pSobObj.GetSerialID()

    if uiClassId == SLCLASS_MONSTER:
        SetMouseCursor(CS_BATTLE_ATTACK)
    elif uiClassId == SLCLASS_WORLD_ITEM:
        SetMouseCursor( CS_BATTLE_LOOTING )
    elif uiClassId == SLCLASS_NPC:
        pActor = CNtlSobActor(pSobObj)

        if Logic_IsBus(pActor):
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            pBeData = CNtlBeCharData(pAvatar.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()

            if pCtrlStuff.sRide.hTargetSerialId == INVALID_SERIAL_ID:
                pSobNPC = CNtlSobNpc( pActor )
                pSobNPCAttr = CNtlSobNpcAttr( pSobNPC.GetSobAttr() )
                pNPC_TBLDAT = pSobNPCAttr.GetNpcTbl()

                # �ƹ�Ÿ�� ���� ����� ������ �ְ� Ż �� �ִ� �Ÿ����� ����
                if Logic_GetZenny() >= pNPC_TBLDAT.amerchant_Tblidx[0]:
                    if Logic_InFollowRange(CNtlSobActor(pAvatar), pActor, NTL_MAX_BUS_DISTANCE):
                        SetMouseCursor( CS_ITEM_GET_ON_BUS )
                        return

                SetMouseCursor( CS_ITEM_CAN_NOT_GET_ON_BUS )
            elif pSobObj.GetSerialID() == pCtrlStuff.sRide.hTargetSerialId:
                SetMouseCursor( CS_ITEM_GET_OFF_BUS )
            else:
                # �ƹ�Ÿ�� Ÿ�� �ִ� ������ �ƴ� �ٸ� ������ ���콺 Ŀ���� �Ű��
                SetMouseCursor( CS_DEAL_SHOP )
        else:
            SetMouseCursor( CS_DEAL_SHOP )
    elif uiClassId == SLCLASS_TRIGGER_OBJECT:
        pTriggerObj = CNtlSobTriggerObject( GetNtlSobManager().GetSobObject( pSobObj.GetSerialID() ) )

        if pTriggerObj.CanClick():
            SetMouseCursor( CS_TRIGGER_OBJECT )
    elif uiClassId == SLCLASS_DYNAMIC_OBJECT:
        pDynamciObject = CNtlSobDynamicObject( GetNtlSobManager().GetSobObject( pSobObj.GetSerialID() ) )

        if pDynamciObject.CanClick():
            SetMouseCursor( CS_TRIGGER_OBJECT )
    elif uiClassId == SLCLASS_PLAYER or uiClassId == SLCLASS_PET:
        if Logic_IsEnemyTargetFromAvatarActor(hHandle):
            if Logic_CanAttacked(CNtlSobActor(pSobObj)):
                SetMouseCursor(CS_BATTLE_ATTACK)

            return

        SetMouseCursor( CS_MOVE_NORMAL )
    else:
        SetMouseCursor( CS_MOVE_NORMAL )

def InitLobbyCursor(self) -> "VOID":
    SetMouseCursor(CS_LOBBY_CURSOR)
    SetClassLongPtr( CNtlApplication.GetInstance().GetHWnd(), GCL_HCURSOR, m_hMouseCursor[m_eCurCursor] )

def InitGameCursor(self) -> "VOID":
    if m_eCurCursor != CS_MOVE_NORMAL:
        m_eCurCursor = CS_MOVE_NORMAL
        SetCursor(m_hMouseCursor[m_eCurCursor])

    SetClassLongPtr(CNtlApplication.GetInstance().GetHWnd(), GCL_HCURSOR, m_hMouseCursor[m_eCurCursor])

def ShowMouseCursor(self, bShow=True */) -> "VOID":
    if m_bShowCursor != bShow:
        m_bShowCursor = bShow
        ShowCursor(m_bShowCursor)

def SetDesignatedCursor(self, eCursorState) -> "VOID":
    if m_eDesignatedCursor == eCursorState:
        return

    m_eDesignatedCursor = eCursorState

    if eCursorState == CS_INVALID_CURSOR:
        SetMouseCursor( CCursorManager.CS_MOVE_NORMAL )
    else:
        SetMouseCursor( eCursorState )

def SetMouseCursor(self, eState) -> "VOID":
    if m_eCurCursor == eState or eState >= CS_NUM_CURSOR:
        return

    m_eCurCursor = eState

    # 占쌕뤄옙 커占쏙옙占쏙옙 占쏙옙占쏙옙占싹깍옙 占쏙옙占쏙옙
    SetCursor(m_hMouseCursor[m_eCurCursor])

    # Ŀ�� ���
    SetClassLongPtr( CNtlApplication.GetInstance().GetHWnd(), GCL_HCURSOR, m_hMouseCursor[m_eCurCursor] )

    if eState == CS_BATTLE_TARGET:
        Logic_PlayGUISound( GSD_SYSTEM_ENEMY_FOUSE )

def GetCursorState(self) -> "RwUInt8":
    return m_eCurCursor

def SetMouseCursorPosition(self, iXPos, iYPos) -> "VOID":
    SetCursorPos(iXPos, iYPos)

def SaveCurrentPosition(self) -> "VOID":
    pos: "POINT" = None
    GetCursorPos(pos)

    m_iOldXPos = pos.x
    m_iOldYPos = pos.y

def RestorePosition(self) -> "VOID":
    SetCursorPos(m_iOldXPos, m_iOldYPos)

def IsShowCursor(self) -> "RwBool":
    return m_bShowCursor

def GetInstance(self, arg1) -> "CCursorManager":
    intance: "CCursorManager" = None
    return &intance

def SetRace(self, eRace) -> "VOID":
    if eRace == m_eCurrentRace:
        return

    match eRace:
        case RACE_HUMAN:
            SetHumanCursor()
            break
        case RACE_NAMEK:
            SetNamekCursor()
            break
        case RACE_MAJIN:
            SetMajinCUrsor()
            break
        case _:
            DBO_FAIL("Invalid race : " << eRace)

    m_eCurrentRace = eRace

def SetHumanCursor(self, arg1) -> "VOID":
    strPath = CURSOR_PATH
    strFilename: "str" = None

    strFilename = strPath + "01.cur"
    m_hMouseCursor[CS_MOVE_NORMAL] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "04.cur"
    m_hMouseCursor[CS_MOVE_DISABLE] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "07.cur"
    m_hMouseCursor[CS_BATTLE_LOOTING] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "29.cur"
    m_hMouseCursor[CS_GATHER_DISABLED] = LoadCursorFromFile(strFilename.c_str())

def SetNamekCursor(self, arg1) -> "VOID":
    strPath = CURSOR_PATH
    strFilename: "str" = None

    strFilename = strPath + "00.cur"
    m_hMouseCursor[CS_MOVE_NORMAL] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "03.cur"
    m_hMouseCursor[CS_MOVE_DISABLE] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "06.cur"
    m_hMouseCursor[CS_BATTLE_LOOTING] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "30.cur"
    m_hMouseCursor[CS_GATHER_DISABLED] = LoadCursorFromFile(strFilename.c_str())

def SetMajinCUrsor(self, arg1) -> "VOID":
    strPath = CURSOR_PATH
    strFilename: "str" = None

    strFilename = strPath + "02.cur"
    m_hMouseCursor[CS_MOVE_NORMAL] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "05.cur"
    m_hMouseCursor[CS_MOVE_DISABLE] = LoadCursorFromFile( strFilename.c_str() )
    strFilename = strPath + "08.cur"
    m_hMouseCursor[CS_BATTLE_LOOTING] = LoadCursorFromFile( strFilename.c_str() )

    strFilename = strPath + "31.cur"
    m_hMouseCursor[CS_GATHER_DISABLED] = LoadCursorFromFile(strFilename.c_str())

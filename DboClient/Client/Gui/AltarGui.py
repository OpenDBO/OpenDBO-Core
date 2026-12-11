# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/AltarGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/AltarGui.cpp` (643 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from AltarGui import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from DboGlobal import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSlLogic import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

from DBCRewardGUI import *  # noqa: F403 (it is fine)
from DBCNarrationGui import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)

DB_NORMAL_ICON_SIZE = 34
DB_RAID_ICON_SIZE = 42

CAltarGui* CAltarGui.m_pInstance = None

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> "VOID":
    m_pBtnExit = None
    m_pBtnOK = None
    m_pInKeyword = None
    m_pPnlInputBack = None
    m_nDBCount = 0
    m_bSpawnDragon = False
    m_pWorldConceptDBC = None
    m_bDelete = False
    m_pStaticKeyword = None

    for i in range(0, DRAGON_BALL_TYPE_COUNT):
        for j in range(0, NTL_ITEM_MAX_DRAGONBALL):
            m_DBSlot[i][j].m_eDBType = E_DRAGONBALL_NONE
            m_DBSlot[i][j].m_surface.UnsetTexture()
            m_DBSlot[i][j].m_pSobItem = None

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("", "gui\\Altar.srf", "gui\\Altar.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pPnlInputBack = (gui.CPanel*)GetComponent("pnlInputBack")
    for i in range(0, 7):
        buf = [None] * 64  # was char[64]
        sprintf_s(buf, "pnlLight%d", i)
        m_apPnlLight[i] = (gui.CPanel*)GetComponent(buf)
    m_pBtnExit = (gui.CButton*)GetComponent("btnExit")
    m_pBtnOK = (gui.CButton*)GetComponent("btnOK")
    m_pInKeyword = (gui.CInputBox*)GetComponent("inKeyword")
    m_pStaticKeyword = (gui.CStaticBox*)GetComponent("sttInputText")

    m_slotMove = m_pThis.SigMove().Connect( self, CAltarGui.OnMove )
    m_slotMouseDown = m_pThis.SigMouseDown().Connect(self, CAltarGui.OnMouseDown)
    m_slotMouseUp = m_pThis.SigMouseUp().Connect(self, CAltarGui.OnMouseUp)
    m_slotPaint = m_pBtnExit.SigPaint().Connect(self, CAltarGui.OnPaint)
    m_slotClickExitBtn = m_pBtnExit.SigClicked().Connect(self, CAltarGui.OnClickExitBtn)
    m_slotClickOKBtn = m_pBtnOK.SigClicked().Connect(self, CAltarGui.OnClickOKBtn)
    m_slotGotFocus = m_pInKeyword.SigGotFocus().Connect(self, CAltarGui.OnInputBoxGotFocus)
    m_slotLostFocus = m_pInKeyword.SigLostFocus().Connect(self, CAltarGui.OnInputBoxLostFocus)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CAltarGui.OnCaptureMouseDown)

    m_pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)

    # [주문]
    buf = [0,]
    swprintf_s(buf, L"[%s]", GetDisplayStringManager().GetString("DST_DBC_KEYWORD"))
    m_pStaticKeyword.SetText(buf)

    LinkMsg(g_EventDBCCheck_Res)

    Show(False)
    GetNtlGuiManager().AddUpdateFunc(self)

    return True

def Destroy(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventDBCCheck_Res)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_bDelete:
        CAltarGui.DeleteInstance()
        return

    byIncAlpha = (fElapsed * 255.0)

    # 드래곤볼 장착시 나타날 패널의 Fade 효과
    nDBKind = m_pWorldConceptDBC.GetDBKind()
    for i in range(0, 7):
        if m_apPnlLight[i] and m_apPnlLight[i].IsVisible():
            if nDBKind != DRAGON_BALL_TYPE_NONE and m_DBSlot[nDBKind][i].m_eDBType != E_DRAGONBALL_NONE:
                if m_apPnlLight[i].GetAlpha() < 255:
                    nAlpha = m_apPnlLight[i].GetAlpha() + byIncAlpha
                    if nAlpha >= 255:
                        nAlpha = 255

                    m_apPnlLight[i].SetAlpha(nAlpha)
            else:
                nAlpha = m_apPnlLight[i].GetAlpha() - byIncAlpha
                if nAlpha <= 0:
                    m_apPnlLight[i].Show(False)
                else:
                    m_apPnlLight[i].SetAlpha(nAlpha)



def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT).ChangeState(WORLD_DBC_ALTAR_UI)
        Show(True)

        Logic_PlayGUISound ( GSD_SYSTEM_DRAGOBALL_UI_OPEN )

        m_pPnlInputBack.Show(False)
        m_pStaticKeyword.Show(False)
        m_pInKeyword.Show(False)
        m_pBtnOK.Show(False)

        for i in range(0, 7):
            if m_apPnlLight[i]:
                m_apPnlLight[i].Show(False)
    else:
        Show(False)

        Logic_PlayGUISound ( GSD_SYSTEM_DRAGOBALL_UI_CLOSE )

        if not m_bSpawnDragon:  # 용신을 소환하지 않고 취소했다.
            GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_DRAGONBALL_COLLECT)

            #현재 세팅되어있는 드래곤볼 아이템들의 Lock을 풀어준다
            for i in range(0, 7):
                RemoveDragonBallSlot(i)

        m_bDelete = True

    return 1

def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventDBCCheck_Res:
        pData = pMsg.pData
        if pData:
            if pData.wResultCode == GAME_SUCCESS:
                pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
                pWorldConceptDBC.ResetRemainTime()

                # 추가 UI들 인스턴스 생성
                CDBCNarrationGui.CreateInstance()
                CDBCRewardGUI.CreateInstance()

                # 용신 소환
                SpawnDragon()
            else:
                CNtlSLEventGenerator.SysMsg(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), Logic_GetResultCodeString(pData.wResultCode, "").c_str())

def CreateInstance(self) -> None:
    # 싱글톤 생성과 함께 다이얼로그 매니저에 등록한다.
    if not m_pInstance:
        m_pInstance = NTL_NEW CAltarGui("AltarGui")
        if not m_pInstance.Create():
            m_pInstance.Destroy()
            NTL_DELETE(m_pInstance)

        # Gui Manager에 추가한다.
        GetNtlGuiManager().AddGui(m_pInstance)
        GetDialogManager().RegistDialog(DIALOG_DBC_ALTAR, m_pInstance, CAltarGui.SwitchDialog)

        GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
def DeleteInstance(self) -> None:
    if m_pInstance:
        GetDialogManager().UnRegistDialog(DIALOG_DBC_ALTAR)
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pInstance)
        m_pInstance.Destroy()
        NTL_DELETE(m_pInstance)

def GetChildSlotIdx(self, nX, nY) -> "RwInt32":
    # Raid용 슬롯이 좀더 크기 때문에, 편의상 레전드리용 슬롯크기로 체크한다.
    for i in range(0, 7):
        if m_DBSlot[DRAGON_BALL_TYPE_LEGENDARY][i].m_rt.PtInRect(nX, nY):
            return i

    return -1

def OnClickExitBtn(self, pComponent) -> "VOID":
    # Lock이 걸려있으면 풀어준다.
    if API_GetSLPacketLockManager().Lock(GU_DRAGONBALL_CHECK_RES):
        API_GetSLPacketLockManager().Unlock(GU_DRAGONBALL_CHECK_RES)

    GetDialogManager().CloseDialog(DIALOG_DBC_ALTAR)

    # Lock을건 드래곤볼들을 모두 lock을 푼다.
    for i in range(0, 7):
        RemoveDragonBallSlot(i)

def OnClickOKBtn(self, pComponent) -> "VOID":
    # 한번 클릭해서 패킷의 응답을 기다리는중이면 클릭되지 않는다.
    if API_GetSLPacketLockManager().IsLock(GU_DRAGONBALL_CHECK_RES):
        return

    if m_nDBCount < 7:
        #드래곤볼의 개수가 부족하다는 에러 메시지 출력
        GetAlarmManager().AlarmMessage( "DST_DBC_NOT_ENOUGH" )
        return

    if m_pInKeyword.GetLength() <= 0:
        #주문을 입력하라는 에러 메시지 출력
        GetAlarmManager().AlarmMessage( "DST_DBC_NOT_KEYWORD" )
        return

    # 서버에 검증 패킷을 날린다.
    dbItemData = [None] * 7  # was sITEM_POSITION_DATA[7]
    nDBKind = m_pWorldConceptDBC.GetDBKind()

    for i in range(0, 7):
        # 서버와 클라이언트간의 가방 인덱스에는 1의 차이가 난다.
        dbItemData[i].hItem = m_DBSlot[nDBKind][i].m_pSobItem.GetSerialID()
        dbItemData[i].byPlace = m_DBSlot[nDBKind][i].m_pSobItem.GetParentItemSlotIdx() + 1
        dbItemData[i].byPos = m_DBSlot[nDBKind][i].m_pSobItem.GetItemSlotIdx()

    GetDboGlobal().GetGamePacketGenerator().SendDBCCheckReq(m_pWorldConceptDBC.GetAltarSerialID(), dbItemData)

def OnMove(self, iOldX, iOldY) -> "VOID":
    # 슬롯의 위치를 하드 코딩한다
    for i in range(0, DRAGON_BALL_TYPE_COUNT):
        if i != DRAGON_BALL_TYPE_LEGENDARY:
            # 34 사이즈용
            m_DBSlot[i][0].m_rt.SetRectWH(160, 88, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][1].m_rt.SetRectWH(280, 85, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][2].m_rt.SetRectWH(351, 182, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][3].m_rt.SetRectWH(330, 299, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][4].m_rt.SetRectWH(223, 348, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][5].m_rt.SetRectWH(119, 302, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
            m_DBSlot[i][6].m_rt.SetRectWH(89, 188, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)
        else:
            # 42 사이즈용
            m_DBSlot[i][0].m_rt.SetRectWH(156, 84, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][1].m_rt.SetRectWH(275, 81, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][2].m_rt.SetRectWH(347, 176, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][3].m_rt.SetRectWH(325, 294, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][4].m_rt.SetRectWH(217, 343, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][5].m_rt.SetRectWH(115, 286, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)
            m_DBSlot[i][6].m_rt.SetRectWH(85, 184, DB_RAID_ICON_SIZE, DB_RAID_ICON_SIZE)

        for j in range(0, NTL_ITEM_MAX_DRAGONBALL):
            m_DBSlot[i][j].m_surface.SetRectWH(m_pThis.GetPosition().left + m_DBSlot[i][j].m_rt.left, m_pThis.GetPosition().top + m_DBSlot[i][j].m_rt.top, DB_NORMAL_ICON_SIZE, DB_NORMAL_ICON_SIZE)

def OnMouseDown(self, key) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnMouseUp(self, key) -> "VOID":
    nClickIdx = GetChildSlotIdx(key.m_fX, key.m_fY)
    if nClickIdx == -1:
        return

    # 왼쪽 버튼으로 장착, 오른쪽 부착으로 탈착
    if key.m_nID == UD_LEFT_BUTTON:
        if GetIconMoveManager().IsActive() and GetDialogManager().IsMode(DIALOGMODE_UNKNOWN):
            # 이미 장착되어 있으면 곧바로 리턴
            nDBKind = m_pWorldConceptDBC.GetDBKind()
            if nDBKind != DRAGON_BALL_TYPE_NONE and m_DBSlot[nDBKind][nClickIdx].m_eDBType != E_DRAGONBALL_NONE:
                return

            uiSerial = GetIconMoveManager().GetSrcSerial()
            if uiSerial == INVALID_SERIAL_ID:
                GetAlarmManager().AlarmMessage( "DST_DBC_NOT_DRAGONBALL" )
                return

            pTblDat = Logic_GetItemDataFromSob(uiSerial)
            if not pTblDat:
                GetAlarmManager().AlarmMessage( "DST_DBC_NOT_DRAGONBALL" )
                return

            tblIdx = pTblDat.tblidx

            pDBTable = API_GetTableContainer().GetDragonBallTable()
            if pDBTable:
                byType = 0
                byNumber = 0

                if not pDBTable.GetType(tblIdx, byType, byNumber):
                    GetAlarmManager().AlarmMessage( "DST_DBC_NOT_DRAGONBALL" )
                    return

                # 현재 놓여 있는것과 같은 타입이 아닐때
                if m_pWorldConceptDBC.GetDBKind() != byType and m_pWorldConceptDBC.GetDBKind() != DRAGON_BALL_TYPE_NONE:
                    # 에러메시지 (같은 타입의 드래곤볼만 놓을수 있습니다)
                    GetAlarmManager().AlarmMessage( "DST_DBC_NOT_SAME" )
                    return

                # 이미 같은 번호의 드래곤볼이 놓여있을때
                if IsExistSameType(byNumber):
                    GetAlarmManager().AlarmMessage( "DST_DBC_NOT_SAME_NUMBER")
                    return

                # 현재 재단 타입을 설정
                m_pWorldConceptDBC.SetDBKind(byType)
                SetDragonBallSlot(nClickIdx, byNumber)

                Logic_PlayGUISound ( GSD_SYSTEM_DRAGOBALL_REGISTRATION )
                Logic_PlayGUISound ( GSD_SYSTEM_DRAGOBALL_UI_LIGHT )
    elif key.m_nID == UD_RIGHT_BUTTON:
        if GetIconMoveManager().IsActive():
            GetIconMoveManager().IconMoveEnd()
        else:
            # 장착되어 있는 드래곤볼을 해제한다.
            RemoveDragonBallSlot(nClickIdx)

def OnPaint(self) -> "VOID":
    nDBKind = m_pWorldConceptDBC.GetDBKind()
    if nDBKind == DRAGON_BALL_TYPE_NONE:
        return

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        if m_DBSlot[nDBKind][i].m_eDBType != E_DRAGONBALL_NONE:
            m_DBSlot[nDBKind][i].m_surface.Render()

def SetDragonBallSlot(self, nSlotIdx, eDragonBallType) -> "VOID":
    # 제단 UI 모양을 변경한다
    m_apPnlLight[nSlotIdx].Show(True)
    m_apPnlLight[nSlotIdx].SetAlpha(0)

    # Item Lock을 건다.
    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetIconMoveManager().GetSrcSerial() ) )
    CDboEventGenerator.DialogEvent( DIALOGEVENT_BEGIN_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, pItem.GetParentItemSlotIdx(), pItem.GetItemSlotIdx() )
    m_pWorldConceptDBC.AddDragonBall(pItem)

    buf = [0,]
    nDBKInd = m_pWorldConceptDBC.GetDBKind()

    match nDBKInd:
        case DRAGON_BALL_TYPE_BASIC:
            sprintf_s(buf, "icon\\BIG_DBL_B_%02d.png", eDragonBallType)
        break
        case DRAGON_BALL_TYPE_NORMAL:
            sprintf_s(buf, "icon\\big_db_%02d.png", eDragonBallType)
        break
        case DRAGON_BALL_TYPE_LEGENDARY:
            sprintf_s(buf, "icon\\BIG_DBL_R_%02d.png", eDragonBallType)
        break
        case DRAGON_BALL_TYPE_EVENT:
            sprintf_s(buf, "icon\\BIG_DBL_E_%02d.png", eDragonBallType)
        break
        case DRAGON_BALL_TYPE_BATTLE:  # dragonball scramble
            sprintf_s(buf, "icon\\big_db_b_%02d.png", eDragonBallType)
        break
        case _:
            NTL_ASSERTFAIL(__FUNCTION__ << "Not DragonBall Type")
        return

    m_DBSlot[nDBKInd][nSlotIdx].m_surface.SetTexture(buf)
    m_DBSlot[nDBKInd][nSlotIdx].m_eDBType = eDragonBallType
    m_DBSlot[nDBKInd][nSlotIdx].m_pSobItem = pItem

    m_nDBCount += 1
    NTL_ASSERT(m_nDBCount <= 7, "DragonBall Count is Over 7")

    GetIconMoveManager().IconMoveEnd()



    # 드래곤볼이 7개가 장착되면 Default 소원을 표시한다.
    if m_nDBCount == 7:
        m_pPnlInputBack.Show(True)
        m_pStaticKeyword.Show(True)
        m_pInKeyword.Show(True)
        m_pBtnOK.Show(True)

        pData = API_GetTableContainer().GetDragonBallTable().GetDBTbldat(m_pWorldConceptDBC.GetDBKind())
        if pData:
            strSummonChat = API_GetTableContainer().GetTextAllTable().GetDragonTbl().GetText(pData.defaultSummonChat)
            m_pInKeyword.SetText(strSummonChat.c_str())
    else:
        m_pPnlInputBack.Show(False)
        m_pInKeyword.Show(False)
        m_pBtnOK.Show(False)

        m_pInKeyword.Clear()

def RemoveDragonBallSlot(self, nSlotIdx) -> "VOID":
    nDBKind = m_pWorldConceptDBC.GetDBKind()
    if nDBKind >= DRAGON_BALL_TYPE_COUNT:
        return

    m_DBSlot[nDBKind][nSlotIdx].m_surface.UnsetTexture()
    m_DBSlot[nDBKind][nSlotIdx].m_eDBType = E_DRAGONBALL_NONE

    if m_DBSlot[nDBKind][nSlotIdx].m_pSobItem:
        m_pWorldConceptDBC.RemoveDragonBall(m_DBSlot[nDBKind][nSlotIdx].m_pSobItem)
        CDboEventGenerator.DialogEvent( DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, m_DBSlot[nDBKind][nSlotIdx].m_pSobItem.GetParentItemSlotIdx(), m_DBSlot[nDBKind][nSlotIdx].m_pSobItem.GetItemSlotIdx() )
        m_DBSlot[nDBKind][nSlotIdx].m_pSobItem = None
        m_nDBCount -= 1

    if m_nDBCount < 0:
        m_nDBCount = 0

    # 드래곤볼이 다 제거되면 NONE 상태로 되돌린다
    if m_nDBCount == 0:
        m_pWorldConceptDBC.SetDBKind(DRAGON_BALL_TYPE_NONE)

    # 입력했던 주문을 취소한다.
    m_pPnlInputBack.Show(False)
    m_pStaticKeyword.Show(False)
    m_pInKeyword.Show(False)
    m_pBtnOK.Show(False)
    m_pInKeyword.Clear()

def OnInputBoxGotFocus(self) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnInputBoxLostFocus(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def SpawnDragon(self) -> "VOID":
    m_bSpawnDragon = True

    #일반 채팅으로 메시지 전송
    strFilterText = GetChattingFilter().Filtering( m_pInKeyword.GetText() )
    GetDboGlobal().GetChatPacketGenerator().SendChatMsgShout( strFilterText.c_str() )

    # -> World Concept에서 처리
    pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
    if pWorldConceptDBC:
        pWorldConceptDBC.ChangeState(WORLD_DBC_NIGHT_ON)
        pWorldConceptDBC.SetMyDragon(True)  # SpawnDragon() 함수가 호출된것은 내가 소환한 용신이라는 뜻이다.

    # 화면상의 모든 UI들을 닫는다.
    GetDialogManager().CloseNotDefaultDialog()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_DBC_ALTAR, key.m_fX, key.m_fY)

def IsExistSameType(self, eType) -> "RwBool":
    nDBKind = m_pWorldConceptDBC.GetDBKind()
    if nDBKind == DRAGON_BALL_TYPE_NONE:
        return False

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        if m_DBSlot[nDBKind][i].m_eDBType == eType:
            return True

    return False

# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCRewardGUI.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBCRewardGUI.cpp` (717 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBCRewardGUI import *  # noqa: F403 (it is fine)

from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSlApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)

from DboLogic import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)

from DboGlobal import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

from DBCDragonDialogGUI import *  # noqa: F403 (it is fine)

TIME_HURRYUP = 60 * 1000 // 1분

REWARD_LIST_X = 26
REWARD_LIST_Y = 48
REWARD_LIST_MARGIN_HEIGHT = 2
REWARD_ITEM_WIDTH = 284
REWARD_ITEM_HEIGHT = 25

REWARD_ITEM_SUF_X = 157
REWARD_ITEM_SUF_Y = 90


CDBCRewardGUI* CDBCRewardGUI.m_pInstance = None

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> "VOID":
    m_pBtnBack = None
    m_pBtnOK = None
    m_pBtnCancel = None
    m_pSttTime = None
    m_bDisplayHurryUp = False
    m_bDelete = False
    m_pDBRewardTextTable = None
    m_pSttItemName = None
    m_pSttItemText = None
    m_nDepthIdx = 0
    m_nPrevDepthIdx = 0
    m_pPrevItem = None
    m_pRewardItemTblData = None
    m_pScrollBar = None
    m_pRewardItem = None
    m_sufItem.UnsetTexture()
    m_pDragonBallTable = None
    m_pDragonBallRewardTable = None
    m_pWorldConceptDBC = None
    m_nBtnCount = 0

    ZeroMemory(m_pBuf, len(m_pBuf))

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("", "gui\\DBCReward.srf", "gui\\DBCReward.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pPnlSelectMenu = (gui.CPanel*)GetComponent("pnlSelectMenu")
    m_pPnlSelectItem = (gui.CPanel*)GetComponent("pnlSelectItem")
    m_pBtnBack = (gui.CButton*)GetComponent("btnSelectMenuBack")
    m_pBtnOK = (gui.CButton*)GetComponent("btnSelectItemOK")
    m_pBtnCancel = (gui.CButton*)GetComponent("btnSelectItemCancel")
    m_pSttTime = (gui.CStaticBox*)GetComponent("sttTime")
    m_pSttItemName = (gui.CStaticBox*)GetComponent("sttItemName")
    m_pSttItemText = (gui.CStaticBox*)GetComponent("sttItemText")
    m_pScrollBar = (gui.CScrollBar*)GetComponent("scbScroll")

    m_ButtonList.Create(m_pThis, self, CDBCRewardGUI.OnCreateItem, CDBCRewardGUI.OnDestroyItem, CDBCRewardGUI.OnClickedItem, REWARD_LIST_X, REWARD_LIST_Y, REWARD_LIST_MARGIN_HEIGHT, REWARD_LIST_MAX_VISIBLE)

    m_pBtnBack.SetText(GetDisplayStringManager().GetString("DST_DBC_ITEM_BACK"))
    m_pBtnOK.SetText(GetDisplayStringManager().GetString("DST_DBC_ITEM_OK"))
    m_pBtnCancel.SetText(GetDisplayStringManager().GetString("DST_DBC_ITEM_BACK"))
    m_pSttItemText.SetText(GetDisplayStringManager().GetString("DST_DBC_ITEM_CONFIRM"))

    m_pSttTime.SetEffectColor(RGB(0, 0, 0))
    m_pSttTime.SetEffectMode(TE_SHADOW)

    m_pBtnOK.SetTextDownColor(RGB(241, 163, 100))
    m_pBtnCancel.SetTextDownColor(RGB(241, 163, 100))

    m_slotPaint = m_pPnlSelectItem.SigPaint().Connect(self, CDBCRewardGUI.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect( self, CDBCRewardGUI.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CDBCRewardGUI.OnMouseMove)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CDBCRewardGUI.OnMouseLeave)
    m_slotClickBackBtn = m_pBtnBack.SigClicked().Connect(self, CDBCRewardGUI.OnClickBackBtn)
    m_slotClickOKBtn = m_pBtnOK.SigClicked().Connect(self, CDBCRewardGUI.OnClickOkBtn)
    m_slotClickCancelBtn = m_pBtnCancel.SigClicked().Connect(self, CDBCRewardGUI.OnClickCancelBtn)
    m_slotSliderMove = m_pScrollBar.SigSliderMoved().Connect(self, CDBCRewardGUI.OnScrollBarChanged)
    m_slotSliderChanged = m_pScrollBar.SigValueChanged().Connect(self, CDBCRewardGUI.OnScrollBarChanged)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CDBCRewardGUI.OnCaptureMouseDown)

    m_pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)

    # 관련 테이블
    m_pDBRewardTextTable = API_GetTableContainer().GetTextAllTable().GetDBRewardTbl()
    m_pDragonBallTable = API_GetTableContainer().GetDragonBallTable()
    m_pDragonBallRewardTable = API_GetTableContainer().GetDragonBallRewardTable()

    SetStatus(E_REWARD_STATUS_SELECT)

    CreateRewardTree(m_RewardItemRoot, 1)
    ShowList(m_RewardItemRoot, 0)

    GetNtlGuiManager().AddUpdateFunc(self)

    Show(False)

    LinkMsg(g_EventDBCNarrationEnd)
    LinkMsg(g_EventDBCReward_Res)
    LinkMsg(g_EventDBCCollect_Nfy)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    if m_sufItem.GetTexture():
        pTexture = m_sufItem.GetTexture()
        m_sufItem.UnsetTexture()
        Logic_DeleteTexture(pTexture)

    m_ButtonList.Destroy()

    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventDBCCollect_Nfy)
    UnLinkMsg(g_EventDBCReward_Res)
    UnLinkMsg(g_EventDBCNarrationEnd)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_bDelete:
        CDBCRewardGUI.DeleteInstance()
        return

    m_pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
    if not m_pWorldConceptDBC:
        return

    uiRemainTime = m_pWorldConceptDBC.GetReaminTime()
    if uiRemainTime <= 0 and not m_bDisplayHurryUp:
        NTL_ASSERTFAIL("WorldConcept Fail")
        m_pWorldConceptDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
        return

    # 제한 시간을 표시한다.
    nMinute = (uiRemainTime / (60 * 1000))
    nSecond = ((uiRemainTime - nMinute * 60 * 1000) / 1000)

    swprintf_s(m_pBuf, L"%s %02d:%02d", GetDisplayStringManager().GetString("DST_DBC_TIME_LIMIT"), nMinute, nSecond)
    m_pSttTime.SetText(m_pBuf)

    if not m_bDisplayHurryUp and uiRemainTime <= TIME_HURRYUP:
        #드래곤의 대사 (시간이 없다. 빨리 선택해라)
        pData = m_pDragonBallTable.GetDBTbldat(m_pWorldConceptDBC.GetDBKind())
        if pData:
            CDBCDragonDialogGUI.GetInstance().SetText(pData.hurryDialog, CDBCDragonDialogGUI.E_DIALOG_WARN)
            m_bDisplayHurryUp = True

def SwitchDialog(self, bOpen) -> "RwInt32":
    if B2b(IsShow()) == bOpen:
        return 1

    if bOpen:
        Show(True)
    else:
        Show(False)
        m_bDelete = True

    return 1

def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventDBCNarrationEnd:
        # 나레이션이 끝난후 보상 UI 등장
        nDBCState = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT).GetState()

        if nDBCState == WORLD_DBC_REWARD_UI or nDBCState == WORLD_DBC_NARRATION_START:
            GetDialogManager().OpenDialog(DIALOG_DBC_REWARD)
    elif pMsg.Id == g_EventDBCReward_Res:  # 보상 선택
        pData = pMsg.pData
        if pData:
            match pData.wResultCode:
                case GAME_SUCCESS:
                    GetDialogManager().CloseDialog(DIALOG_DBC_REWARD)
                    GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT).ChangeState(WORLD_DBC_NARRATION_END)
                break
                case GAME_FAIL:
                    NTL_ASSERTFAIL("Result is Fail")
                break
                case GAME_DRAGONBALL_REWARD_NOT_FOUND:
                    NTL_ASSERTFAIL("Reward Not Found")
                break
                case GAME_ITEM_INVEN_FULL:
                    # 용신 대사 "인벤이 가득찼다 인벤을 비워라"
                    pDBData = m_pDragonBallTable.GetDBTbldat(m_pWorldConceptDBC.GetDBKind())
                    CDBCDragonDialogGUI.GetInstance().SetText(pDBData.inventoryFullDialog, CDBCDragonDialogGUI.E_DIALOG_WARN)
                break
                case GAME_ITEM_MAX_COUNT_OVER:
                    break
                case GAME_SKILL_TRIED_TO_LEARN_AN_EXISTING_SKILL:
                    break
                case GAME_SKILL_NOT_EXISTING_SKILL:
                    break
                case GAME_SKILL_TRIED_TO_LEARN_WRONG_CLASS_SKILL:
                    break
                case GAME_SKILL_UPGRADE_ONLY_SKILL:
                    break
                case GAME_SKILL_TOO_HIGH_LEVEL_TO_TRAIN:
                    break
                case GAME_SKILL_NOT_ENOUGH_ZENNY:
                    break
                case GAME_COMMON_ZENNY_CANT_BE_USED_RIGHT_NOW:
                    break
                case GAME_SKILL_NO_EMPTY_SKILL_SLOT:
                    break
                case GAME_SKILL_NO_PREREQUISITE_SKILLS_YOU_HAVE:
                    break

                case _:
                    NTL_ASSERTFAIL("Result Code is Not Found")
                break
    elif pMsg.Id == g_EventDBCCollect_Nfy:  # 제한 시간 초과
        # 시간이 경과하면 보상 UI를 없애고, 대사 표시후 용신 소멸 상태로 전이한다.
        # 드래곤의 대사 (시간이 너무 걸리는군. 그냥 가겠다)
        pData = m_pDragonBallTable.GetDBTbldat(m_pWorldConceptDBC.GetDBKind())
        CDBCDragonDialogGUI.GetInstance().SetText(pData.timeoverDialog, CDBCDragonDialogGUI.E_DIALOG_WARN)
        CDBCDragonDialogGUI.GetInstance().ShowNormalDialog(False)

        GetDialogManager().CloseDialog(DIALOG_DBC_REWARD)
        GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT).ChangeState(WORLD_DBC_DESTROY_DRAGON)
        UnLockDragonBall()

def CreateInstance(self) -> None:
    # 싱글톤 생성과 함께 다이얼로그 매니저에 등록한다.
    if not m_pInstance:
        m_pInstance = NTL_NEW CDBCRewardGUI("DBCRewardGUI")
        if not m_pInstance.Create():
            m_pInstance.Destroy()
            NTL_DELETE(m_pInstance)

        # Gui Manager에 추가한다.
        GetNtlGuiManager().AddGui(m_pInstance)
        GetDialogManager().RegistDialog(DIALOG_DBC_REWARD, m_pInstance, CDBCRewardGUI.SwitchDialog)

        GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

def DeleteInstance(self) -> None:
    if m_pInstance:
        GetDialogManager().UnRegistDialog(DIALOG_DBC_REWARD)
        GetNtlGuiManager().RemoveGui(m_pInstance)
        m_pInstance.Destroy()
        NTL_DELETE(m_pInstance)

def OnClickBackBtn(self, pComponent) -> "VOID":
    # 상위 단계로 돌아간다.
    if m_pPrevItem:
        ShowList(m_pPrevItem, 0)
        m_pPrevItem = m_pPrevItem.pParent

def OnClickOkBtn(self, pComponent) -> "VOID":
    # 보상을 선택했다
    if not m_pRewardItem:
        return

    # 일반 대화창을 없앤다
    CDBCDragonDialogGUI.GetInstance().ShowNormalDialog(False)

    if not m_pDragonBallRewardTable.FindData(m_pRewardItem.pData.tblidx):
        NTL_ASSERTFAIL("Not Data in Reward Table")
        return

    # 서버에 보상 패킷을 보낸다.
    GetDboGlobal().GetGamePacketGenerator().SendDBCRewardReq(m_pWorldConceptDBC.GetAltarSerialID(), m_pRewardItem.pData.tblidx)

def OnClickCancelBtn(self, pComponent) -> "VOID":
    SetStatus(E_REWARD_STATUS_SELECT)
    OnClickBackBtn(pComponent)

def OnPaint(self) -> "VOID":
    if m_sufItem.GetTexture():
        m_sufItem.Render()

def OnCreateItem(self) -> "gui.CButton":
    pButton = NTL_NEW gui.CButton(CRectangle(0, 0, REWARD_ITEM_WIDTH, REWARD_ITEM_HEIGHT), L"", None, GetNtlGuiManager().GetSurfaceManager())

    pButton.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("DBCReward.srf", "srfDBCRewardDlgListFoc"))
    pButton.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("DBCReward.srf", "srfDBCRewardDlgListFoc"))

    pButton.SetTextUpColor(RGB(255, 247, 181))
    pButton.SetTextFocusColor(RGB(255, 247, 220))
    pButton.SetTextDownColor(RGB(255, 247, 181))

    pButton.SetTextStyle(0)
    pButton.SetTextCoord(17, 4)
    pButton.SetTextDownCoordDiff(0, 2)

    pButton.ApplyText()

    m_slotListWheelMove[m_nBtnCount] = pButton.SigMouseWheel().Connect(self, CDBCRewardGUI.OnCaptureWheelMove)
    m_nBtnCount += 1

    return pButton

def OnDestroyItem(self, pButton) -> None:
    NTL_DELETE(pButton)

def OnClickedItem(self, iIndex) -> None:
    m_nPrevDepthIdx = m_nDepthIdx

    CButtonList<CDBCRewardGUI, SRewardItem*>.SItem sItem = m_ButtonList.GetItem(iIndex)

    pRewardItem = sItem.TData

    if pRewardItem.itemChild.size() == 0:
        if pRewardItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_SKILL:  # 이미 가지고 있는 스킬이면 선택하지 못 한다.
            if IsExistSkill(pRewardItem.pData.rewardLinkTblidx):
                return

        m_pPrevItem = pRewardItem.pParent
        # 자식 노드가 없으면 마지막 노드, 즉 보상 항목이다.
        SetStatus(E_REWARD_STATUS_CONFIRM)

        # 아이템 아이콘과 Name을 표시한다.
        ShowItemInfo(pRewardItem)
    else:
        m_pPrevItem = pRewardItem.pParent
        SetStatus(E_REWARD_STATUS_SELECT)
        ShowList(pRewardItem, 0)

def ShowList(self, pItem, nPos) -> None:
    m_ButtonList.ClearItem()

    #  용신의 코멘트 표시 (말풍선)
    strComment = L""
    if pItem.pData and m_pDBRewardTextTable.GetText(pItem.pData.rewardCategoryDialog, strComment):
        CDBCDragonDialogGUI.GetInstance().SetText(strComment)

    # 항목 표시
    for each(SRewardItem* pItemChild in pItem.itemChild)
        # 보상이 스킬인 경우에는 자신의 클래스에 해당하는 스킬만 보상 리스트에 표시한다.
        if pItemChild.pData.byRewardType == DRAGONBALL_REWARD_TYPE_SKILL:
            pData = API_GetTableContainer().GetSkillTable().FindData(pItemChild.pData.rewardLinkTblidx)
            pAvatarAttr = GetNtlSLGlobal().GetSobAvatar().GetSobAttr()
            uiFlag = pAvatarAttr.GetRaceFlag()
            if (uiFlag & pData.dwPC_Class_Bit_Flag) == 0:
                continue

        strText = m_pDBRewardTextTable.GetText(pItemChild.pData.rewardCategoryName)
        m_ButtonList.AddItem(strText, pItemChild)

    m_ButtonList.SetValue(nPos)

    nMax = pItem.itemChild.size() - REWARD_LIST_MAX_VISIBLE
    if nMax < 0:
        nMax = 0
        m_pScrollBar.Show(False)
    else:
        m_pScrollBar.Show(True)
        m_pScrollBar.SetRange(0, nMax)
        m_pScrollBar.SetValue(nPos)

def CreateRewardTree(self, pParent, nDepth) -> None:
    if not pParent:
        return

    nIdx = 0
    nOffset = 0

    if pParent.pData:
        nIdx = pParent.pData.tblidx

    match nDepth:
        case 1:
            nOffset = 100000
            break
        case 2:
            nOffset = 10000
            break
        case 3:
            nOffset = 1000
            break
        case 4:
            nOffset = 100
            break
        case 5:
            nOffset = 10
            break
        case _:
            return

    nIdx += nOffset

    while m_pDragonBallRewardTable.FindData(nIdx):
        pRewardTbldata = m_pDragonBallRewardTable.FindData(nIdx)
        if pRewardTbldata.byBallType == m_pWorldConceptDBC.GetDBKind():
            pItem = NTL_NEW SRewardItem()
            pItem.pData = pRewardTbldata
            pItem.pParent = pParent
            pParent.itemChild.push_back(pItem)

            CreateRewardTree(pItem, nDepth + 1)

        nIdx += nOffset

def SetStatus(self, eStatus) -> "VOID":
    if eStatus == E_REWARD_STATUS_SELECT:
        m_pPnlSelectItem.Show(False)
        m_pBtnOK.Show(False)
        m_pBtnCancel.Show(False)
        m_pSttItemName.Show(False)
        m_pSttItemText.Show(False)
        m_sufItem.Show(False)

        m_pPnlSelectMenu.Show(True)
        m_pBtnBack.Show(True)
        m_ButtonList.Show(True)
        m_pScrollBar.Show(True)

    elif eStatus == E_REWARD_STATUS_CONFIRM:
        m_pPnlSelectItem.Show(True)
        m_pBtnOK.Show(True)
        m_pBtnCancel.Show(True)
        m_pSttItemName.Show(True)
        m_pSttItemText.Show(True)
        m_sufItem.Show(True)

        m_pPnlSelectMenu.Show(False)
        m_pBtnBack.Show(False)
        m_ButtonList.Show(False)
        m_pScrollBar.Show(False)

def ShowItemInfo(self, pItem) -> None:
    if not pItem or not pItem.pData:
        return

    strRewardName = m_pDBRewardTextTable.GetText(pItem.pData.rewardName)
    if m_sufItem.GetTexture():
        Logic_DeleteTexture(m_sufItem.GetTexture())
        m_sufItem.UnsetTexture()

    if pItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_ITEM:
        # 아이템 아이콘
        m_pRewardItemTblData = API_GetTableContainer().GetItemTable().FindData(pItem.pData.rewardLinkTblidx)
        if m_pRewardItemTblData:
            pTblData = m_pRewardItemTblData
            m_sufItem.SetTexture(Logic_CreateTexture(pTblData.szIcon_Name))
    elif pItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_SKILL or pItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_HTB:
        # 스킬 아이콘
        m_pRewardItemTblData = API_GetTableContainer().GetSkillTable().FindData(pItem.pData.rewardLinkTblidx)
        if m_pRewardItemTblData:
            pTblData = m_pRewardItemTblData
            m_sufItem.SetTexture(Logic_CreateTexture(pTblData.szIcon_Name))
    elif pItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_ZENNY:
        # 제니 아이콘 (보상 제니는 테이블 액수 * 레벨)
        m_sufItem.SetTexture(Logic_CreateTexture("money.PNG"))
        dwRewardZenny = pItem.pData.dwRewardZenny * Logic_GetLevel(GetNtlSLGlobal().GetSobAvatar())
        szZenny = [0,]
        swprintf_s(szZenny, GetDisplayStringManager().GetString("DST_DROPITEM_ZENNY"), Logic_FormatZeni(dwRewardZenny))
        strRewardName = szZenny
    else:
        NTL_ASSERTFAIL("Not Define Reward Type")

    # 텍스트
    m_pSttItemName.SetText(strRewardName.c_str())

    # 용신 대화
    CDBCDragonDialogGUI.GetInstance().SetText(m_pDBRewardTextTable.GetText(pItem.pData.rewardCategoryDialog))

    m_pRewardItem = pItem

def OnMove(self, iOldX, iOldY) -> "VOID":
    m_sufItem.SetRectWH(m_pThis.GetPosition().left + REWARD_ITEM_SUF_X, m_pThis.GetPosition().top + REWARD_ITEM_SUF_Y, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if not m_sufItem.IsShow() or not m_sufItem.GetTexture() or not m_pRewardItem:
        return

    nX += m_pThis.GetPosition().left
    nY += m_pThis.GetPosition().top

    if m_sufItem.PtInRect(nX, nY):
        if m_pRewardItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_ITEM:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, nX, nY, m_pRewardItemTblData, DIALOG_DBC_REWARD)
        elif m_pRewardItem.pData.byRewardType == DRAGONBALL_REWARD_TYPE_SKILL:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_NOTLEARN_SKILL, nX, nY, m_pRewardItemTblData, DIALOG_DBC_REWARD)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_DBC_REWARD:
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseLeave(self, pComponent) -> "VOID":
    # 커서가 UI밖으로 나가면 툴팁을 지운다.
    if GetInfoWndManager().GetRequestGui() == DIALOG_DBC_REWARD:
        GetInfoWndManager().ShowInfoWindow(False)

def OnScrollBarChanged(self, iValue) -> "VOID":
    m_ButtonList.SetValue(iValue)

def UnLockDragonBall(self) -> None:
    pListDB = m_pWorldConceptDBC.GetDBList()
    for each(CNtlSobItem* pItem in *pListDB)
        CDboEventGenerator.DialogEvent( DIALOGEVENT_END_UPGRADE_ITEM_IN_BAG, PLACE_ITEMUPGRADE, PLACE_BAG, pItem.GetParentItemSlotIdx(), pItem.GetItemSlotIdx() )

def IsExistSkill(self, nTblIdx) -> "RwBool":
    if GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetSkillFromTableId(nTblIdx):
        # 용신의 대사 출력 (그 스킬은 이미 가지고 있어서 선택할 수 없다)
        pData = m_pDragonBallTable.GetDBTbldat(m_pWorldConceptDBC.GetDBKind())
        CDBCDragonDialogGUI.GetInstance().SetText(pData.noRepeatDialog)
        return True

    return False

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_DBC_REWARD, key.m_fX, key.m_fY)

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow() or not m_pScrollBar.IsVisible():
        return

    nDelta = m_pScrollBar.GetValue() - sDelta / GUI_MOUSE_WHEEL_DELTA
    nDelta = max(0, min(nDelta, m_pScrollBar.GetMaxValue()))

    m_pScrollBar.SetValue(nDelta)

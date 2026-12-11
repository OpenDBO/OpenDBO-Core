# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetitionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PetitionGui.cpp` (367 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PetitionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CPetitionGui::Create" )

    if not CNtlPLGui.Create("gui\\Petition.rsr", "gui\\Petition.srf", "gui\\Petition.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_QUICKSLOT)

    # 닫기 버튼
    m_pCloseButton = (gui.CButton*)GetComponent("ExitButton")
    m_slotCloseButton = m_pCloseButton.SigClicked().Connect(self, CPetitionGui.OnClicked_CloseButton)

    # 다이얼로그 제목
    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pDialogName.SetText( GetDisplayStringManager().GetString( "DST_PETITION_TITLE" ) )

    # 대분류 카테고리 스테틱
    m_pCategoryStatic = (gui.CStaticBox*)GetComponent( "stbCategory" )
    m_pCategoryStatic.SetText( GetDisplayStringManager().GetString( "DST_PETITION_GREAT_CATEGORY" ) )

    # 대분류 카테고리
    m_pCategory = (gui.CComboBox*)GetComponent( "cbbCategory" )
    m_slotItemSelect = m_pCategory.SigSelected().Connect( self, CPetitionGui.OnItemSelect )

    m_pCategory.ClearAllItems()

    m_pCategory.AddItem( GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_ACCUSE") )
    m_pCategory.AddItem(GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_BUG"))
    m_pCategory.AddItem(GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_GAMEINFO"))
    m_pCategory.AddItem(GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_STUCK"))

    m_pCategory.SelectItem( 0 )

    # 소분류 카테고리 스테틱
    m_pCategoryStatic2 = (gui.CStaticBox*)GetComponent( "stbCategory2" )
    m_pCategoryStatic2.SetText( GetDisplayStringManager().GetString( "DST_PETITION_SMALL_CATEGORY" ) )

    # 소분류 카테고리
    m_pCategory2 = (gui.CComboBox*)GetComponent( "cbbCategory2" )
    m_slotItemSelect2 = m_pCategory2.SigSelected().Connect( self, CPetitionGui.OnItemSelect2 )

    # 전송버튼
    m_pSendButton = (gui.CButton*)GetComponent("btnSend")
    m_pSendButton.SetText(GetDisplayStringManager().GetString( "DST_PETITION_SEND" ))
    m_slotSendButton = m_pSendButton.SigClicked().Connect(self, CPetitionGui.OnClicked_SendButton)

    # 진정내용
    m_pInput = (gui.CInputBox*)GetComponent("Input")
    m_pInput.SetMultilineMode(True)
    m_pInput.SetMaxLength(NTL_MAX_SIZE_QUESTION_CONTENT)
    m_pInput.SetCaretSize(dINPUTBOX_CARET_WIDTH, dINPUTBOX_CARET_HEIGHT)

    # 배경
    m_BackPanel.SetType(CWindowby3.WT_VERTICAL)
    m_BackPanel.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Petition.srf", "srfPanelLeft" ) )
    m_BackPanel.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Petition.srf", "srfPanelCenter" ) )
    m_BackPanel.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "Petition.srf", "srfPanelRight" ) )
    m_BackPanel.SetSize(269, 286)
    m_BackPanel.SetPositionfromParent(12, 71)

    # 카테고리 1 배경
    m_srfCaregoryBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Petition.srf", "srfCategoryBack" ) )
    m_srfCaregoryBack.SetPositionfromParent(12, 47)

    # 카테고리 2 배경
    m_srfCaregoryBack2.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "Petition.srf", "srfCategoryBack" ) )
    m_srfCaregoryBack2.SetPositionfromParent(150, 47)

    # 대분류 카테고리 선택 메세지
    m_pCategoryMessage = (gui.CStaticBox*)GetComponent( "stbBigClassfication" )

    #소분류 카테고리 선택 메세지
    m_pCategoryMessage2 = (gui.CStaticBox*)GetComponent( "stbSmallClassfication" )

    if GetPetitionManager().GetCategory2() != PETITION_CATEGORY_2_INVALID:
        m_pCategory.SelectItem( GetPetitionManager().GetCategory() )
        OnItemSelect( GetPetitionManager().GetCategory() )
        OnItemSelect2( GetPetitionManager().GetCategory2() )
        m_pInput.SetText( GetPetitionManager().GetPetitionContent() )
    else:
        m_pCategory.SelectItem(0)
        SetTextCategory()

    # sig
    m_slotGotFocus = m_pInput.SigGotFocus().Connect( self, CPetitionGui.OnGotFocus )
    m_slotLostFocus = m_pInput.SigLostFocus().Connect( self, CPetitionGui.OnLostFocus )
    m_slotMove = m_pThis.SigMove().Connect( self, CPetitionGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CPetitionGui.OnPaint )

    # Surface들을 위치시키기 위해
    rtScreen = m_pThis.GetScreenRect()
    OnMove(rtScreen.left, rtScreen.top)

    Show(False)

    LinkMsg(g_EventResize)
    LinkMsg(g_EventPetition)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CPetitionGui::Destroy")

    if GetNtlGuiManager().GetGuiManager().GetFocus() == m_pInput:
        GetNtlGuiManager().GetGuiManager().SetFocus( GetNtlGuiManager().GetGuiManager() )

    UnLinkMsg(g_EventResize)
    UnLinkMsg(g_EventPetition)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def EnableControll(self, bEnable) -> "VOID":
    m_pCloseButton .ClickEnable(bEnable)
    m_pCategory .Enable(bEnable)
    m_pCategory2 .Enable(bEnable)
    m_pInput .Enable(bEnable)
    m_pSendButton .ClickEnable(bEnable)

def SetTextCategory(self, iSelect=INVALID_INDEX */) -> "VOID":
    iSelectedIndex = iSelect

    if iSelect == INVALID_INDEX:
        iSelectedIndex = m_pCategory.GetSelectedItemIndex()

    vecTemp = PetitionCategory1To2( iSelectedIndex )

    m_pCategory2.ClearAllItems()

    for i in range(0, vecTemp.size()):
        m_pCategory2.AddItem( GetCategory2Text(vecTemp[i]) )


    pwcText = GetDisplayStringManager().GetString("DST_PETITION_GREAT_CATEGORY")
    pwcText2 = GetCategory1Text(iSelectedIndex)

    m_pCategoryMessage.Format(L"%s : %s", pwcText, pwcText2)
    m_pCategoryMessage2.Clear()

def SetTextCategory2(self, iSelect=INVALID_INDEX */) -> "VOID":
    if iSelect != INVALID_INDEX:
        m_pCategory2.SelectItem(iSelect)

    pwcText = GetDisplayStringManager().GetString("DST_PETITION_SMALL_CATEGORY")
    wstrText2 = m_pCategory2.GetSelectedItemText()

    m_pCategoryMessage2.Format(L"%s : %s", pwcText, wstrText2.c_str())

def GetCategory1Text(self, iSelect) -> "WCHAR":
    match iSelect:
        case PETITION_CATEGORY_1_ACCUSE:
            GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_ACCUSE")
            break
        case PETITION_CATEGORY_1_BUG:
            GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_BUG")
            break
        case PETITION_CATEGORY_1_GAMEINFO:
            GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_GAMEINFO")
            break
        case PETITION_CATEGORY_1_STUCK:
            GetDisplayStringManager().GetString("DST_PETITION_CATEGORY1_STUCK")
            break

    DBO_ASSERT(True, "Not defined petition categoty1: " << iSelect)

    return L""

def GetCategory2Text(self, iSelect) -> "WCHAR":
    match iSelect:
        case PETITION_CATEGORY_2_ACCUSE_AUTOPROGRAM:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_ACCUSE_AUTOPROGRAM")
            break
        case PETITION_CATEGORY_2_ACCUSE_FRAUD:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_ACCUSE_FRAUD")
            break
        case PETITION_CATEGORY_2_ACCUSE_PAPERING:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_ACCUSE_PAPERING")
            break
        case PETITION_CATEGORY_2_BUG_SYSTEM:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_BUG_SYSTEM")
            break
        case PETITION_CATEGORY_2_BUG_GRAPHIC:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_BUG_GRAPHIC")
            break
        case PETITION_CATEGORY_2_BUG_ETC:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_BUG_ETC")
            break
        case PETITION_CATEGORY_2_GAMEINFO:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_GAME_INFO")
            break
        case PETITION_CATEGORY_2_STUCK:
            return GetDisplayStringManager().GetString("DST_PETITION_CATEGORY2_STUCK")
            break
        case PETITION_CATEGORY_2_CANCEL:
            return GetDisplayStringManager().GetString("DST_PETITION_CANCEL_PETITION")
            break

    DBO_ASSERT(True, "Not defined petition categoty2: " << iSelect)

    return L""

def OnClicked_CloseButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_PETITION)
    CDboEventGenerator.PetitionPostEvent(PETITON_CLOSE_DILAOG)

def OnClicked_SendButton(self, pComponent) -> "VOID":
    pwcCharName = Logic_GetAvatarName()
    pwcContent = m_pInput.GetText()
    iSelectedCategory = m_pCategory.GetSelectedItemIndex()
    iSelectedCategory2 = m_pCategory2.GetSelectedItemIndex()

    if iSelectedCategory < 0:
        # 대분류를 선택하십시요
        GetAlarmManager().AlarmMessage("DST_PETITION_CHOICE_GREATE_CATEGORY")
        return

    if iSelectedCategory2 < 0:
        # 소분류를 선택하십시요
        GetAlarmManager().AlarmMessage("DST_PETITION_CHOICE_SMALL_CATEGORY")
        return

    if not pwcContent:
        return

    contentSize = wcslen(pwcContent)

    if contentSize == 0:
        # 내용을 입력하세요
        GetAlarmManager().AlarmMessage("DST_PETITION_INPUT_CONTENT")
        return

    if contentSize > NTL_MAX_SIZE_QUESTION_CONTENT:
        # 내용이 너무 깁니다
        GetAlarmManager().AlarmMessage("DST_PETITION_TOO_LONG_CONTENT")
        return

    if GetPetitionManager().GetPetitionID() == INVALID_PETITIONID:
        if GetDboGlobal().GetChatPacketGenerator().SendPetitionUserInsertReq(pwcCharName, pwcContent, iSelectedCategory, iSelectedCategory2):
            EnableControll(False)
    else:
        if GetDboGlobal().GetChatPacketGenerator().SendPetitionModifyReq(GetPetitionManager().GetPetitionID(), pwcContent, iSelectedCategory, iSelectedCategory2):
            EnableControll(False)

def OnItemSelect(self, nIndex) -> "VOID":
    SetTextCategory(nIndex)

def OnItemSelect2(self, nIndex) -> "VOID":
    SetTextCategory2(nIndex)

def OnGotFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> "VOID":
    GetDboGlobal().GetGameData().bChatMode = False

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_BackPanel.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfCaregoryBack.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfCaregoryBack2.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()
    m_srfCaregoryBack.Render()
    m_srfCaregoryBack2.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CPetitionGui::HandleEvents")

    if msg.Id == g_EventResize:
        Logic_LocateDialog_in_CleintRect(self, True)
    elif msg.Id == g_EventPetition:
        pEvent = SDboEventPetition( msg.pData )

        match pEvent.uiEventType:
            case PETITON_ENABLE_PETITON_GUI:
                EnableControll(True)
                break
            case PETITON_REQUEST_OK:
                case PETITON_MODIFY_OK:
                    pwcContent = m_pInput.GetText()
                    iSelectedCategory = m_pCategory.GetSelectedItemIndex()
                    iSelectedCategory2 = m_pCategory2.GetSelectedItemIndex()

                    GetPetitionManager().SetPetitionContent(iSelectedCategory, iSelectedCategory2, pwcContent)
                    break

    NTL_RETURNVOID()

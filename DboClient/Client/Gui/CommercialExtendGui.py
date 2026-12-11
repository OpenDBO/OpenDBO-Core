# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommercialExtendGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CommercialExtendGui.cpp` (1403 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CommercialExtendGui import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from StageManager import *  # noqa: F403 (it is fine)
from NtlStage import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)

from NtlSobItemAttr import *  # noqa: F403 (it is fine)



def CreateDefaultSetting(self, pAttributeControlSet) -> None:
    m_AttributeControlSet = *pAttributeControlSet
    m_pTargetNtlSobItem = None

def InitShowComponent(self) -> None:
    if SIZE_DEFAULT == m_AttributeControlSet.eSizeMode:
        m_AttributeControlSet.pPanel_pnlPanel2.Show(True)
    else:
        m_AttributeControlSet.pPanel_pnlPanel2.Show(False)

    if DEFAULT_BUTTONS == m_AttributeControlSet.eArrangeMode:
        m_AttributeControlSet.pButt_btnConfirm.Show(True)
        m_AttributeControlSet.pButt_btnBuyDuration.Show(False)
        m_AttributeControlSet.pButt_btnRefillCash.Show(False)
    else:
        m_AttributeControlSet.pButt_btnConfirm.Show(False)
        m_AttributeControlSet.pButt_btnBuyDuration.Show(True)
        m_AttributeControlSet.pButt_btnRefillCash.Show(True)

    #/ 크기 위치 조정
    rect = m_AttributeControlSet.pDialog.GetPosition()
    rect.bottom = rect.top + m_AttributeControlSet.iDefaultWndHeight
    m_AttributeControlSet.pDialog.SetPosition(rect)

    #/ 크기 변경에 따른 하부 component 위치 조정
    iDiff1 = m_AttributeControlSet.pStatic_stbDescript2.GetPosition().top -
    m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top

    iDiff2 = m_AttributeControlSet.pButt_btnConfirm.GetPosition().top -
    m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top

    rect = m_AttributeControlSet.pStatic_stbDescript1.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top - rect.top)
    m_AttributeControlSet.pStatic_stbDescript1.SetPosition(rect)

    rect = m_AttributeControlSet.pStatic_stbDescript2.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top + iDiff1 - rect.top)
    m_AttributeControlSet.pStatic_stbDescript2.SetPosition(rect)


    rect = m_AttributeControlSet.pButt_btnConfirm.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top + iDiff2 - rect.top)
    m_AttributeControlSet.pButt_btnConfirm.SetPosition(rect)

    rect = m_AttributeControlSet.pButt_btnBuyDuration.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top + iDiff2 - rect.top)
    m_AttributeControlSet.pButt_btnBuyDuration.SetPosition(rect)

    rect = m_AttributeControlSet.pButt_btnRefillCash.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top + iDiff2 - rect.top)
    m_AttributeControlSet.pButt_btnRefillCash.SetPosition(rect)

    rect = m_AttributeControlSet.pButt_btnCancel.GetPosition()
    rect.Offset(0, m_AttributeControlSet.iDefaultDescript1Top + iDiff2 - rect.top)
    m_AttributeControlSet.pButt_btnCancel.SetPosition(rect)

    #/ 하부 버튼 횡 위치 조정
    rect = m_AttributeControlSet.pButt_btnCancel.GetPosition()
    iWidth = rect.right - rect.left

    rect.left = m_AttributeControlSet.iDefaultCancelButtLeft
    rect.right = rect.left + iWidth
    m_AttributeControlSet.pButt_btnCancel.SetPosition(rect)

def SetCurrItemInfo(self, pITEM_TBLDAT) -> None:
    pItemAttr = None
    TimeRes: "CRetCaculDayHourMinSecond" = None
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    #/ 남은 사용기간 설정
    pNtlSobItem = Logic_FindInventoryItemMinDurByDurationGroup(pITEM_TBLDAT.dwDurationGroup)

    m_pTargetNtlSobItem = pNtlSobItem

    CDboEventGenerator.SetDurExtendTargetItemOfCommercialExtend( pNtlSobItem )

    if pNtlSobItem:
        pItemAttr = CNtlSobItemAttr( pNtlSobItem.GetSobAttr() )
        Logic_CaculDayHourMinSecond( pItemAttr.GetRemainTime(), TimeRes )

        if TimeRes.uiDay > 0:
            swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s %d%s", TimeRes.uiDay, GetDisplayStringManager().GetString( "DST_DAY" ), TimeRes.uiHour, GetDisplayStringManager().GetString( "DST_TIME" ) )
        else:
            swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s", TimeRes.uiHour, GetDisplayStringManager().GetString( "DST_TIME" ) )
        text[GUI_TEXT_BUFFER_SIZE - 1] = None

        m_AttributeControlSet.pStatic_stbRemainTime.SetText( text )

    #/ 추가 사용기간 설정
    Logic_CaculDayHourMinSecond( pITEM_TBLDAT.dwUseDurationMax, TimeRes )

    if TimeRes.uiDay > 0:
        swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s %d%s", TimeRes.uiDay, GetDisplayStringManager().GetString( "DST_DAY" ), TimeRes.uiHour, GetDisplayStringManager().GetString( "DST_TIME" ) )
    else:
        swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s", TimeRes.uiHour, GetDisplayStringManager().GetString( "DST_TIME" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None
    m_AttributeControlSet.pStatic_stbAddableTime.SetText( text )


def Init(self) -> None:
    InitShowComponent()

    m_AttributeControlSet.pStatic_stbTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_TITLE" ) )
    m_AttributeControlSet.pStatic_stbConsumeGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CONSUME_JENNY" ) )
    m_AttributeControlSet.pStatic_stbMyGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_OWNED_JENNY" ) )
    m_AttributeControlSet.pStatic_stbDescript1.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_EXTEND_Q" ) )
    m_AttributeControlSet.pStatic_stbDescript2.SetText(" ")

def SetCurrItemInfo(self, pITEM_TBLDAT) -> None:
    CCommercialExtendMode.SetCurrItemInfo( pITEM_TBLDAT )

    #/ 소모 제니
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%s%s", Logic_FormatZeni(pITEM_TBLDAT.dwCost), GetDisplayStringManager().GetString( "DST_ZENNY" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None

    m_AttributeControlSet.pStatic_stbConsumeGold.SetText( text )

    #/ 보유 제니
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pSobAvatar.GetSobAttr() )

    swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%s%s", Logic_FormatZeni(pAvatarAttr.m_uiZenny), GetDisplayStringManager().GetString( "DST_ZENNY" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None

    m_AttributeControlSet.pStatic_stbMyGold.SetText( text )

    #/ icon skin 변경
    m_AttributeControlSet.pSurConsumeGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfImageZenny" ) )
    #/ icon skin 변경
    m_AttributeControlSet.pSurMyGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfImageZenny" ) )

    m_uiConsumeGold = pITEM_TBLDAT.dwCost
    m_uiMyGold = pAvatarAttr.m_uiZenny

def ConFirm(self) -> "RwBool":
    #/ 기간 연장  m_pTargetNtlSobItem
    if m_pTargetNtlSobItem:
        if m_uiMyGold < m_uiConsumeGold:
            GetAlarmManager().AlarmMessage( "DST_LACK_OF_ZENNY" )
            return False
        else:
            pItemAttr = CNtlSobItemAttr(m_pTargetNtlSobItem.GetSobAttr())

            GetDboGlobal().GetGamePacketGenerator().SendDurationRenewReq(m_pTargetNtlSobItem.GetSerialID(), pItemAttr.GetItemTbl().tblidx)

            return True

    return False

def Cancel(self) -> None:
    m_pTargetNtlSobItem = None

def CreateDefaultSetting(self, pAttributeControlSet) -> None:
    CCommercialExtendMode.CreateDefaultSetting(pAttributeControlSet)

    m_AttributeControlSet.eSizeMode = SIZE_DETAIL_DESC_DELETED
    m_AttributeControlSet.eArrangeMode = DEFAULT_BUTTONS
    m_AttributeControlSet.iDefaultWndHeight = m_AttributeControlSet.pDialog.GetHeight() -
    m_AttributeControlSet.pInput_opbDescriptDetail.GetHeight()
    m_AttributeControlSet.iDefaultDescript1Top = m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top -
    m_AttributeControlSet.pInput_opbDescriptDetail.GetHeight()
    m_AttributeControlSet.iDefaultCancelButtLeft = m_AttributeControlSet.pButt_btnCancel.GetPosition().left

def Init(self) -> None:
    InitShowComponent()

    m_AttributeControlSet.pStatic_stbTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_TITLE" ) )
    m_AttributeControlSet.pStatic_stbConsumeGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CONSUME_NETPHY" ) )
    m_AttributeControlSet.pStatic_stbMyGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_OWNED_NETPHY" ) )
    m_AttributeControlSet.pStatic_stbDescript1.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_EXTEND_Q" ) )
    m_AttributeControlSet.pStatic_stbDescript2.SetText(" ")

def SetCurrItemInfo(self, pITEM_TBLDAT) -> None:
    CCommercialExtendMode.SetCurrItemInfo( pITEM_TBLDAT )

    #/ 소모 넷피
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%s%s", Logic_FormatZeni(pITEM_TBLDAT.CommonPoint), GetDisplayStringManager().GetString( "DST_NETPY" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None

    m_AttributeControlSet.pStatic_stbConsumeGold.SetText( text )

    #/ 보유 넷피
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pSobAvatar.GetSobAttr() )

    swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%s%s", Logic_FormatZeni(pAvatarAttr.m_dwNetPy), GetDisplayStringManager().GetString( "DST_NETPY" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None

    m_AttributeControlSet.pStatic_stbMyGold.SetText( text )

    #/ icon skin 변경
    m_AttributeControlSet.pSurConsumeGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfPannelNetpy" ) )
    #/ icon skin 변경
    m_AttributeControlSet.pSurMyGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfPannelNetpy" ) )

    m_uiConsumeGold = pITEM_TBLDAT.CommonPoint
    m_uiMyGold = pAvatarAttr.m_dwNetPy


def ConFirm(self) -> "RwBool":
    #/ 기간 연장  m_pTargetNtlSobItem
    if m_pTargetNtlSobItem:
        if m_uiMyGold < m_uiConsumeGold:
            GetAlarmManager().AlarmMessage( "DST_LACK_OF_NETPY" )
            return False
        else:
            pItemAttr = CNtlSobItemAttr(m_pTargetNtlSobItem.GetSobAttr())

            GetDboGlobal().GetGamePacketGenerator().SendDurationRenewReq(m_pTargetNtlSobItem.GetSerialID(), pItemAttr.GetItemTbl().tblidx)

            return True

    return False

def Cancel(self) -> None:
    m_pTargetNtlSobItem = None

def CreateDefaultSetting(self, pAttributeControlSet) -> None:
    CCommercialExtendMode.CreateDefaultSetting(pAttributeControlSet)

    m_AttributeControlSet.eSizeMode = SIZE_DETAIL_DESC_DELETED
    m_AttributeControlSet.eArrangeMode = DEFAULT_BUTTONS
    m_AttributeControlSet.iDefaultWndHeight = m_AttributeControlSet.pDialog.GetHeight() -
    m_AttributeControlSet.pInput_opbDescriptDetail.GetHeight()
    m_AttributeControlSet.iDefaultDescript1Top = m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top -
    m_AttributeControlSet.pInput_opbDescriptDetail.GetHeight()
    m_AttributeControlSet.iDefaultCancelButtLeft = m_AttributeControlSet.pButt_btnCancel.GetPosition().left

def Init(self) -> None:
    InitShowComponent()

    m_AttributeControlSet.pStatic_stbTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_TITLE" ) )
    m_AttributeControlSet.pStatic_stbConsumeGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CONSUME_CASH" ) )
    m_AttributeControlSet.pStatic_stbMyGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_OWNED_CASH" ) )

    pStr = GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_EXTEND_Q ")
    #/ Consumption
    text = [None] * 41  # was WCHAR[41]
    swprintf_s( text, 41, L"%s", pStr )
    m_AttributeControlSet.pStatic_stbDescript1.SetText( text )

    m_AttributeControlSet.pInput_opbDescriptDetail.Clear()
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC1" ) )
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC2" ) )
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC3" ) )

def SetCurrItemInfo(self, pITEM_TBLDAT) -> None:
    CCommercialExtendMode.SetCurrItemInfo( pITEM_TBLDAT )
    #/ Cash는 아직 미완성	///미구현

    #/ 소모 Cash
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s", pITEM_TBLDAT.CommonPoint, GetDisplayStringManager().GetString( "DST_CASH" ) )
    text[GUI_TEXT_BUFFER_SIZE - 1] = None

    m_AttributeControlSet.pStatic_stbConsumeGold.SetText( text )

    #/ 보유 넷피
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pSobAvatar.GetSobAttr() )
    #/ Cash는 아직 미완성
    #swprintf_s( text, GUI_TEXT_BUFFER_SIZE, L"%d%s", pAvatarAttr->m_dwNetPy, GetDisplayStringManager()->GetString( DST_CASH ) );
    #text[GUI_TEXT_BUFFER_SIZE - 1] = NULL;

    #m_AttributeControlSet.pStatic_stbMyGold->SetText( text );
    m_AttributeControlSet.pStatic_stbMyGold.SetText( " " )

    #/ icon skin 변경
    m_AttributeControlSet.pSurConsumeGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfPannelCash" ) )
    #/ icon skin 변경
    m_AttributeControlSet.pSurMyGoldIcon.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfPannelCash" ) )


def ConFirm(self) -> "RwBool":
    return False

def Cancel(self) -> None:
    pass  # TODO(snake): port the rest of this

def Buy(self) -> None:
    #/ CCommercialExtendCashBuyMode로
    CDboEventGenerator.ChangeCommercialExtendmode( CCommercialExtendGui.CASH_BUY )

def Refill(self) -> None:
    pass  # TODO(snake): port the rest of this
    #/ 캐쉬충전창............  web연동	///미구현


def CreateDefaultSetting(self, pAttributeControlSet) -> None:
    CCommercialExtendMode.CreateDefaultSetting(pAttributeControlSet)

    m_AttributeControlSet.eSizeMode = SIZE_DEFAULT
    m_AttributeControlSet.eArrangeMode = CASH_EXTEND_BUTTONS
    m_AttributeControlSet.iDefaultWndHeight = m_AttributeControlSet.pDialog.GetHeight()
    m_AttributeControlSet.iDefaultDescript1Top = m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top

    iDiff = m_AttributeControlSet.pButt_btnRefillCash.GetPosition().left -
    m_AttributeControlSet.pButt_btnBuyDuration.GetPosition().right

    m_AttributeControlSet.iDefaultCancelButtLeft = m_AttributeControlSet.pButt_btnRefillCash.GetPosition().right
    + iDiff

def Init(self) -> None:
    InitShowComponent()

    m_AttributeControlSet.pStatic_stbTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMITED_ITEM_BUY_TITLE" ) )
    m_AttributeControlSet.pStatic_stbConsumeGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CONSUME_CASH" ) )
    m_AttributeControlSet.pStatic_stbMyGoldTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_OWNED_CASH" ) )

    m_AttributeControlSet.pStatic_stbDescript1.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_BUY_Q1" ) )
    m_AttributeControlSet.pStatic_stbDescript2.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_BUY_Q2" ) )

    m_AttributeControlSet.pInput_opbDescriptDetail.Clear()
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC1" ) )
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC2" ) )
    m_AttributeControlSet.pInput_opbDescriptDetail.AddText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_CASH_BUY_WARN_DESC3" ) )

def SetCurrItemInfo(self, pITEM_TBLDAT) -> None:
    CCommercialExtendMode.SetCurrItemInfo( pITEM_TBLDAT )

    #/ Cash는 아직 미완성	///미구현

def ConFirm(self) -> "RwBool":
    #/ 기간 연장  m_pTargetNtlSobItem
    if m_pTargetNtlSobItem:
        if m_uiMyGold < m_uiConsumeGold:
            GetAlarmManager().AlarmMessage( "DST_LACK_OF_CASH" )
            return False
        else:
            pItemAttr = CNtlSobItemAttr(m_pTargetNtlSobItem.GetSobAttr())

            GetDboGlobal().GetGamePacketGenerator().SendDurationRenewReq( m_pTargetNtlSobItem.GetSerialID(), pItemAttr.GetItemTbl().tblidx)

            return True

    return False

def Cancel(self) -> None:
    m_pTargetNtlSobItem = None

def CreateDefaultSetting(self, pAttributeControlSet) -> None:
    CCommercialExtendMode.CreateDefaultSetting(pAttributeControlSet)

    m_AttributeControlSet.eSizeMode = SIZE_DEFAULT
    m_AttributeControlSet.eArrangeMode = DEFAULT_BUTTONS
    m_AttributeControlSet.iDefaultWndHeight = m_AttributeControlSet.pDialog.GetHeight()
    m_AttributeControlSet.iDefaultDescript1Top = m_AttributeControlSet.pStatic_stbDescript1.GetPosition().top
    m_AttributeControlSet.iDefaultCancelButtLeft = m_AttributeControlSet.pButt_btnCancel.GetPosition().left

#/////////////////////////////////////// CCommercialExtendGui !!!!!!
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    m_pCurrITEM_TBLDA = None
    m_pTargetNtlSobItem = None  #/ 기간연장을 위한 item의 정보 ref

def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CCommercialExtendGui::Create" )
    #return FALSE;
    # Load window
    if not CNtlPLGui.Create("", "gui\\CommercialExtend.srf", "gui\\CommercialExtend.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pStatic_stbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pPanel_pnlItemButt = (gui.CPanel*)GetComponent("pnlItemButt")
    m_pStatic_stbRemainTimeTitle= (gui.CStaticBox*)GetComponent("stbRemainTimeTitle")
    m_pStatic_stbAddableTimeTitle= (gui.CStaticBox*)GetComponent("stbAddableTimeTitle")
    m_pStatic_stbConsumeGoldTitle= (gui.CStaticBox*)GetComponent("stbConsumeGoldTitle")
    m_pStatic_stbMyGoldTitle = (gui.CStaticBox*)GetComponent("stbMyGoldTitle")
    m_pStatic_stbRemainTime = (gui.CStaticBox*)GetComponent("stbRemainTime")
    m_pStatic_stbAddableTime = (gui.CStaticBox*)GetComponent("stbAddableTime")
    m_pStatic_stbConsumeGold = (gui.CStaticBox*)GetComponent("stbConsumeGold")
    m_pPanel_pnlPanelConsumeGoldIcon = (gui.CPanel*)GetComponent("pnlPanelConsumeGoldIcon")
    m_pStatic_stbMyGold = (gui.CStaticBox*)GetComponent("stbMyGold")
    m_pPanel_pnlPanelMyGoldIcon = (gui.CPanel*)GetComponent("pnlPanelMyGoldIcon")

    m_pPanel_pnlPanel2 = (gui.CPanel*)GetComponent("pnlPanel2")
    m_pInput_opbDescriptDetail = (gui.COutputBox*)GetComponent("opbDescriptDetail")

    m_pPanel_pnlPanelName = (gui.CPanel*)GetComponent("pnlPanelName")
    m_pStatic_stbItemName = (gui.CStaticBox*)GetComponent("stbItemName")
    m_pStatic_stbDescript1 = (gui.CStaticBox*)GetComponent("stbDescript1")
    m_pStatic_stbDescript2 = (gui.CStaticBox*)GetComponent("stbDescript2")
    m_pButt_btnConfirm = (gui.CButton*)GetComponent("btnConfirm")
    m_pButt_btnCancel = (gui.CButton*)GetComponent("btnCancel")
    m_pButt_btnBuyDuration = (gui.CButton*)GetComponent("btnBuyDuration")
    m_pButt_btnRefillCash = (gui.CButton*)GetComponent("btnRefillCash")
    m_pButt_btnClose = (gui.CButton*)GetComponent("btnClose")

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    # Signal
    m_slotGotFocus_pnlItemButt = m_pPanel_pnlItemButt.SigMouseEnter().Connect(self, CCommercialExtendGui.OnMouseEnter_pnlItemButt)
    m_slotLostFocus_pnlItemButt = m_pPanel_pnlItemButt.SigMouseLeave().Connect(self, CCommercialExtendGui.OnMouseLeave_pnlItemButt)
    m_slotClicked_btnConfirm = m_pButt_btnConfirm.SigClicked().Connect(self, CCommercialExtendGui.OnClicked_btnConfirm)
    m_slotClicked_btnCancel = m_pButt_btnCancel.SigClicked().Connect(self, CCommercialExtendGui.OnClicked_btnCancel)
    m_slotClicked_btnBuyDuration= m_pButt_btnBuyDuration.SigClicked().Connect(self, CCommercialExtendGui.OnClicked_btnBuyDuration)
    m_slotClicked_btnRefillCash = m_pButt_btnRefillCash.SigClicked().Connect(self, CCommercialExtendGui.OnClicked_btnRefillCash)
    m_slotClicked_btnClose = m_pButt_btnClose.SigClicked().Connect(self, CCommercialExtendGui.OnClicked_btnClose)
    m_slotPaint_dlgMain = m_pThis.SigPaint().Connect( self, CCommercialExtendGui.OnPaint )
    m_slotMove_dlgMain = m_pThis.SigMove().Connect( self, CCommercialExtendGui.OnMove )

    #
    m_pArrayCommercialExtendMode[ZENNY_EXTEND] = NTL_NEW CCommercialExtendZennyMode
    m_pArrayCommercialExtendMode[NETPY_EXTEND] = NTL_NEW CCommercialExtendNetphyMode
    m_pArrayCommercialExtendMode[CASH_EXTEND] = NTL_NEW CCommercialExtendCashMode
    m_pArrayCommercialExtendMode[CASH_BUY] = NTL_NEW CCommercialExtendCashBuyMode

    AttributeControlSet: "CCommercialExtendMode.CAttributeControlSet" = None
    AttributeControlSet.pDialog = m_pThis
    AttributeControlSet.pStatic_stbTitle = m_pStatic_stbTitle
    AttributeControlSet.pStatic_stbConsumeGoldTitle = m_pStatic_stbConsumeGoldTitle
    AttributeControlSet.pStatic_stbMyGoldTitle = m_pStatic_stbMyGoldTitle
    AttributeControlSet.pSurConsumeGoldIcon = m_surConsumeGoldIcon
    AttributeControlSet.pSurMyGoldIcon = m_surMyGoldIcon
    AttributeControlSet.pPanel_pnlPanel2 = m_pPanel_pnlPanel2
    AttributeControlSet.pInput_opbDescriptDetail = m_pInput_opbDescriptDetail
    AttributeControlSet.pStatic_stbDescript1 = m_pStatic_stbDescript1
    AttributeControlSet.pStatic_stbDescript2 = m_pStatic_stbDescript2
    AttributeControlSet.pButt_btnConfirm = m_pButt_btnConfirm
    AttributeControlSet.pButt_btnBuyDuration = m_pButt_btnBuyDuration
    AttributeControlSet.pButt_btnRefillCash = m_pButt_btnRefillCash
    AttributeControlSet.pButt_btnCancel = m_pButt_btnCancel
    AttributeControlSet.pStatic_stbRemainTime = m_pStatic_stbRemainTime
    AttributeControlSet.pStatic_stbAddableTime = m_pStatic_stbAddableTime
    AttributeControlSet.pStatic_stbConsumeGold = m_pStatic_stbConsumeGold
    AttributeControlSet.pStatic_stbMyGold = m_pStatic_stbMyGold

    for i in range(0, NUM_EXTEND_MODE):
        m_pArrayCommercialExtendMode[i].CreateDefaultSetting(AttributeControlSet)

    ChangeExtendMode( CASH_EXTEND )

    m_surEnterSlot.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_DialogSurface.SetType(CWindowby3.WT_HORIZONTAL)
    m_DialogSurface.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfDialogTop" ) )
    m_DialogSurface.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfDialogBoddy" ) )
    m_DialogSurface.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommercialExtend.srf", "srfDialogBottom" ) )

    m_pButt_btnConfirm.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_OK" ) )
    m_pButt_btnCancel.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_CANCEL" ) )
    m_pButt_btnBuyDuration.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_BUY_DURATION" ) )
    m_pButt_btnRefillCash.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_REFILL_CASH" ) )
    m_pStatic_stbRemainTimeTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_REMIAN_TIME" ) )
    m_pStatic_stbAddableTimeTitle.SetText( GetDisplayStringManager().GetString( "DST_COMMERCIAL_USE_TERM_LIMETED_ITEM_ADD_TIME" ) )

    UpdateSurfacePos()
    SwitchDialog( False )

    LinkMsg( g_EventCommercialExtendCommand, 0 )
    LinkMsg(g_EventMsgBoxResult, 0)

    #// Update 연결
    #GetNtlGuiManager()->AddUpdateFunc( this );	/// 기간 update

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CCommercialExtendGui::Destroy" )
    #return;
    for i in range(0, NUM_EXTEND_MODE):
        NTL_DELETE( m_pArrayCommercialExtendMode[i] )

    #GetNtlGuiManager()->RemoveUpdateFunc( this );

    UnLinkMsg( g_EventCommercialExtendCommand )
    UnLinkMsg( g_EventMsgBoxResult )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def UpdateSurfacePos(self) -> "VOID":
    rtScreen = m_pPanel_pnlItemButt.GetScreenRect()
    m_surEnterSlot.SetRect( rtScreen.left, rtScreen.top, rtScreen.right, rtScreen.bottom )
    m_surItemIconSlot.SetRect( rtScreen.left, rtScreen.top, rtScreen.right, rtScreen.bottom )

    rtScreen = m_pPanel_pnlPanelConsumeGoldIcon.GetScreenRect()
    m_surConsumeGoldIcon.SetRect( rtScreen.left, rtScreen.top, rtScreen.right, rtScreen.bottom )

    rtScreen = m_pPanel_pnlPanelMyGoldIcon.GetScreenRect()
    m_surMyGoldIcon.SetRect( rtScreen.left, rtScreen.top, rtScreen.right, rtScreen.bottom )

    rtScreen = m_pThis.GetScreenRect()
    m_DialogSurface.SetRect( rtScreen )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        UpdateSurfacePos()

    m_surEnterSlot.Show( False )

    if bOpen == False and m_pTargetNtlSobItem != None:
        CDboEventGenerator.EnableItemIcon(True, PLACE_BAG, m_pTargetNtlSobItem.GetItemSlotIdx(), m_pTargetNtlSobItem.GetParentItemSlotIdx())

        m_pTargetNtlSobItem = None

    Show(bOpen)

    return 1

def OpenDialog(self) -> "VOID":
    SwitchDialog( True )

def OpenDialog(self, eMode, pITEM_TBLDAT, uiItemIdx) -> "VOID":
    if NUM_EXTEND_MODE == eMode:  #/ open시엔 내부 계산 mode
        if None == pITEM_TBLDAT:
            if INVALID_TBLIDX == uiItemIdx:  #/ 미리 setting된 item
                uiItemIdx = m_uiDurItemIdx

            pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(uiItemIdx)

        if None == pITEM_TBLDAT:
            return

        # 기간제 검사
        if False == Logic_IsTimeLimitItem( pITEM_TBLDAT ):
            return

        eMode = (CCommercialExtendGui.GUI_EXTEND_MODE) Logic_ItemGetGUI_EXTEND_MODEByCommonPointType( pITEM_TBLDAT.byCommonPointType )

    ChangeExtendMode(eMode)

    if pITEM_TBLDAT:
        SetCurrItemTbl( pITEM_TBLDAT )
        m_uiDurItemIdx = pITEM_TBLDAT.tblidx
    else:
        if INVALID_TBLIDX == uiItemIdx:
            SetCurrItemTbl( m_uiDurItemIdx )  #/ 미리 setting된 item
        else:
            SetCurrItemTbl( uiItemIdx )
            m_uiDurItemIdx = uiItemIdx

    OpenDialog()

def StartBuyDurItemProcessCommonForItem(self, uiItemIdx) -> "sITEM_TBLDAT":
    #/ 기간제 item 구매 시작 event를 받으면 실행....  entry point
    # Work Flow
    #
    #	MBW_BUY_DUR_ITEM --->  MBW_DUR_ITEM_EXTEND			--------->    CCommercialExtendGui
    #				|	  |->  MBW_DUR_ITEM_BAG_EXTEND      ----|
    #			    |					 |
    #				|------------------------->   MBW_BUY_DUR_ITEM_CONFIRM
    #
    #  GetDialogManager()->OpenDialog( DIALOG_DURATION_EXTEND_CONFIRM );
    #
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(uiItemIdx)

    if None == pITEM_TBLDAT or False == Logic_IsTimeLimitItem( pITEM_TBLDAT ):
        return None

    #/ change
    ChangeExtendMode( (CCommercialExtendGui.GUI_EXTEND_MODE) Logic_ItemGetGUI_EXTEND_MODEByCommonPointType( pITEM_TBLDAT.byCommonPointType ))
    #/ item set
    SetCurrItemTbl( pITEM_TBLDAT )

    return pITEM_TBLDAT

def StartBuyDurItemProcessNPC(self, uiItemIdx, uiNPCSerial, ShopBuyCart) -> "VOID":
    pITEM_TBLDAT = StartBuyDurItemProcessCommonForItem( uiItemIdx )

    if pITEM_TBLDAT:
        if CCommercialExtendGui.ZENNY_EXTEND == m_eCurrExtendGuiMode:
            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

            GetAlarmManager().FormattedAlarmMessage("DST_COMMERCIAL_MB_DIRECT_BUY_MSG", False, None, pItemTextTable.GetText(pITEM_TBLDAT.Name).c_str(), pITEM_TBLDAT.dwCost)

        m_NetSendData.DataSendBuyDurItemNPC.m_uiNPCSerial = uiNPCSerial
        m_NetSendData.DataSendBuyDurItemNPC.m_ShopBuyCart = ShopBuyCart

def StartBuyDurItemProcessNetpy(self, uiItemIdx, uiMerchantTblidx, byMerchanSlotPos) -> "VOID":
    pITEM_TBLDAT = StartBuyDurItemProcessCommonForItem( uiItemIdx )

    if pITEM_TBLDAT:
        if CCommercialExtendGui.NETPY_EXTEND == m_eCurrExtendGuiMode:
            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

            GetAlarmManager().FormattedAlarmMessage("DST_COMMERCIAL_MB_DIRECT_BUY_NETPY_MSG", False, None, pItemTextTable.GetText(pITEM_TBLDAT.Name).c_str(), pITEM_TBLDAT.CommonPoint)

        m_NetSendData.DataSendBuyDurItemNetpy.m_uiMerchantTblidx = uiMerchantTblidx
        m_NetSendData.DataSendBuyDurItemNetpy.m_byMerchanSlotPos = byMerchanSlotPos

def StartMoveDurItemProcessCash(self, uiItemIdx, uiProductId) -> "VOID":
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(uiItemIdx)

    if None == pITEM_TBLDAT or False == Logic_IsTimeLimitItem( pITEM_TBLDAT ):
        return

    m_NetSendData.DataSendMoveDurItemFromYardrat.m_uiProductId = uiProductId

    #/ change
    ChangeExtendMode( (CCommercialExtendGui.GUI_EXTEND_MODE) Logic_ItemGetGUI_EXTEND_MODEByCommonPointType( pITEM_TBLDAT.byCommonPointType ))
    #/ item set
    SetCurrItemTbl( pITEM_TBLDAT )
    if CCommercialExtendGui.CASH_EXTEND == m_eCurrExtendGuiMode or CCommercialExtendGui.CASH_BUY == m_eCurrExtendGuiMode:
        GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_ITEM_TAKE_CONFIRM_MSG")

def NetSendBuyDurItemNPC(self) -> "VOID":
    pShopBuyCartarray = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]

    memset( pShopBuyCartarray, None, len(sSHOP_BUY_CART*)*NTL_MAX_BUY_SHOPPING_CART )
    pShopBuyCartarray[0] = m_NetSendData.DataSendBuyDurItemNPC.m_ShopBuyCart

    GetDboGlobal().GetGamePacketGenerator().SendNPCShopBuy(m_NetSendData.DataSendBuyDurItemNPC.m_uiNPCSerial, pShopBuyCartarray)

def NetSendBuyDurItemNetpy(self) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendDurationItemBuyReq( m_NetSendData.DataSendBuyDurItemNetpy.m_uiMerchantTblidx, m_NetSendData.DataSendBuyDurItemNetpy.m_byMerchanSlotPos )

def NetSendMoveDurItemFromYardrat(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def SetDurationItem(self, uiItemIdx) -> "VOID":
    m_uiDurItemIdx = uiItemIdx

def SetExtendTargetItem(self, pNtlSobItem) -> "VOID":
    m_pTargetNtlSobItem = pNtlSobItem

def SetCurrItemTbl(self, uiItemIdx) -> "VOID":
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(uiItemIdx)
    #Logic_GetItemDataFromTable
    SetCurrItemTbl( pITEM_TBLDAT )

def SetCurrItemTbl(self, pITEM_TBLDAT) -> "VOID":
    m_pCurrITEM_TBLDA = pITEM_TBLDAT

    m_surItemIconSlot.Show( False )

    if pITEM_TBLDAT:  #/ icon setting
        uiColor = Logic_GetItemRankColor( pITEM_TBLDAT.byRank )

        m_pStatic_stbItemName.SetColor( GetRValue(uiColor), GetGValue(uiColor), GetBValue(uiColor) )

        pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

        m_pStatic_stbItemName.SetText(pItemTextTable.GetText(pITEM_TBLDAT.Name).c_str())

        if True == Logic_IsTimeLimitItem( pITEM_TBLDAT ):  #/ 기간제일때만
            m_pArrayCommercialExtendMode[m_eCurrExtendGuiMode].SetCurrItemInfo( pITEM_TBLDAT )

        SetIcon( pITEM_TBLDAT.szIcon_Name )

        m_surItemIconSlot.Show( True )

def SetIcon(self, pcIconName) -> "RwBool":
    if not pcIconName or strlen(pcIconName) == 0:
        DBO_FAIL("Icon name is wrong")
        return False

    m_surItemIconSlot.SetTexture(Logic_CreateTexture(pcIconName))
    #m_pPanel_pnlItemButt.ChangeTexture( 0, pcIconName );

    return True

def ChangeExtendMode(self, eMode) -> "VOID":
    m_eCurrExtendGuiMode = eMode
    m_pArrayCommercialExtendMode[m_eCurrExtendGuiMode].Init()
    UpdateSurfacePos()

def OnMouseEnter_pnlItemButt(self, pComponent) -> "VOID":
    #/ item tooltip show true
    if m_pCurrITEM_TBLDA:
        rtScreen = m_pThis.GetScreenRect()
        rect = m_pPanel_pnlItemButt.GetPosition()
        nX = rect.left + rtScreen.left
        nY = rect.top + rtScreen.top

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, nX, nY, m_pCurrITEM_TBLDA, DIALOG_DURATION_EXTEND_CONFIRM )

    m_surEnterSlot.Show( True )

def OnMouseLeave_pnlItemButt(self, pComponent) -> "VOID":
    #/ item tooltip show false
    GetInfoWndManager().ShowInfoWindow( False )

    m_surEnterSlot.Show( False )

def OnClicked_btnConfirm(self, pComponent) -> "VOID":
    if True == m_pArrayCommercialExtendMode[m_eCurrExtendGuiMode].ConFirm():
        SwitchDialog(False)

def OnClicked_btnCancel(self, pComponent) -> "VOID":
    m_pArrayCommercialExtendMode[m_eCurrExtendGuiMode].Cancel()
    SwitchDialog( False )

def OnClicked_btnBuyDuration(self, pComponent) -> "VOID":
    if CASH_EXTEND == m_eCurrExtendGuiMode:
        (m_pArrayCommercialExtendMode[CASH_EXTEND]).Buy()

def OnClicked_btnRefillCash(self, pComponent) -> "VOID":
    if CASH_EXTEND == m_eCurrExtendGuiMode:
        (m_pArrayCommercialExtendMode[CASH_EXTEND]).Refill()

def OnClicked_btnClose(self, pComponent) -> "VOID":
    OnClicked_btnCancel( None )

def OnPaint(self, arg1) -> "VOID":
    m_DialogSurface.Render()

    m_surConsumeGoldIcon.Render()  # 텍스처 바뀔 수 있음
    m_surMyGoldIcon.Render()  # 텍스처 바뀔 수 있음

    m_surItemIconSlot.Render()
    m_surEnterSlot.Render()

def OnMove(self, nX, nY) -> "VOID":
    UpdateSurfacePos()


#/////////////////////////////////////// HandleEvents  !!!!!!
def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventCommercialExtendCommand:
        pData = SDboEventCommercialExtendCommand( msg.pData )

        if eSTART_PROCESS_BUY_NPC_DURATION_ITEM == pData.eCommandType:
            pExData = pData.pData

            StartBuyDurItemProcessNPC( pExData.uiItemIdx, pExData.uiNPCSerial, pExData.ShopBuyCart)

        elif eSTART_PROCESS_BUY_NETPY_DURATION_ITEM == pData.eCommandType:
            pExData = pData.pData

            StartBuyDurItemProcessNetpy( pExData.uiItemIdx, pExData.uiMerchantTblidx, pExData.byMerchanSlotPos)
        elif eSTART_PROCESS_MOVE_DURATION_ITEM == pData.eCommandType:
            pExData = pData.pData

            StartMoveDurItemProcessCash( pExData.uiItemIdx, pExData.uiProductId )

        elif eSET_DURATION_ITEM == pData.eCommandType:
            pExData = pData.pData

            SetDurationItem( *pExData )
        elif eSET_DURATION_EXTEND_TARGET_ITEM == pData.eCommandType:
            SetExtendTargetItem( pData.pData )
        elif eCHANGE_COMMERCIALEXTEND_MODE == pData.eCommandType:
            pExData = pData.pData

            ChangeExtendMode( (CCommercialExtendGui.GUI_EXTEND_MODE)*pExData )
        elif eOPEN_COMMERCIALEXTEND_DIALOG == pData.eCommandType:
            pExData = pData.pData
            eMode: "GUI_EXTEND_MODE" = None

            if -1 == pExData.iMode:
                eMode = NUM_EXTEND_MODE
            else:
                eMode = (CCommercialExtendGui.GUI_EXTEND_MODE)pExData.iMode

            OpenDialog( eMode, None, pExData.uiItemIdx )
        elif eSUMMON_MASCOT == pData.eCommandType:
            pExData = pData.pData

            SummonMascot(pExData.index)
        elif eUNSUMMON_MASCOT == pData.eCommandType:
            pExData = pData.pData

            UnSummonMascot(pExData.index)
        elif eDELETE_MASCOT == pData.eCommandType:
            pExData = pData.pData

            DeleteMascot(pExData.index)
        elif eWAGU_EXCUTE == pData.eCommandType:
            pExData = pData.pData

            WaguExcute(pExData.Type, pExData.Count, pExData.MachineIndex, pExData.NeedCoin)
        elif eWAGU_EXCUTE_RES == pData.eCommandType:
            WaguExcuteRes()
    elif msg.Id == g_EventMsgBoxResult:
        HandleEventsSubMsgBox( msg )


def HandleEventsSubMsgBox(self, msg) -> "VOID":
    pEvent = SDboEventMsgBoxResult(msg.pData)

    if pEvent.strID == "DST_COMMERCIAL_MB_DIRECT_BUY_MSG":
        if pEvent.eResult == MBR_OK:
            match m_eCurrExtendGuiMode:
                case CCommercialExtendGui::  #/ Purchase of NPC Stores
                    ZENNY_EXTEND:
                        pass  # TODO(snake): port the rest of this
                    if m_pTargetNtlSobItem:  #/ 인벤에 같은 Duration_group의 item 존재하는지 검사(StartBuyDurItemProcess서 완료)
                        pItemAttr = CNtlSobItemAttr( m_pTargetNtlSobItem.GetSobAttr() )

                        if None == pItemAttr:
                            break

                        if pItemAttr and pItemAttr.GetItemTbl():
                            if ITEM_TYPE_BAG == pItemAttr.GetItemTbl().byItem_Type:
                                GetAlarmManager().AlarmMessage("DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION")
                            else:
                                NetSendBuyDurItemNPC()  # disable this once "DST_COMMERCIAL_MB_ITEM_BUY_MSG" works fine
                                #	GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_MSG");
                    else:
                        NetSendBuyDurItemNPC()
                        #	GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG");
                break
    elif pEvent.strID == "DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION":
        OpenDialog()
    # else if (pEvent->strID == "DST_COMMERCIAL_MB_ITEM_BUY_MSG")
    # {
    # if (pEvent->eResult == MBR_OK)
    # OpenDialog();
    # }
    #else if (pEvent->strID == "DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG")
    #{
    #	if (pEvent->eResult == MBR_OK)
    #	{
    #		switch (m_eCurrExtendGuiMode)
    #		{
    #			case CCommercialExtendGui::ZENNY_EXTEND:	/// buy from npc
    #			{
    #				NetSendBuyDurItemNPC();
    #			}
    #			break;
    #			/*case CCommercialExtendGui::NETPY_EXTEND:	/// buy netpy
    #				NetSendBuyDurItemNetpy();
    #				break;
    #			case CCommercialExtendGui::CASH_EXTEND:		/// buy cash shop
    #			case CCommercialExtendGui::CASH_BUY:
    #				NetSendMoveDurItemFromYardrat();
    #				break;*/
    #		}
    #	}
    #}

    elif pEvent.strID == "DST_COMMERCIAL_MB_USE_TERM_LIMETED_ITEM_MSG":
        data = pEvent.pData

        CDboEventGenerator.EnableItemIcon(True, data.sItemInfo.ePlace, data.sItemInfo.nSlotIdx, data.sItemInfo.nPlaceIdx)

        if pEvent.eResult == MBR_OK:
            pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(data.sItemInfo.hSerial))
            if pItem:
                pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                if pItemAttr:
                    pITEM_TBLDAT = pItemAttr.GetItemTbl()
                    if pITEM_TBLDAT:
                        CDboEventGenerator.OpenCommercialExtendGui( Logic_ItemGetGUI_EXTEND_MODEByCommonPointType( pITEM_TBLDAT.byCommonPointType ), pITEM_TBLDAT.tblidx )
    elif pEvent.strID == "DST_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM_MSG":
        data = pEvent.pData

        if pEvent.eResult == MBR_OK:
            pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(data.sItemInfo.hSerial))
            if pItem:
                pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                if pItemAttr:
                    pITEM_TBLDAT = pItemAttr.GetItemTbl()
                    if pITEM_TBLDAT:
                        CDboEventGenerator.OpenCommercialExtendGui( Logic_ItemGetGUI_EXTEND_MODEByCommonPointType(pITEM_TBLDAT.byCommonPointType), pITEM_TBLDAT.tblidx)
    elif pEvent.strID == "DST_RECALL_START_MASCOT_MB_CONFIRM":
        if pEvent.eResult == MBR_OK:
            NetSendMascotSummon()
    elif pEvent.strID == "DST_RECALL_STOP_MASCOT_MB_CONFIRM":
        if pEvent.eResult == MBR_OK:
            NetSendMascotUnSummon()
    elif pEvent.strID == "DST_MASCOT_DELETE_MB_CONFIRM":
        if pEvent.eResult == MBR_OK:
            NetSendMascotDelete()
    elif pEvent.strID == "DST_WAGU_ITEM_ASK_EXCUTE_BUNCH_WP" or pEvent.strID == "DST_WAGU_ITEM_ASK_EXCUTE_WP" or pEvent.strID == "DST_WAGU_ITEM_ASK_EXCUTE_BUNCH" or pEvent.strID == "DST_WAGU_ITEM_ASK_EXCUTE":
        if pEvent.eResult == MBR_OK:
            NetSendWaguMachinesExcute(m_NetSendData.DataSendWaguExcute.m_Count, m_NetSendData.DataSendWaguExcute.m_Index)

    # TO DO

    #	switch (pEvent->uiWorkId)
    #	{
    #	case MBW_COMMERCIAL_MB_UPDATE_TERM_LIMETED_ITEM:	/// inven에서 아이템 연장시 메시지박스 처리
    #		{
    #			// peessi : 현재는 그냥 아이템을 유효화 하지만, 이후 여기서는 취소할때만 유효화 ok시 연장창 생성, 아이템 연장창을 닫을때 유효화.
    #			if( pEvent->eResult == MBR_OK )	/// 20090820 woosung_test
    #			{
    #				// 유효기간 연장창 열기.
    #				CNtlSobItem* pItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( pEvent->pData->sItemDeleteInfo.hSerial ) );
    #				if( pItem )
    #				{
    #					CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pItem->GetSobAttr() );
    #					if( pItemAttr )
    #					{
    #						sITEM_TBLDAT* pITEM_TBLDAT = pItemAttr->GetItemTbl();
    #						if( pITEM_TBLDAT )
    #						{
    #							CDboEventGenerator::OpenCommercialExtendGui(
    #								Logic_ItemGetGUI_EXTEND_MODEByCommonPointType( pITEM_TBLDAT->byCommonPointType ), /// OR  INVALID_TBLIDX
    #								pITEM_TBLDAT->tblidx );
    #						}
    #					}
    #				}
    #			}
    #			//else
    #			CDboEventGenerator::EnableItemIcon( TRUE, pEvent->pData->sItemDeleteInfo.ePlace, pEvent->pData->sItemDeleteInfo.nSlotIdx, pEvent->pData->sItemDeleteInfo.nPlaceIdx );
    #		}
    #		break;
    #
    #/// NPC, Netpy Shop
    #	case MBW_COMMERCIAL_MB_DIRECT_BUY:			// 기간제아이템 구매 시작(엔트리 포인트)  DST_COMMERCIAL_MB_DIRECT_BUY_MSG
    #		{
    #			if( pEvent->eResult == MBR_OK )
    #			{
    #				if( m_pTargetNtlSobItem )	    /// 인벤에 같은 Duration_group의 item 존재하는지 검사(StartBuyDurItemProcess서 완료)
    #				{
    #					CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( m_pTargetNtlSobItem->GetSobAttr() );
    #
    #					if( NULL == pItemAttr )
    #						break;
    #					if( pItemAttr && pItemAttr->GetItemTbl() )
    #					{
    #						if( ITEM_TYPE_BAG == pItemAttr->GetItemTbl()->byItem_Type )	/// bag item인지 검사
    #						{
    #							GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION");
    #						}
    #						else
    #						{
    #							GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_MSG");
    #						}
    #					}
    #				}
    #				else	/// 바로 구매 한다(인벤내에 기간제 존재 않으면)
    #				{
    #					GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG");
    #				}
    #			}
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_ITEM_TERM_EXTENTION:		// 기간제아이템 기간연장 확인 -  : ok  DST_COMMERCIAL_MB_ITEM_BUY_MSG
    #		{
    #		/// 기간연장 확인창 open		CCommercialExtendGui command event
    #			if( pEvent->eResult == MBR_OK )
    #				OpenDialog();
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_CAPSULEKIT_TERM_EXTENTION: // Bag type 기간제아이템 기간연장 확인 or 구매: DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION
    #		{
    #		/// 기간연장 확인창 open		CCommercialExtendGui command event
    #			OpenDialog();
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_CAPSULEKIT_BUY: // Bag type 기간제아이템 기간연장 확인 or 구매: DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION
    #		{
    #			GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG");
    #		}
    #		break;
    #/// 야드레트 창고(Cash)
    #	case MBW_COMMERCIAL_MB_DUR_ITEM_GET_FROM_YARDRAT:// 기간제아이템 구매 시작(엔트리 포인트)  DST_COMMERCIAL_MB_ITEM_TAKE_CONFIRM_MSG
    #		if( pEvent->eResult == MBR_OK )
    #		{
    #			if( m_pTargetNtlSobItem )	    /// 인벤에 같은 Duration_group의 item 존재하는지 검사(StartBuyDurItemProcessCash서 완료)
    #			{
    #				CNtlSobItemAttr* pItemAttr = reinterpret_cast<CNtlSobItemAttr*>( m_pTargetNtlSobItem->GetSobAttr() );
    #
    #				if( NULL == pItemAttr )
    #					break;
    #				if( pItemAttr && pItemAttr->GetItemTbl() )
    #				{
    #					if( ITEM_TYPE_BAG == pItemAttr->GetItemTbl()->byItem_Type )	/// bag item인지 검사
    #					{
    #						GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_CAPSULEKIT_ITEM_SELECT");
    #					}
    #					else
    #					{
    #						GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_TERM_OR_BUY_SELECT_CONFIRM_MSG");
    #					}
    #				}
    #			}
    #			else	/// 바로 이동 한다(인벤내에 기간제 존재 않으면)
    #			{
    #				GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_MOVE_CONFIRM_MSG");
    #			}
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_TERM_OR_BUY_SELECT_CONFIRM: // DST_COMMERCIAL_MB_TERM_OR_BUY_SELECT_CONFIRM_MSG
    #		{
    #			/// 기간연장 확인창 open		CCommercialExtendGui command event
    #			OpenDialog();
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_CAPSULEKIT_ITEM_TERM_EXTENTION:
    #		{
    #			/// 기간연장 확인창 open		CCommercialExtendGui command event
    #			OpenDialog();
    #		}
    #		break;
    #	case MBW_COMMERCIAL_MB_CAPSULEKIT_MOVE:
    #		{
    #			GetAlarmManager()->AlarmMessage("DST_COMMERCIAL_MB_ITEM_MOVE_CONFIRM_MSG");
    #		}
    #		break;
    #/// 구입 재확인
    #	case MBW_COMMERCIAL_MB_ITEM_BUY_CONFIRM:	// 기간제아이템 구매 재확인 DST_COMMERCIAL_MB_ITEM_BUY_CONFIRM_MSG,
    #		{
    #			/// 기간제아이템 구매			CCommercialExtendGui command event
    #			if( pEvent->eResult == MBR_OK )
    #			{
    #				switch( m_eCurrExtendGuiMode )
    #				{
    #				case CCommercialExtendGui::ZENNY_EXTEND:	/// NPC상점서 기간제 구입
    #					NetSendBuyDurItemNPC();
    #					break;
    #				case CCommercialExtendGui::NETPY_EXTEND:	/// Netpy상점서 기간제 구입
    #					NetSendBuyDurItemNetpy();
    #					break;
    #				case CCommercialExtendGui::CASH_EXTEND:		/// 야드래트로부터 이동
    #				case CCommercialExtendGui::CASH_BUY:
    #					NetSendMoveDurItemFromYardrat();
    #					break;
    #				}
    #			}
    #		}
    #		break;
    #	}
#/////////////////////////////////////// Test Code

def SummonMascot(self, index) -> "VOID":
    GetAlarmManager().FormattedAlarmMessage("DST_RECALL_START_MASCOT_MB_CONFIRM", False, None)
    m_NetSendData.DataSendMascot.m_Index = index

def UnSummonMascot(self, index) -> "VOID":
    GetAlarmManager().FormattedAlarmMessage("DST_RECALL_STOP_MASCOT_MB_CONFIRM", False, None)
    m_NetSendData.DataSendMascot.m_Index = index

def DeleteMascot(self, index) -> "VOID":
    GetAlarmManager().FormattedAlarmMessage("DST_MASCOT_DELETE_MB_CONFIRM", False, None)
    m_NetSendData.DataSendMascot.m_Index = index

def WaguExcute(self, Type, Count, Index, NeedCoin) -> "VOID":
    if Type == 0:
        if Count > 1:
            GetAlarmManager().FormattedAlarmMessage("DST_WAGU_ITEM_ASK_EXCUTE_BUNCH_WP", False, None, NeedCoin * Count)
        else:
            GetAlarmManager().FormattedAlarmMessage("DST_WAGU_ITEM_ASK_EXCUTE_WP", False, None, NeedCoin)
    else:
        if Count > 1:
            GetAlarmManager().FormattedAlarmMessage("DST_WAGU_ITEM_ASK_EXCUTE_BUNCH", False, None, NeedCoin * Count)
        else:
            GetAlarmManager().FormattedAlarmMessage("DST_WAGU_ITEM_ASK_EXCUTE", False, None, NeedCoin)

    m_NetSendData.DataSendWaguExcute.m_Count = Count
    m_NetSendData.DataSendWaguExcute.m_Index = Index

def WaguExcuteRes(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def NetSendWaguMachinesExcute(self, Count, Index) -> "VOID":
    GetDboGlobal().GetChatPacketGenerator().SendWaguMachineExcute(Count, Index)

def NetSendMascotSummon(self) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendSummonMascot(m_NetSendData.DataSendMascot.m_Index)

def NetSendMascotUnSummon(self) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendUnSummonMascot(m_NetSendData.DataSendMascot.m_Index)

def NetSendMascotDelete(self) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendDeleteMascot(m_NetSendData.DataSendMascot.m_Index)

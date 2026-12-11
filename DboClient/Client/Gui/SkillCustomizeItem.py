# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCustomizeItem.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillCustomizeItem.cpp` (1211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillCustomizeItem import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# table
from SkillTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SkillCustomizeParser import *  # noqa: F403 (it is fine)
from SkillCommon import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

from QuickSlotGui import *  # noqa: F403 (it is fine)
#table
from NewbieTable import *  # noqa: F403 (it is fine)

##define SKILLWND_ITEM_RPTYPE_X		0
##define SKILLWND_ITEM_RPTYPE_Y		0
SKILLWND_ITEM_RPTYPE_WIDTH = 12
SKILLWND_ITEM_RPTYPE_HEIGHT = 12

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillCustomizeItemGroup

def __init__(self, pParsedItem):
    super().__init__()  # was a C++ initializer list: m_pItem( pParsedItem ), m_pSobIcon( NULL ), m_bUpgradable( FALSE ), m_eLClickIcon( STATE_NONE ), m_eRClickIcon( STATE_NONE ), m_bPushDownIcon( FALSE ), m_fRightClickTime( 0.0f )
    # RPType
    m_surRPType.Show( False )

    # Effect
    rtIcon = m_pItem.GetSkillIcon().GetScreenRect()
    m_CoolTimeEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )
    m_surFocusEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surPickedUp.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotGrayedEffect" ) )

    m_surLearnAbleEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("gui\\SkillCustomize.srf", "srfLearnableSkillBack"))
    m_surLearnAbleEffect.SetClippingMode(True)
    m_surLearnAbleEffect.Show(False)

    m_surNotResetSkillEffect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotRed"))
    m_surNotResetSkillEffect.SetClippingMode(True)
    m_surNotResetSkillEffect.Show(True)

    m_surFocusEffect.SetSize( DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
    m_surPickedUp.SetSize( DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    m_surFocusEffect.Show( False )
    m_surPickedUp.Show( False )
    m_surRPType.Show( False )

    m_surFocusEffect.SetClippingMode( True )
    m_surPickedUp.SetClippingMode( True )
    m_surRPType.SetClippingMode( True )
    m_CoolTimeEffect.SetClippingMode( True )

    # CallBack;
    pIcon = m_pItem.GetSkillIcon()
    pRPButton = m_pItem.GetRPButton()
    pSPButton = m_pItem.GetSPButton()

    m_slotIconMouseDown = pIcon.SigMouseDown().Connect( self, CSkillCustomizeItem.OnIconMouseDown )
    m_slotIconMouseUp = pIcon.SigMouseUp().Connect( self, CSkillCustomizeItem.OnIconMouseUp )
    m_slotIconMouseEnter = pIcon.SigMouseEnter().Connect( self, CSkillCustomizeItem.OnIconMouseEnter )
    m_slotIconMouseLeave = pIcon.SigMouseLeave().Connect( self, CSkillCustomizeItem.OnIconMouseLeave )
    m_slotIconPaint = pIcon.SigPaint().Connect( self, CSkillCustomizeItem.OnIconPaint )
    m_slotIconMove = pIcon.SigMove().Connect( self, CSkillCustomizeItem.OnIconMove )

    if pSPButton:
        m_slotSPButtonEnter = pSPButton.SigMouseEnter().Connect( self, CSkillCustomizeItem.OnSPButtonEnter )
        m_slotSPButtonLeave = pSPButton.SigMouseLeave().Connect( self, CSkillCustomizeItem.OnSPButtonLeave )
        m_slotSPButtonClick = pSPButton.SigClicked().Connect( self, CSkillCustomizeItem.OnSPButtonClick )

    if pRPButton:
        pRPButton.SetToolTip( GetDisplayStringManager().GetString( "DST_SKILL_RPMODE" ) )
        pRPButton.ClickEnable( False )
        m_slotRPButtonClick = pRPButton.SigClicked().Connect( self, CSkillCustomizeItem.OnRPButtonClick )

    SetColor( SKILLWND_ITEM_NOT_LEARN_COLOR_RED, SKILLWND_ITEM_NOT_LEARN_COLOR_GREEN, SKILLWND_ITEM_NOT_LEARN_COLOR_BLUE )

    if m_pItem.GetSkillType() == CSkillCustomizeSkillItem.SKILL:
        pSkillTableData = sSKILL_TBLDAT( m_pItem.GetSkillData() )
        if pSkillTableData.bDefaultDisplayOff:
            Show( False )
        else:
            Show( True )

    m_pflaSelectEffect = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> "VOID":
    if m_pSobIcon:
        if m_pSobIcon.GetIconState() == CNtlSobIcon.ICON_STATE_COOLING:
            m_CoolTimeEffect.Update( m_pSobIcon.GetCoolingTime() )

        if m_pflaSelectEffect:
            m_pflaSelectEffect.Update(fElapsed)

        if m_eRClickIcon == STATE_CLICK:
            m_fRightClickTime += fElapsed

            if m_fRightClickTime > SKILL_RPBONUS_KEYTIME:
                if Logic_UseProcRpBonusSkill( m_pSobIcon.GetSobObj().GetSerialID() ):
                    m_eLClickIcon = STATE_NONE
                    m_eRClickIcon = STATE_NONE
                    ClickEffect( False, False )
                    m_pItem.GetSkillIcon().ReleaseMouse()

                m_fRightClickTime = 0.0

def SetInitSkill(self, arg1) -> "VOID":
    m_pSobIcon = None
    m_pItem.SetInitSkill()

    m_surRPType.Show( False )
    ShowPickedUp( False )
    CoolTimeEffect( False )

    SetColor( SKILLWND_ITEM_NOT_LEARN_COLOR_RED, SKILLWND_ITEM_NOT_LEARN_COLOR_GREEN, SKILLWND_ITEM_NOT_LEARN_COLOR_BLUE )

    if m_pItem.GetSkillType() == CSkillCustomizeSkillItem.SKILL:
        pSkillTableData = sSKILL_TBLDAT( m_pItem.GetSkillData() )
        if pSkillTableData.bDefaultDisplayOff:
            Show( False )
        else:
            Show( True )

    m_pItem.SetLineActive(False, LINE_TYPE_OPTION)

def SetInitSkillOne(self, arg1) -> "VOID":
    if m_stSkillUpgradeInfo.byCurrentLevel != 1:
        return

    m_pSobIcon = None
    m_pItem.SetInitSkill()

    m_surRPType.Show(False)
    ShowPickedUp(False)
    CoolTimeEffect(False)

    SetColor(SKILLWND_ITEM_NOT_LEARN_COLOR_RED, SKILLWND_ITEM_NOT_LEARN_COLOR_GREEN, SKILLWND_ITEM_NOT_LEARN_COLOR_BLUE)

    m_pItem.SetLineActive(False, LINE_TYPE_OPTION)

def SetSobIcon(self, pSobIcon, pData) -> "VOID":
    # 아이템 아이콘 세팅, 테이블 세팅.
    m_pSobIcon = pSobIcon
    m_pItem.SetSkillData( pData )

    # 기존 아이콘 텍스쳐 해제 및 아이콘의 텍스쳐로 교체.
    m_pItem.SetIconTexture( gui.CTexture( pSobIcon.GetImage() ) )

    # 쿨타임 체크.
    if m_pSobIcon.GetIconState() == CNtlSobIcon.ICON_STATE_COOLING:
        CoolTimeEffect( True )

    # 이미지
    SetActive( True )
    m_pItem.SetLineActive( True, LINE_TYPE_OPTION )

    # RPButton 활성화
    if m_pItem.GetRPButton():
        m_pItem.GetRPButton().ClickEnable( True )

    # RPMode 갱신
    if m_pItem.GetSkillType() == CSkillCustomizeSkillItem.SKILL:
        pSobAttr = CNtlSobSkillAttr( m_pSobIcon.GetSobObj().GetSobAttr() )
        SetRPType( pSobAttr )

    SetColor( SKILLWND_ITEM_LEARN_COLOR_RED, SKILLWND_ITEM_LEARN_COLOR_GREEN, SKILLWND_ITEM_LEARN_COLOR_BLUE )

    # SP 버튼 체크, 업그레이드 스킬 라인표시는 다른 함수에서 일괄적으로 호출되게 된다.

    # 기존 인포윈도우 체크
    if GetInfoWndManager().GetRequestGui() == DIALOG_SKILL:
        if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_SKILL_SPUPGRADE:
            CheckSkillUpgrade()  # 나중에 한번 더 불려지겠지만 ShowSPInfownd 되기전에 수행되어야 한다.
            ShowSPInfownd( True )
        else:
            ShowSkillInfownd( True )

    # 안보이던 스킬의 경우 보여야함
    Show( True )

def SetRPType(self, pSobSkillAttr) -> "VOID":
    if pSobSkillAttr.m_bRPBonusAutoMode:
        rtScreen = m_pItem.GetSkillIcon().GetScreenRect()
        m_surRPType.SetSurface( Logic_GetSmallRPTypeMark( pSobSkillAttr.m_byRPBonusType ) )
        m_surRPType.SetRectWH( rtScreen.left, rtScreen.top, SKILLWND_ITEM_RPTYPE_WIDTH, SKILLWND_ITEM_RPTYPE_HEIGHT )
        m_surRPType.Show( True )
    else:
        m_surRPType.Show( False )

def CheckSkillUpgrade(self, arg1) -> "VOID":
    if m_pItem.GetSkillType() != CSkillCustomizeSkillItem.SKILL:
        return

    # 업그레이드 가능하거나, 셀프 트레인이 아닌 경우 리턴.
    if not m_pItem.GetSPButton():
        return

    # 데이터 초기화
    m_stSkillUpgradeInfo.Init()

    # SP 버튼 활성화 여부.
    # 0. 마스터 했는가.
    # 1. SP가 충분한가.
    # 2. 배워야할 스킬을 배우고 있는가.
    # 3. 배웠는가.
    # 4.

    bActivateSPBtn = True
    pSkillTable = API_GetTableContainer().GetSkillTable()
    pSkillData = sSKILL_TBLDAT( m_pItem.GetSkillData() )
    pNextSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pSkillData.dwNextSkillTblidx ) )
    pTestTblData = None

    m_stSkillUpgradeInfo.byCurrentLevel = pSkillData.bySkill_Grade
    m_stSkillUpgradeInfo.bSelfLearnEnable = pSkillData.bSelfTrain

    if m_pSobIcon:
        m_stSkillUpgradeInfo.bLearn = True

        if pSkillData.dwNextSkillTblidx == INVALID_TBLIDX:
            m_stSkillUpgradeInfo.bMaster = True

            # 결과 적용.
            m_pItem.GetSPButton().ClickEnable( False )

            return
        else:
            #	m_stSkillUpgradeInfo.bMaster = FALSE;
            m_stSkillUpgradeInfo.uiNeedSP = pNextSkillData.wRequireSP
            m_stSkillUpgradeInfo.RequireSkillIdx1 = pNextSkillData.uiRequire_Skill_Tblidx_Min_1
            m_stSkillUpgradeInfo.RequireSkillIdx2 = pNextSkillData.uiRequire_Skill_Tblidx_Min_2
            m_stSkillUpgradeInfo.byRequreAvatarLevel = pNextSkillData.byRequire_Train_Level
            pTestTblData = pNextSkillData
    else:
        #m_stSkillUpgradeInfo.bLearn = FALSE;

        if not pSkillData.bSelfTrain:
            bActivateSPBtn = False

        m_stSkillUpgradeInfo.uiNeedSP = pSkillData.wRequireSP
        m_stSkillUpgradeInfo.RequireSkillIdx1 = pSkillData.uiRequire_Skill_Tblidx_Min_1
        m_stSkillUpgradeInfo.RequireSkillIdx2 = pSkillData.uiRequire_Skill_Tblidx_Min_2
        m_stSkillUpgradeInfo.byRequreAvatarLevel = pSkillData.byRequire_Train_Level
        pTestTblData = pSkillData

    # SP 검사.
    if pTestTblData.wRequireSP > Logic_GetSp():
        bActivateSPBtn = False
        m_stSkillUpgradeInfo.bSPOK = False
    else:
        m_stSkillUpgradeInfo.bSPOK = True

    # 스킬 검사
    pSkillContainer = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer()

    if pTestTblData.uiRequire_Skill_Tblidx_Min_1 == INVALID_TBLIDX or pTestTblData.uiRequire_Skill_Tblidx_Max_1 == INVALID_TBLIDX:
        m_stSkillUpgradeInfo.bSkill1OK = True
    else:
        if pSkillContainer.SkillExists(pTestTblData.uiRequire_Skill_Tblidx_Min_1, pTestTblData.uiRequire_Skill_Tblidx_Max_1):
            m_stSkillUpgradeInfo.bSkill1OK = True
        else:
            bActivateSPBtn = False
            #m_stSkillUpgradeInfo.bSkill1OK = FALSE;

    if pTestTblData.uiRequire_Skill_Tblidx_Min_2 == INVALID_TBLIDX or pTestTblData.uiRequire_Skill_Tblidx_Max_2 == INVALID_TBLIDX:
        m_stSkillUpgradeInfo.bSkill2OK = True
    else:
        if pSkillContainer.SkillExists( pTestTblData.uiRequire_Skill_Tblidx_Min_2, pTestTblData.uiRequire_Skill_Tblidx_Max_2 ):
            m_stSkillUpgradeInfo.bSkill2OK = True
        else:
            bActivateSPBtn = False
            #m_stSkillUpgradeInfo.bSkill2OK = FALSE;

    # 레벨 검사.
    if pTestTblData.byRequire_Train_Level > Logic_GetLevel( GetNtlSLGlobal().GetSobAvatar() ):
        #m_stSkillUpgradeInfo.bAvatarLevelOK = FALSE;
        bActivateSPBtn = False
    else:
        m_stSkillUpgradeInfo.bAvatarLevelOK = True

    # 클래스 검사
    pAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )

    if not ( pAttr.GetRaceFlag() & pTestTblData.dwPC_Class_Bit_Flag ):
        m_stSkillUpgradeInfo.bClassOK = False
        bActivateSPBtn = False

    # 마스터리 검사
    if pTestTblData.byPC_Class_Change != INVALID_BYTE:
        if Logic_IsFirstClass( GetNtlSLGlobal().GetSobAvatar() ):
            if pAttr.m_bCanChangeClass:
                m_stSkillUpgradeInfo.bMasteryOK = True
            else:
                m_stSkillUpgradeInfo.bMasteryOK = False
                bActivateSPBtn = False
        else:
            if pTestTblData.byPC_Class_Change != pAttr.GetPcTbl().byClass:
                m_stSkillUpgradeInfo.bClassOK = False
                bActivateSPBtn = False

    # 결과 적용.
    if bActivateSPBtn:
        m_pItem.GetSPButton().ClickEnable( True )
        m_pItem.GetSPButton().SetColor( SKILLWND_ITEM_LEARN_COLOR_RED, SKILLWND_ITEM_LEARN_COLOR_GREEN, SKILLWND_ITEM_LEARN_COLOR_BLUE )

        if not m_pSobIcon:  # check if not learned
            SetLearnAbleSkillBack(True)
        else:  # else - learned
            SetLearnAbleSkillBack(False)
    else:
        SetLearnAbleSkillBack(False)

        m_pItem.GetSPButton().ClickEnable( False )

        if m_pSobIcon:
            m_pItem.GetSPButton().SetColor( SKILLWND_ITEM_LEARN_COLOR_RED, SKILLWND_ITEM_LEARN_COLOR_GREEN, SKILLWND_ITEM_LEARN_COLOR_BLUE )
        else:
            m_pItem.GetSPButton().SetColor( SKILLWND_ITEM_NOT_LEARN_COLOR_RED, SKILLWND_ITEM_NOT_LEARN_COLOR_GREEN, SKILLWND_ITEM_NOT_LEARN_COLOR_BLUE )

    # Apply upgrade line
    if SkillCommonLogic.IsLearnable(CSkillGuiItem.SKILL, pSkillData) or m_stSkillUpgradeInfo.bLearn:
        m_pItem.SetLineActive(True, LINE_TYPE_UPGRADE)
    else:
        m_pItem.SetLineActive(False, LINE_TYPE_UPGRADE)

def Show(self, bShow) -> "VOID":
    m_pItem.Show( bShow )

def SetAlpha(self, byAlpha) -> "VOID":
    m_pItem.SetAlpha( byAlpha )

def SetColor(self, byRed, byGreen, byBlue) -> "VOID":
    m_pItem.SetColor( byRed, byGreen, byBlue )

    m_surRPType.SetColorOnly( byRed, byGreen, byBlue )
    m_surFocusEffect.SetColorOnly( byRed, byGreen, byBlue )
    m_surPickedUp.SetColorOnly( byRed, byGreen, byBlue )

def SetActive(self, bActive) -> "VOID":
    m_pItem.SetActive( bActive )

def CoolTimeEffect(self, bStart) -> "VOID":
    if m_pSobIcon and bStart:
        m_CoolTimeEffect.StartProc( m_pSobIcon.GetMaxCoolingTime() )
    else:
        m_CoolTimeEffect.EndProc()

def SelectEffect(self, bStart) -> None:
    if bStart:
        if m_pflaSelectEffect == None:
            rect: "CRectangle" = None
            rect.SetRectWH(-1, -1, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)
            m_pflaSelectEffect = NTL_NEW gui.CFlash(rect, m_pItem.GetSkillIcon(), GetNtlGuiManager().GetSurfaceManager(), "Skill_action.swf")
            m_pflaSelectEffect.PlayMovie(True)
            m_pflaSelectEffect.Show(True)
            m_pflaSelectEffect.Enable(True)
        else:
            DBO_WARNING_MESSAGE("Select effect already exist")
    else:
        if m_pflaSelectEffect:
            m_pflaSelectEffect.PlayMovie(False)
            m_pflaSelectEffect.Show(False)
            NTL_DELETE(m_pflaSelectEffect)

def ClickEffect(self, bPush, bStillPush=True */) -> "VOID":
    # Icon Surface는 하나뿐.
    rtScreen = m_pItem.GetSkillIcon().GetScreenRect()
    pSurface = &(m_pItem.GetSkillIcon().GetSurface().front())
    rtSnapShot = &pSurface.m_SnapShot.rtRect

    if bPush:
        pSurface.m_SnapShot.rtRect.SetRect( rtSnapShot.left + ICONPUSH_SIZEDIFF, rtSnapShot.top + ICONPUSH_SIZEDIFF, rtSnapShot.right - ICONPUSH_SIZEDIFF, rtSnapShot.bottom - ICONPUSH_SIZEDIFF )
    else:
        pSurface.m_SnapShot.rtRect.SetRectWH( rtScreen.left, rtScreen.top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    m_bPushDownIcon = bStillPush

def ShowPickedUp(self, bShow) -> "VOID":
    m_surPickedUp.Show( bShow )

def GetBottomPos(self, arg1) -> "RwInt32":
    if m_pItem.IsShow():
        return m_pItem.GetBottomPos()

    return 0

#/ woosungs_test 20090730
def IsUpgradeble(self) -> "RwBool":
    if m_pItem and m_pItem.GetSPButton():
        CheckSkillUpgrade()

        return m_pItem.GetSPButton().IsClickEnable()

    return False
#/ woosungs_test 20090730
def IsTrainableSkill(self) -> "RwBool":
    if m_pItem:
        pItemTblData = m_pItem.GetSkillData()

        if False == (pItemTblData).bSelfTrain:  #/ Master에게 배우는 스킬만 검사
            if SkillCommonLogic.IsLearnable( (CSkillGuiItem.TYPE) m_pItem.GetSkillType(), pItemTblData ):
                return True

    return False
#/ woosungs_test 20090730
def IsSelfTrainableSkill(self) -> "RwBool":
    if m_pItem:
        pItemTblData = m_pItem.GetSkillData()

        if True == (pItemTblData).bSelfTrain:  #/ Self Trainning 스킬만 검사
            if SkillCommonLogic.IsLearnable( (CSkillGuiItem.TYPE) m_pItem.GetSkillType(), m_pItem.GetSkillData() ):
                return True

    return False

def SetLearnAbleSkillBack(self, bActive) -> None:
    if bActive:
        m_surLearnAbleEffect.Show(True)
        #	OnIconMove(0,0); // required to show up the surface once we level a skill
    else:
        m_surLearnAbleEffect.Show(False)

def CanSelect(self) -> "bool":
    if m_pItem.GetSkillType() == CSkillCustomizeSkillItem.TYPE.SKILL:
        pSkillTableData = sSKILL_TBLDAT(m_pItem.GetSkillData())
        if not pSkillTableData:
            return False

        if pSkillTableData.bySkill_Class == NTL_SKILL_CLASS_PASSIVE:
            return False

    return True

def ShowSkillInfownd(self, bShow) -> "VOID":
    if bShow:
        eInfoState = CInfoWndManager.INFOWND_NOTSHOW
        rtScreen = m_pItem.GetSkillIcon().GetScreenRect()

        if m_pSobIcon:
            match m_pItem.GetSkillType():
                case CSkillCustomizeSkillItem::
                    eInfoState = CInfoWndManager.INFOWND_SKILL
                    break
                case CSkillCustomizeSkillItem::
                    eInfoState = CInfoWndManager.INFOWND_HTBSKILL
                    break
                case CSkillCustomizeSkillItem::
                    eInfoState = CInfoWndManager.INFOWND_ACTIONSKILL
                    break

            GetInfoWndManager().ShowInfoWindow( True, eInfoState, rtScreen.left, rtScreen.top, m_pSobIcon.GetSobObj(), DIALOG_SKILL )
        else:
            match m_pItem.GetSkillType():
                case CSkillCustomizeSkillItem::
                    eInfoState = CInfoWndManager.INFOWND_NOTLEARN_SKILL
                    break
                case CSkillCustomizeSkillItem::
                    eInfoState = CInfoWndManager.INFOWND_NOTLEARN_HTBSKILL
                    break

            GetInfoWndManager().ShowInfoWindow( True, eInfoState, rtScreen.left, rtScreen.top, m_pItem.GetSkillData(), DIALOG_SKILL )
    else:
        GetInfoWndManager().ShowInfoWindow( False )
        #	m_pItem->GetSkillIcon()->ReleaseMouse();

def ShowSPInfownd(self, bShow) -> "VOID":
    if bShow:
        if m_pItem.GetSPButton():
            rtScreen = m_pItem.GetSPButton().GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_SKILL_SPUPGRADE, rtScreen.left, rtScreen.top, (VOID*)&m_stSkillUpgradeInfo, DIALOG_SKILL )
    else:
        GetInfoWndManager().ShowInfoWindow( False )

def OnIconMouseDown(self, key) -> "VOID":
    if key.m_nID == UD_RIGHT_BUTTON:
        if m_pSobIcon:
            if m_pSobIcon.IsUsePossible():
                m_eRClickIcon = STATE_CLICK

                if not GetIconMoveManager().IsActive():
                    ClickEffect(True)
            else:
                pass  # TODO(snake): port the rest of this

    elif key.m_nID == UD_LEFT_BUTTON:
        if m_pSobIcon:
            #	if (m_pSobIcon->IsUsePossible()) // if we have this check, we cant select skills while sitting
            if CanSelect():
                m_eLClickIcon = STATE_CLICK

                if not GetIconMoveManager().IsActive():
                    ClickEffect(True)

    m_pItem.GetSkillIcon().CaptureMouse()

    if m_eRClickIcon and m_eLClickIcon:
        m_eLClickIcon = STATE_NONE
        m_eRClickIcon = STATE_NONE
        ClickEffect( False, False )
        m_pItem.GetSkillIcon().ReleaseMouse()

def OnIconMouseUp(self, key) -> "VOID":
    ClickEffect( False, False )
    m_pItem.GetSkillIcon().ReleaseMouse()

    if not m_pItem.GetSkillIcon().IsVisibleTruly():
        m_eLClickIcon = STATE_NONE
        m_eRClickIcon = STATE_NONE
        return

    if GetDialogManager().IsMode(DIALOGMODE_RESET_ONE_SKILL):
        if IsCanResetSkill():
            if m_pSobIcon:
                pSkillContainer = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer()
                nSlotIdx = pSkillContainer.GetSkillSlotIdx(m_pSobIcon.GetSobObj().GetSerialID())
                pItemAttr = CNtlSobItemAttr(GetDialogManager().GetClickedItem().GetSobAttr())

                NTL_ASSERT(nSlotIdx >= 0, "CSkillWindowItemDlg::OnUpgradeButtonClick : Invalid Skill Object")

                Place = Logic_ConvertBagIdxToContainerType(GetDialogManager().GetClickedItem().GetParentItemSlotIdx())
                Pos = GetDialogManager().GetClickedItem().GetItemSlotIdx()

                GetDboGlobal().GetGamePacketGenerator().SendResetSkillOne(Place, Pos, nSlotIdx)

                if pItemAttr.GetStackNum() == 1:
                    GetDialogManager().OffMode()

                GetInfoWndManager().ShowInfoWindow(False)
            else:
                GetAlarmManager().AlarmMessage("DST_SKILL_SKILL_NOT_RESET")
        else:
            GetAlarmManager().AlarmMessage("DST_SKILL_SKILL_NOT_RESET")

        return

    if key.m_nID == UD_LEFT_BUTTON:
        if m_eLClickIcon == STATE_CLICK and m_pSobIcon:
            if GetIconMoveManager().IsActive():
                if GetIconMoveManager().GetSrcSerial() == m_pSobIcon.GetSobObj().GetSerialID():
                    GetIconMoveManager().IconMoveEnd()
            else:
                if GetIconMoveManager().IconMovePickUp(m_pSobIcon.GetSobObj().GetSerialID(), PLACE_SKILL, 0, 0, m_pSobIcon.GetImage()):
                    ShowPickedUp(True)

        m_eLClickIcon = STATE_NONE
    elif key.m_nID == UD_RIGHT_BUTTON:
        if m_eRClickIcon == STATE_CLICK and m_pSobIcon:
            if not GetIconMoveManager().IsActive() and not GetDialogManager().IsOpenDialog(DIALOG_SKILL_RPBONUS):
                Logic_UseProc(m_pSobIcon.GetSobObj().GetSerialID())

        m_eRClickIcon = STATE_NONE
        m_fRightClickTime = 0.0

def OnIconMouseEnter(self, pComponent) -> "VOID":
    ShowSkillInfownd( True )

    # 왜 들어가는지 테스트.
    if m_bPushDownIcon:
        ClickEffect( True )

    m_surFocusEffect.Show( True )

    if m_eLClickIcon == STATE_CLICK_BUT_OUTSIDE:
        m_eLClickIcon = STATE_CLICK
    if m_eRClickIcon == STATE_CLICK_BUT_OUTSIDE:
        m_eRClickIcon = STATE_CLICK

def OnIconMouseLeave(self, pComponent) -> "VOID":
    ShowSkillInfownd( False )

    if m_bPushDownIcon:
        ClickEffect( False, m_bPushDownIcon )

    m_surFocusEffect.Show( False )

    if m_eLClickIcon == STATE_CLICK:
        m_eLClickIcon = STATE_CLICK_BUT_OUTSIDE
    if m_eRClickIcon == STATE_CLICK:
        m_eRClickIcon = STATE_CLICK_BUT_OUTSIDE

def IsCanResetSkill(self) -> "RwBool":
    if m_pItem:
        pItemTblData = m_pItem.GetSkillData()
        pSkillContainer = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer()
        Newbie = API_GetTableContainer().GetNewbieTable()

        # Popo and Instant Transmission
        if pItemTblData.skill_Effect[0] == 500 or pItemTblData.skill_Effect[0] == 502:
            return False

        # grade-1 1st transformation skills
        if pItemTblData.skill_Effect[0] == 31 and pItemTblData.bySkill_Grade == 1:
            return False

        # skills present in any Newbie quickslot preset
        for it in range(Newbie.Begin(), Newbie.End()):
            table = it.second

            for i in range(0, NTL_MAX_NEWBIE_QUICKSLOT_COUNT):
                if table.asQuickData[i].tbilidx == pItemTblData.tblidx:
                    return False

        # class-change skills
        if pItemTblData.byPC_Class_Change != INVALID_BYTE:
            return False

        # not yet learned
        if not m_stSkillUpgradeInfo.bLearn:
            return False

        return not pSkillContainer.IsNeedSkillPre(pItemTblData.tblidx)

    return True

def OnIconPaint(self, arg1) -> "VOID":
    m_surRPType.Render()
    m_surPickedUp.Render()
    m_surFocusEffect.Render()
    m_CoolTimeEffect.Render()

    m_surLearnAbleEffect.Render()
    if GetDialogManager().IsMode(DIALOGMODE_RESET_ONE_SKILL) and not IsCanResetSkill():
        m_surNotResetSkillEffect.Render()

def OnIconMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pItem.GetSkillIcon().GetScreenRect()
    m_surRPType.SetPositionbyParent( rtScreen.left, rtScreen.top )
    m_surFocusEffect.SetPosition( rtScreen.left, rtScreen.top )
    m_surPickedUp.SetPosition( rtScreen.left, rtScreen.top )
    m_CoolTimeEffect.SetPosition( rtScreen.left, rtScreen.top )
    m_surNotResetSkillEffect.SetPosition( rtScreen.left, rtScreen.top)

    rtThisScreen = m_pItem.GetSkillScreenRect()
    m_surLearnAbleEffect.SetPosition(rtThisScreen.left, rtThisScreen.top)

    rtClipping = m_pItem.GetSkillIcon().GetClippingRect()
    m_surRPType.SetClippingRect( *rtClipping )
    m_surFocusEffect.SetClippingRect( *rtClipping )
    m_surPickedUp.SetClippingRect( *rtClipping )
    m_CoolTimeEffect.SetClippingRect( *rtClipping )
    m_surNotResetSkillEffect.SetClippingRect( *rtClipping )

    rtItemClipping = m_pItem.GetSkillRectangle()
    m_surLearnAbleEffect.SetClippingRect(*rtItemClipping)

def OnSPButtonEnter(self, pComponent) -> "VOID":
    ShowSPInfownd( True )

def OnSPButtonLeave(self, pComponent) -> "VOID":
    ShowSPInfownd( False )

def OnSPButtonClick(self, pComponent) -> "VOID":
    if m_pSobIcon:
        pSkillContainer = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer()
        nSlotIdx = pSkillContainer.GetSkillSlotIdx( m_pSobIcon.GetSobObj().GetSerialID() )
        NTL_ASSERT( nSlotIdx >= 0, "CSkillWindowItemDlg::OnUpgradeButtonClick : Invalid Skill Object" )

        GetDboGlobal().GetGamePacketGenerator().SendSkillUpgradeReq( nSlotIdx )
    else:
        GetDboGlobal().GetGamePacketGenerator().SendSkillLearnReq( m_pItem.GetSkillData().tblidx )

def OnRPButtonClick(self, pComponent) -> "VOID":
    if m_pSobIcon:
        rtScreen = m_pItem.GetRPButton().GetScreenRect()
        CDboEventGenerator.RpBonusSetup( rtScreen.right, rtScreen.bottom, m_pSobIcon )

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillCustomizeItemGroup

def __init__(self, pParent, pScrollBar):
    super().__init__()  # was a C++ initializer list: m_pParser( NULL ), m_pDialog( NULL ), m_flagClass( 0 ), m_pScrollBar( pScrollBar )
    m_rtOriginal.SetRectWH( 0, 0, pParent.GetWidth(), pParent.GetHeight() )

    m_pDialog = NTL_NEW gui.CDialog( m_rtOriginal, pParent, GetNtlGuiManager().GetSurfaceManager() )
    m_pDialog.SetClippingMode( True )

def __del__(self, arg1):
    ClearSkillItem()
    NTL_DELETE( m_pDialog )

def GenerateSkillItem(self, szFileName, flagClass) -> "VOID":
    m_flagClass = flagClass

    strPath = "gui\\skill\\"
    strPath += szFileName

    m_pParser = NTL_NEW CSkillCustomizeParser( strPath.c_str() )
    m_pParser.GenerateGuiItem( m_pDialog )

    strError: "str" = None
    m_pParser.ReadError( strError )
    NTL_ASSERT( strError.empty(), "CSkillCustomizeItemGroup Construcor : Parse Error File : " << szFileName )

    mapParsedSkill = m_pParser.GetComponentMap()
    iter: "CSkillCustomizeParser.MAP_SKILLITEM_ITER" = None

    for iter in range(mapParsedSkill.begin(), mapParsedSkill.end()):
        pParsedItem = iter.second

        m_mapSkillItem[pParsedItem.GetSkillData().tblidx] = NTL_NEW CSkillCustomizeItem( pParsedItem )

    CheckSkillGroupShowAndSize()

def ClearSkillItem(self, arg1) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        NTL_DELETE( pItem )

    m_mapSkillItem.clear()

    NTL_DELETE( m_pParser )

def Update(self, fElapsed) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        pItem.Update( fElapsed )

def Show(self, bShow) -> "VOID":
    m_pDialog.Show( bShow )

def SetInitSkill(self, arg1) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        pItem.SetInitSkill()

    m_pDialog.SetPosition( m_rtOriginal )
    CheckSkillGroupShowAndSize()

def SetInitSkillOne(self, SkillId) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = pAvatar.GetSkillContainer()
    pSobSkill = pSkillContainer.GetSkill(SkillId)

    if pSobSkill:
        pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
        pSkillTable = pSobSkillAttr.GetSkillTbl()

        if pSkillTable.bySkill_Grade == 1:
            uiBaseSkillIndex = API_GetTableContainer().GetSkillTable().FindBasicSkillTblidx(pSkillTable.tblidx)
            iter = m_mapSkillItem.find(uiBaseSkillIndex)
            if iter != m_mapSkillItem.end():
                pItem = iter.second
                pItem.SetInitSkillOne()

                CNtlSLEventGenerator.SobDeleteQuickSlotIcon(pSobSkill.GetSerialID())

                CNtlSLEventGenerator.SobDelete(pSobSkill.GetSerialID())
                pSkillContainer.SetSkillSerial(SkillId, INVALID_SERIAL_ID)

def SetSkillItem(self, uiBaseSkillIndex, pSobIcon, pData) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None
    iter = m_mapSkillItem.find( uiBaseSkillIndex )

    if iter != m_mapSkillItem.end():
        pItem = iter.second
        pItem.SetSobIcon( pSobIcon, pData )

        CheckSkillGroupShowAndSize()

def SetRPType(self, uiBaseSkillIndex, pSobSkillAttr) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None
    iter = m_mapSkillItem.find( uiBaseSkillIndex )

    if iter != m_mapSkillItem.end():
        pItem = iter.second
        pItem.SetRPType( pSobSkillAttr )

def CheckUpgradebleSkill(self, arg1) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        pItem.CheckSkillUpgrade()

    # 조건 만족시 보여져야 하는 녀석이 있다면 이 밑에 주석을 푼다.
    # CheckSkillGroupShowAndSize();

def CheckSkillGroupShowAndSize(self, arg1) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None
    nBaseCY = m_pDialog.GetHeight()
    nCurrentCY = 0

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        nBottomPos = pItem.GetBottomPos()

        if nBottomPos > nCurrentCY:
            nCurrentCY = nBottomPos

    if nCurrentCY > nBaseCY:
        m_pDialog.SetHeight( nCurrentCY + 15 )

        if m_pDialog.IsVisibleTruly():
            CalcScrollBar()

def SetOffset(self, nYOffset) -> "VOID":
    rtPos = m_pDialog.GetPosition()
    m_pDialog.SetPosition( rtPos.left, -nYOffset )

def CalcScrollBar(self, arg1) -> "VOID":
    m_pScrollBar.SetRange( 0, m_pDialog.GetHeight() - m_pDialog.GetParent().GetHeight() )
    m_pScrollBar.SetValue( -m_pDialog.GetPosition().top )

def HidePickedUp(self, arg1) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second
        pItem.ShowPickedUp( False )

def CoolingEffectProc(self, uiBasetblidx, bStart) -> "VOID":
    iter: "MAP_SKILL_ITEM_ITER" = None
    iter = m_mapSkillItem.find( uiBasetblidx )

    if iter != m_mapSkillItem.end():
        pItem = iter.second
        pItem.CoolTimeEffect( bStart )

def SelectEffectProc(self, uiBasetblidx, bStart) -> None:
    iter: "MAP_SKILL_ITEM_ITER" = None
    iter = m_mapSkillItem.find(uiBasetblidx)

    if iter != m_mapSkillItem.end():
        pItem = iter.second
        pItem.SelectEffect(bStart)

#/ woosungs_test 20090730
def IsExistUpgradebleSkill(self) -> "RwBool":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second

        if pItem.IsUpgradeble():
            return True

    return False

def IsExistTrainableSkill(self) -> "RwBool":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second

        if pItem.IsTrainableSkill():
            return True

    return False

def IsExistSelfTrainableSkill(self) -> "RwBool":
    iter: "MAP_SKILL_ITEM_ITER" = None

    for iter in range(m_mapSkillItem.begin(), m_mapSkillItem.end()):
        pItem = iter.second

        if pItem.IsSelfTrainableSkill():
            return True

    return False

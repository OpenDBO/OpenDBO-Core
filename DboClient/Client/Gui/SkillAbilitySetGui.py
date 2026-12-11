# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillAbilitySetGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillAbilitySetGui.cpp` (504 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillAbilitySetGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

# Client
from DialogPriority import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    def m_bySlotIdx(xFF) -> ",":
        def m_bySelAbilityType(xFF) -> ",":
            def m_bSelAutoMode(arg0) -> ",":
                pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CSkillAbilitySetGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\SkillAbilitySet.srf", "gui\\SkillAbilitySet.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority( dDIALOGPRIORITY_SKILLABILITY_SET )

    m_pStbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pBtnClose = (gui.CButton*)GetComponent( "btnClose" )

    # Sklill Ability Type들
    m_paBtn[DBO_RP_BONUS_TYPE_KNOCKDOWN] = (gui.CButton*)GetComponent("btnKnockDown")
    m_paBtn[DBO_RP_BONUS_TYPE_RESULT_PLUS] = (gui.CButton*)GetComponent("btnResult")
    m_paBtn[DBO_RP_BONUS_TYPE_EP_MINUS] = (gui.CButton*)GetComponent("btnEp")
    m_paBtn[DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS] = (gui.CButton*)GetComponent("btnKeepTime")
    m_paBtn[DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS] = (gui.CButton*)GetComponent("btnCastingTime")
    m_paBtn[DBO_RP_BONUS_TYPE_COOL_TIME_MINUS] = (gui.CButton*)GetComponent("btnCoolTime")
    m_paBtn[DBO_RP_BONUS_TYPE_GUARD_CRASH] = (gui.CButton*)GetComponent("btnGuardCrash")

    m_pStbManual = (gui.CStaticBox*)GetComponent("stbManual")
    m_pBtnManual = (gui.CButton*)GetComponent("btnManual")
    m_pStbDisable = (gui.CStaticBox*)GetComponent("stbDisable")
    m_pBtnDisable = (gui.CButton*)GetComponent("btnDisable" )

    m_pBtnAccept = (gui.CButton*)GetComponent("btnAccept")
    m_pBtnCancel = (gui.CButton*)GetComponent("btnCancel")

    # Icon의 위치들
    m_aIconPosX[ICONPOS_FIRST_LEFT] = 12
    m_aIconPosX[ICONPOS_FIRST_CENTER] = 66
    m_aIconPosX[ICONPOS_FIRST_RIGHT] = 120
    m_aIconPosX[ICONPOS_SECOND_LEFT] = 12
    m_aIconPosX[ICONPOS_SECOND_CENTER] = 66
    m_aIconPosX[ICONPOS_SECOND_RIGHT] = 120
    m_aIconPosY[ICONPOS_FIRST_LEFT] = 38
    m_aIconPosY[ICONPOS_FIRST_CENTER] = 38
    m_aIconPosY[ICONPOS_FIRST_RIGHT] = 38
    m_aIconPosY[ICONPOS_SECOND_LEFT] = 92
    m_aIconPosY[ICONPOS_SECOND_CENTER] = 92
    m_aIconPosY[ICONPOS_SECOND_RIGHT] = 92



    m_pPanFocus = (gui.CPanel*)GetComponent("panFocus")

    # Signals
    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnClose )
    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_aSlotClickedBtn[i] = m_paBtn[i].SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnSetting )
        m_aSlotMouseMove[i] = m_paBtn[i].SigMouseMove().Connect( self, CSkillAbilitySetGui.OnMouseMove )
    m_slotClickedBtnManual = m_pBtnManual.SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnSetting )
    m_slotClickedBtnDisable = m_pBtnDisable.SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnSetting )
    # m_slotMouseMoveBtnManual = m_pBtnManual->SigMouseMove().Connect( this, &CSkillAbilitySetGui::OnMouseMove );
    # m_slotMouseMoveBtnDisable = m_pBtnDisable->SigMouseMove().Connect( this, &CSkillAbilitySetGui::OnMouseMove );
    m_slotClickedBtnAccept = m_pBtnAccept.SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnAccept )
    m_slotClickedBtnCancel = m_pBtnCancel.SigClicked().Connect( self, CSkillAbilitySetGui.OnClickedBtnClose )
    # m_slotMouseMove	= m_pThis->SigMouseMove().Connect( this, &CSkillAbilitySetGui::OnMouseMove );
    m_slotMouseMove = GetNtlGuiManager().GetGuiManager().SigCaptureMouseMove().Connect( self, CSkillAbilitySetGui.OnMouseMove )


    # Text
    m_pStbTitle.SetText( GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TEXT_TITLE" ) )
    m_pStbManual.SetText( GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TEXT_MANUAL" ) )
    m_pStbDisable.SetText( GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TEXT_DISABLE" ) )
    m_pBtnAccept.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_OK" ) )
    m_pBtnCancel.SetText( GetDisplayStringManager().GetString( "DST_MSG_BTN_CANCEL" ) )

    Show ( False )

    # Links
    LinkMsg( g_EventRpBonusSetup )

    NTL_RETURN( True )

def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CSkillAbiltiySetGui::Destroy" )

    UnLinkMsg( g_EventRpBonusSetup )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRpBonusSetup:
        pData = SDboEventRpBonusSetup( msg.pData )

        pSkillIcon = CNtlSobSkillIcon( pData.pData )
        pSkill = pSkillIcon.GetSobObj()
        pSkillAttr = pSkill.GetSobAttr()
        pSkillTbl = pSkillAttr.GetSkillTbl()

        SetPosPopup( pData.iXPos, pData.iYPos )

        m_bySlotIdx = pSkill.GetSlotIdx()


        # 만약 열려 있었다면 닫아주고 다시 연다. ( Show / Hide 를 제대로 적용하기 위하여 )
        if GetDialogManager().IsOpenDialog( DIALOG_SKILLABILITYSET ):
            GetDialogManager().CloseDialog( DIALOG_SKILLABILITYSET )

        GetDialogManager().OpenDialog( DIALOG_SKILLABILITYSET )

        # 타입 세팅
        ShowAllAbility( False )

        # Tooltip 정보 초기화
        SetMoveToolTipPos()
        memset( m_asTooltipType, 0xFF, len( SAbilityInfo ) * ICONPOS_NUMS )

        for i in range(0, ICONPOS_NUMS):
            SetAbility( i, pSkillTbl.abyRpEffect[i], pSkillTbl.afRpEffectValue[i], pSkillTbl )

        # Focus 세팅
        m_pPanFocus.Show( False )
        if not pSkillAttr.m_bRPBonusAutoMode:
            # 수동 모드
            m_pBtnManual.ClickEnable( False )
        else:
            if pSkillAttr.m_byRPBonusType == DBO_RP_BONUS_TYPE_INVALID:
                # 사용 안함
                m_pBtnDisable.ClickEnable( False )
            else:
                if pSkillAttr.m_byRPBonusType >= DBO_RP_BONUS_TYPE_COUNT:
                    DBO_FAIL( "CSkillAbilitySetGui::HandleEvents - invalid Ability Type!" )
                    return

                if m_abyAbilityIconPos[pSkillAttr.m_byRPBonusType] >= ICONPOS_NUMS:
                    DBO_FAIL( "CSkillAbilitySetGui::HandleEvents - Invalid Icon number!" )
                    return

                m_pPanFocus.SetPosition( m_aIconPosX[ m_abyAbilityIconPos[pSkillAttr.m_byRPBonusType] ], m_aIconPosY[ m_abyAbilityIconPos[pSkillAttr.m_byRPBonusType] ] )
                m_pPanFocus.Show( True )

        RaiseTop()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if not bOpen:
        if GetInfoWndManager().GetRequestGui() == DIALOG_SKILLABILITYSET:
            GetInfoWndManager().ShowInfoWindow(False)

    return 1

def SetPosPopup(self, nX, nY) -> "VOID":
    int nNewX, nNewY
    if nX > (GetDboGlobal().GetScreenWidth()/2):
        nNewX = nX - m_pThis.GetWidth() - 40
    else:
        nNewX = nX + 40

    if nY > (GetDboGlobal().GetScreenHeight()/2):
        nNewY = nY - m_pThis.GetHeight() - 20
    else:
        nNewY = nY + 20

    m_pThis.SetPosition( nNewX , nNewY )

def SetAbility(self, eIconPos, byAbilityType, fValue, pSkillTbl, bEnable=True */) -> "VOID":
    if byAbilityType == DBO_RP_BONUS_TYPE_INVALID:
        if pSkillTbl.dwNextSkillTblidx == INVALID_DWORD:
            return

        # 만약 RPBONUS TYPE이 INVALID값이라면 다음 테이블의 인덱스를 참조한다.
        pNextSkillTbl = Logic_GetSkillDataFromTable( pSkillTbl.dwNextSkillTblidx )

        # 다음 스킬 테이블에 있는 배열 인덱스의 값도 INVALID라면 그 다음 값을 검사하게 해준다.
        # 그리고 이때부터 참조하는 것은 무조건 현재 레벨의 스킬이 아니기 때문에 Disable상태로
        # 표시한다.
        SetAbility( eIconPos, pNextSkillTbl.abyRpEffect[ eIconPos ], pNextSkillTbl.afRpEffectValue[ eIconPos ], pNextSkillTbl, False )
    else:
        if byAbilityType >= DBO_RP_BONUS_TYPE_INVALID:
            DBO_FAIL( "CSkillAbilitySetGui::SetAbility - byAbilityType over from DBO_RP_BONUS_TYPE" )
            return

        if eIconPos >= ICONPOS_NUMS:
            DBO_FAIL( "CSkillAbilitySetGui::SetAbility - eIconPos over from ICONPOS" )
            return

        m_abyAbilityIconPos[ byAbilityType ] = eIconPos

        # Button의 Position
        m_paBtn[ byAbilityType ].SetPosition( m_aIconPosX[ eIconPos ], m_aIconPosY[ eIconPos ] )
        rect = m_paBtn[ byAbilityType ].GetScreenRect()

        # ToolTip의 Info 저장
        m_asTooltipType[eIconPos].byAbilityType = byAbilityType
        m_asTooltipType[eIconPos].fValue = fValue
        m_asTooltipType[eIconPos].byEffectType = pSkillTbl.bySkill_Effect_Type[NTL_SYSTEM_EFFECT_1]
        m_asTooltipType[eIconPos].nX = rect.left
        m_asTooltipType[eIconPos].nY = rect.top

        if not bEnable:
            m_paBtn[ byAbilityType ].ClickEnable( False )

        m_paBtn[ byAbilityType ].Show( True )
        # uiValue 를 참조하여 ToolTip을 달아준다.

def ShowAllAbility(self, bShow) -> "VOID":
    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_paBtn[i].Show( bShow )
        m_paBtn[i].ClickEnable( True )

    m_pBtnManual.ClickEnable( True )
    m_pBtnDisable.ClickEnable( True )

def SelectedAbility(self, byAbilityType, bAutoMode) -> "VOID":
    m_bySelAbilityType = byAbilityType
    m_bSelAutoMode = bAutoMode

    m_pBtnManual.ClickEnable( True )
    m_pBtnDisable.ClickEnable( True )
    m_pPanFocus.Show( False )

    if not bAutoMode:
        m_pBtnManual.ClickEnable( False )
    else:
        if byAbilityType == DBO_RP_BONUS_TYPE_INVALID:
            m_pBtnDisable.ClickEnable( False )
        else:
            rect = m_paBtn[byAbilityType].GetScreenRect()
            rectParent = m_pThis.GetScreenRect()
            rectOffset = rect - rectParent
            m_pPanFocus.SetPosition( rectOffset.left, rectOffset.top )
            m_pPanFocus.Show( True )

def OnClickedBtnClose(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_SKILLABILITYSET )

def OnClickedBtnSetting(self, pComponent) -> "VOID":
    if pComponent == m_paBtn[DBO_RP_BONUS_TYPE_KNOCKDOWN]:
        SelectedAbility( DBO_RP_BONUS_TYPE_KNOCKDOWN , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_RESULT_PLUS]:
        SelectedAbility( DBO_RP_BONUS_TYPE_RESULT_PLUS , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_EP_MINUS]:
        SelectedAbility( DBO_RP_BONUS_TYPE_EP_MINUS , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS]:
        SelectedAbility( DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS]:
        SelectedAbility( DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_COOL_TIME_MINUS]:
        SelectedAbility( DBO_RP_BONUS_TYPE_COOL_TIME_MINUS , True )
    elif pComponent == m_paBtn[DBO_RP_BONUS_TYPE_GUARD_CRASH]:
        SelectedAbility( DBO_RP_BONUS_TYPE_GUARD_CRASH , True )
    elif pComponent == m_pBtnManual:
        SelectedAbility( DBO_RP_BONUS_TYPE_INVALID, False )
    elif pComponent == m_pBtnDisable:
        SelectedAbility( DBO_RP_BONUS_TYPE_INVALID , True )

def OnClickedBtnAccept(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendSkillRpBonusSettingReq( m_bySlotIdx, m_bySelAbilityType, m_bSelAutoMode )
    GetDialogManager().CloseDialog( DIALOG_SKILLABILITYSET )

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if not IsShow():
        return

    nX = CMouse.GetX()
    nY = CMouse.GetY()

    for i in range(0, ICONPOS_NUMS):
        # 마우스가 정해진 위치에 올라오게 되면 그에 알맞은 인포윈도우를 띄워주게 된다.
        if m_rtIconPos[i].PtInRect( nX, nY ) and m_asTooltipType[i].byAbilityType != DBO_RP_BONUS_TYPE_INVALID:
            SetToolTip( m_asTooltipType[i].nX, m_asTooltipType[i].nY, m_asTooltipType[i].byAbilityType, m_asTooltipType[i].fValue, m_asTooltipType[i].byEffectType )

            return

    rectManual = m_pBtnManual.GetScreenRect()
    if rectManual.PtInRect( nX, nY ):
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rectManual.left, rectManual.top, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_MANUAL" ), DIALOG_SKILLABILITYSET )

        return

    rectDisable = m_pBtnDisable.GetScreenRect()
    if rectDisable.PtInRect( nX, nY ):
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rectDisable.left, rectDisable.top, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_INVALID" ), DIALOG_SKILLABILITYSET )

        return

    if GetInfoWndManager().GetRequestGui() == DIALOG_SKILLABILITYSET:
        GetInfoWndManager().ShowInfoWindow(False)

def SetMoveToolTipPos(self) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_rtIconPos[ICONPOS_FIRST_LEFT].SetRectWH( rect.left + 12, rect.top + 38, 46, 46 )
    m_rtIconPos[ICONPOS_FIRST_CENTER].SetRectWH( rect.left + 66, rect.top + 38, 46, 46 )
    m_rtIconPos[ICONPOS_FIRST_RIGHT].SetRectWH( rect.left + 120, rect.top + 38, 46, 46 )
    m_rtIconPos[ICONPOS_SECOND_LEFT].SetRectWH( rect.left + 12, rect.top + 92, 46, 46 )
    m_rtIconPos[ICONPOS_SECOND_CENTER].SetRectWH( rect.left + 66, rect.top + 92, 46, 46 )
    m_rtIconPos[ICONPOS_SECOND_RIGHT].SetRectWH( rect.left + 120, rect.top + 92, 46, 46 )

def SetToolTip(self, nX, nY, byAbilityType, fValue, byEffectType) -> "VOID":
    match byAbilityType:
        case DBO_RP_BONUS_TYPE_KNOCKDOWN:
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_KNOCKDOWN" ), DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_RESULT_PLUS:
            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_RESULT_ABSOLUTE" ), Logic_NumToWchar(fValue))
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer , DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_EP_MINUS:
            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_EP_MINUS" ), Logic_NumToWchar(fValue))
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer, DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS:
            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_KEEPTIME_PLUS" ), Logic_NumToWchar(fValue))
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer, DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS:
            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_CASTING_TIME_MINUS" ), Logic_NumToWchar(fValue))
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer, DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
            awcBuffer = [None] * 512  # was WCHAR[512]
            swprintf_s( awcBuffer, 512, GetDisplayStringManager().GetString( "DST_SKILL_RPBONUS_TOOLTIP_COOLTIME_MINUS" ), Logic_NumToWchar(fValue))
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer, DIALOG_SKILLABILITYSET )
        break
        case DBO_RP_BONUS_TYPE_GUARD_CRASH:
            awcBuffer = [None] * 512  # was WCHAR[512]
        swprintf_s(awcBuffer, 512, GetDisplayStringManager().GetString("DST_SKILL_RPBONUS_TOOLTIP_GUARD_CRASH"), Logic_NumToWchar(fValue))

        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, awcBuffer, DIALOG_SKILLABILITYSET )
        break
        case _:
            break

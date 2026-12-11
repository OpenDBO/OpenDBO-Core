# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillAbilityUseGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillAbilityUseGui.cpp` (533 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillAbilityUseGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

#/ Sound
from GuiSoundDefine import *  # noqa: F403 (it is fine)

# shared
from NtlSkill import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simualtion
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

# result
from NtlResultCode import *  # noqa: F403 (it is fine)

# Dbo
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pSkillAbilityUseGui(NULL)
    def m_pStbNumber(arg0) -> ",":
        def m_pFlaUseIcon(arg0) -> ",":
            def m_bSelected(arg0) -> ",":
                def m_bEnable(arg0) -> ",":
                    def m_byAbilityType(arg0) -> ",":
                        def m_byIconIndex(arg0) -> ",":
                            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pGui, pComponent, byAbilityType) -> "VOID":
    m_pSkillAbilityUseGui = pGui
    m_pFlaUseIcon = pComponent
    m_byAbilityType = byAbilityType

    rect: "CRectangle" = None
    rect.SetRectWH( 44, 44, 20, 30 )

    m_pStbNumber = NTL_NEW gui.CStaticBox( rect, pGui.GetDialog(), GetNtlGuiManager().GetSurfaceManager() )
    m_pStbNumber.CreateFontStd( DEFAULT_FONT, 120, DEFAULT_FONT_ATTR)
    m_pStbNumber.SetTextStyle( COMP_TEXT_VERTICAL_CENTER | COMP_TEXT_CENTER )
    m_pStbNumber.SetEffectMode(TE_SHADOW)
    m_pStbNumber.SetEffectColor(DEFAULT_SHADOW_EFFECT_VALUE)
    m_pStbNumber.SetText(L"")
    m_pStbNumber.Enable( False )

    # Callback
    m_slotFSCallBack = m_pFlaUseIcon.SigFSCallBack().Connect( self, CSkillAbilityUseIcon.OnFSCallBack )
    m_slotMovieEnd = m_pFlaUseIcon.SigMovieEnd().Connect( self, CSkillAbilityUseIcon.OnMovieEnd )
    m_slotMouseDown = m_pFlaUseIcon.SigMouseDown().Connect(self, CSkillAbilityUseIcon.OnMouseDown)

def Destroy(self) -> "VOID":
    NTL_DELETE( m_pStbNumber )

def Update(self, fElapsed) -> "VOID":
    m_pFlaUseIcon.Update( fElapsed )

def GotoStartFrame(self) -> "VOID":
    if m_pFlaUseIcon:
        m_pFlaUseIcon.Invoke( "gotoAndPlay", "%s", "start" )
        m_pFlaUseIcon.RestartMovie()

def GotoEndFrame(self) -> "VOID":
    if m_pFlaUseIcon:
        m_pFlaUseIcon.Invoke( "gotoAndPlay", "%s", "end" )

def GotoAutoFrame(self) -> "VOID":
    if m_pFlaUseIcon:
        m_pFlaUseIcon.Invoke( "gotoAndPlay", "%s", "auto" )

def GotoDisableFrame(self) -> "VOID":
    if m_pFlaUseIcon:
        m_pFlaUseIcon.Invoke( "gotoAndPlay", "%s", "disable" )

def OnFSCallBack(self, pChar1, pChar2) -> "VOID":
    if not strcmp( pChar1, "push" ):
        if m_pFlaUseIcon:
            # Selected
            m_pSkillAbilityUseGui.SelectedSkillAbility( m_byAbilityType )
            m_pSkillAbilityUseGui.ShowAllIcon( False )

            Show( True )
            Select( True )

def OnMovieEnd(self, pComponent) -> "VOID":
    if m_bSelected:
        GetDialogManager().CloseDialog( DIALOG_SKILLABILITYUSE )

def OnMouseDown(self, key) -> None:
    if m_pFlaUseIcon and IsEnable():
        # Selected
        m_pSkillAbilityUseGui.SelectedSkillAbility(m_byAbilityType)
        m_pSkillAbilityUseGui.ShowAllIcon(False)

        Show(True)
        Select(True)

        GotoEndFrame()

def PlayMovie(self, bPlay) -> "VOID":
    m_pFlaUseIcon.PlayMovie( bPlay )

def Show(self, bShow) -> "VOID":
    if bShow:
        Select( False )
    else:
        m_pStbNumber.Clear()

    m_pFlaUseIcon.Show( B2b(bShow) )

def Select(self, bSelect) -> "VOID":
    m_bSelected = bSelect

def Enable(self, bEnable) -> "VOID":
    m_bEnable = bEnable

def IsEnable(self) -> "RwBool":
    return m_bEnable

def GetIconIndex(self) -> "RwUInt8":
    return m_byIconIndex

def IsVisible(self) -> "RwBool":
    return m_pFlaUseIcon.IsVisible()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////
# CSkillAbilityUseGui
#

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    def m_fElapsedTime(f) -> ",":
        def m_byShowIconNum() -> ",":
            def m_pSkillIcon(arg0) -> ",":
                def m_bActive(arg0) -> ",":
                    def m_bInput(arg0) -> ",":
                        def m_bSelected(arg0) -> ",":
                            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CSkillAbilityUseGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\SkillAbilityUse.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority( dDIALOGPRIORITY_DEFAULT )

    m_slotKeyDown = m_pThis.GetGuiManager().SigCaptureKeyDown().Connect( self, CSkillAbilityUseGui.OnKeyDown )

    m_UseIcon[DBO_RP_BONUS_TYPE_KNOCKDOWN].Create( self, (gui.CFlash*)GetComponent("swfKnockDown"), DBO_RP_BONUS_TYPE_KNOCKDOWN )
    m_UseIcon[DBO_RP_BONUS_TYPE_RESULT_PLUS].Create( self, (gui.CFlash*)GetComponent("swfResult"), DBO_RP_BONUS_TYPE_RESULT_PLUS )
    m_UseIcon[DBO_RP_BONUS_TYPE_EP_MINUS].Create( self, (gui.CFlash*)GetComponent("swfEp"), DBO_RP_BONUS_TYPE_EP_MINUS )
    m_UseIcon[DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS].Create( self, (gui.CFlash*)GetComponent("swfKeepTime"), DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS )
    m_UseIcon[DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS].Create( self, (gui.CFlash*)GetComponent("swfCastingTime"), DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS )
    m_UseIcon[DBO_RP_BONUS_TYPE_COOL_TIME_MINUS].Create( self, (gui.CFlash*)GetComponent("swfCoolTime"), DBO_RP_BONUS_TYPE_COOL_TIME_MINUS )
    m_UseIcon[DBO_RP_BONUS_TYPE_GUARD_CRASH].Create( self, (gui.CFlash*)GetComponent("swfGuardCrash"), DBO_RP_BONUS_TYPE_GUARD_CRASH )

    Show( False )
    ShowAllIcon( False )

    LinkMsg( g_EventRpBonusSelect, 0 )
    LinkMsg( g_EventRpBonusAuto, 0 )

    GetNtlGuiManager().AddUpdateFunc( self )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    NTL_FUNCTION( "CSkillAbiltiyUseGui::Destroy" )

    GetNtlGuiManager().RemoveUpdateFunc( self )

    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_UseIcon[i].Destroy()

    UnLinkMsg( g_EventRpBonusSelect )
    UnLinkMsg( g_EventRpBonusAuto )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def InitIcon(self) -> "VOID":
    m_byIconIndex = INVALID_BYTE

def SetIconPos(self, byIndex) -> "VOID":
    m_byIconIndex = byIndex
    m_pFlaUseIcon.SetPosition( m_byIconIndex * dSKILL_ABILITY_WIDTH_OFFSET, 0 )
    m_pStbNumber.SetPosition( m_byIconIndex * dSKILL_ABILITY_WIDTH_OFFSET, 0 )

def SetIconNumber(self) -> None:
    m_pStbNumber.SetText(m_byIconIndex + 1)


def Update(self, fElapsed) -> "VOID":
    if not m_bActive:
        return

    m_fElapsedTime += fElapsed

    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_UseIcon[i].Update( fElapsed )

    if m_fElapsedTime > dSKILL_ABILITY_ELAPSED_TIME and m_bSelected == False:
        GetDialogManager().CloseDialog( DIALOG_SKILLABILITYUSE )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRpBonusSelect:
        if GetDialogManager().IsOpenDialog( DIALOG_SKILL_HTB_RPUSE ):
            return
        if m_bActive:
            GetDialogManager().CloseDialog( DIALOG_SKILLABILITYUSE )

        m_pSkillIcon = CNtlSobSkillIcon(msg.pData)
        pSkill = m_pSkillIcon.GetSobObj()

        if m_pSkillIcon.GetIconState() == CNtlSobIcon.ICON_STATE_COOLING:
            CNtlSLEventGenerator.SysMsg( pSkill.GetOwnerID(), "GAME_SKILL_NOT_READY_TO_BE_CAST" )
            return

        pSkillAttr = pSkill.GetSobAttr()
        pSkillTbl = pSkillAttr.GetSkillTbl()

        GetDialogManager().OpenDialog( DIALOG_SKILLABILITYUSE )

        InitIcon()
        ShowAllIcon( False )

        byIconPos = 0
        for i in range(0, DBO_MAX_RP_BONUS_COUNT_PER_SKILL):
            # if( pSkillTbl->abyRpEffect[i] != 0xFF )
            # {
            SetAbility( byIconPos, pSkillTbl.abyRpEffect[i], pSkillTbl )
            byIconPos += 1
            # }

        SetActive( True )
        m_fElapsedTime = 0.0
        m_bSelected = False
        m_bInput = True

        SetAdjustGui()
    elif msg.Id == g_EventRpBonusAuto:
        if m_bActive:
            GetDialogManager().CloseDialog( DIALOG_SKILLABILITYUSE )

        sAuto = SDboEventRpBonusAuto( msg.pData )

        GetDialogManager().OpenDialog( DIALOG_SKILLABILITYUSE )

        InitIcon()
        ShowAllIcon( False )

        m_UseIcon[ sAuto.byRpBonusType ].SetIconPos( 0 )
        m_UseIcon[ sAuto.byRpBonusType ].Show( True )
        AddShowIcon(1)

        SetAdjustGui()

        m_UseIcon[ sAuto.byRpBonusType ].PlayMovie( True )
        m_UseIcon[ sAuto.byRpBonusType ].GotoAutoFrame()
        m_UseIcon[ sAuto.byRpBonusType ].Select( True )

        SetActive( True )
        m_bSelected = True
        m_bInput = False
        m_fElapsedTime = 0.0


def ShowAllIcon(self, bShow) -> None:
    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_UseIcon[i].Show( bShow )

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Logic_PlayGUISound(GSD_SYSTEM_ABILITY_UI_OPEN)
    else:
        m_fElapsedTime = 0.0
        SetActive( False )
        m_bSelected = False
        ShowAllIcon( False )
        m_bInput = False

    Show( bOpen )

    return 1

def SetActive(self, bActive) -> "VOID":
    m_bActive = bActive

def AddShowIcon(self, byAddIconNum) -> "VOID":
    m_byShowIconNum = (m_byShowIconNum + byAddIconNum)

def SetAdjustGui(self) -> "VOID":
    byIconMax = 0
    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        byIconCur = m_UseIcon[i].GetIconIndex()
        if byIconCur == 0xFF:
            continue

        if byIconMax < byIconCur:
            byIconMax = byIconCur

    nWidth = (byIconMax*dSKILL_ABILITY_WIDTH_OFFSET) + dSKILL_ABILITY_WIDTH_OFFSET
    nHeight = dSKILL_ABILITY_ICON_HEIGHT

    m_pThis.SetSize( nWidth, nHeight )

    rect = m_pThis.GetScreenRect()

    nNewPosX = (GetDboGlobal().GetScreenWidth()*0.5) - (rect.GetWidth()*0.5)
    nNewPosY = (GetDboGlobal().GetScreenHeight()*0.7) - (rect.GetHeight()*0.5)

    m_pThis.SetPosition( nNewPosX, nNewPosY )

def InitIcon(self) -> "VOID":
    m_byShowIconNum = 0

    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        m_UseIcon[i].InitIcon()
        m_UseIcon[i].Enable( False )

def SetAbility(self, byIconIndex, byAbilityType, pSkillTbl, bEnable=True */) -> "VOID":
    if byAbilityType == DBO_RP_BONUS_TYPE_INVALID:
        if pSkillTbl.dwNextSkillTblidx == INVALID_DWORD:
            return

        pNextSkillTbl = Logic_GetSkillDataFromTable( pSkillTbl.dwNextSkillTblidx )

        SetAbility( byIconIndex, pNextSkillTbl.abyRpEffect[ byIconIndex ], pNextSkillTbl, False )
    else:
        if byAbilityType >= DBO_RP_BONUS_TYPE_COUNT:
            DBO_FAIL( "CSkillAbilityUseGui::SetAbility - byAbilityType over DBO_RP_BONUS_TYPE" )
            return

        if byIconIndex >= CSkillAbilityUseIcon.ICONPOS_NUMS:
            DBO_FAIL( "CSkillAbilityUSeGui::SetAbility - byIconIndex over ICONPOS")
            return

        m_UseIcon[byAbilityType].SetIconPos( byIconIndex )
        m_UseIcon[byAbilityType].Show( True )
        m_UseIcon[byAbilityType].Enable( bEnable )

        if bEnable:
            m_UseIcon[byAbilityType].SetIconNumber()

        AddShowIcon(1)

        m_UseIcon[byAbilityType].PlayMovie( True )

        if bEnable:
            m_UseIcon[byAbilityType].GotoStartFrame()
        else:
            m_UseIcon[byAbilityType].GotoDisableFrame()

def SelectedSkillAbility(self, byAbilityType) -> "VOID":
    if m_pSkillIcon:
        pSkill = m_pSkillIcon.GetSobObj()
        Logic_UseProc( pSkill.GetSerialID(), byAbilityType )

        m_bSelected = True

def OnKeyDown(self, pComponent, pDevice, key) -> "VOID":
    if not m_bActive or not m_bInput or m_bSelected:
        return

    if key.m_nState == CKey.PRESSED and key.m_nID & 0x40000000:
        return

    for i in range(0, DBO_RP_BONUS_TYPE_COUNT):
        if m_UseIcon[i].IsEnable():
            if ( key.m_dwVKey - (m_UseIcon[i].GetIconIndex()+49) ) == 0:
                GetInputActionMap().RegisterIgnoreKey( key.m_dwVKey, 1 )

                m_UseIcon[i].OnFSCallBack("push", "")
                m_UseIcon[i].GotoEndFrame()
                m_bInput = False

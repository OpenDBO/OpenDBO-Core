# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PartyMemberGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PartyMemberGui.cpp` (706 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PartyMemberGui import *  # noqa: F403 (it is fine)


# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# dbo
from InfoWndManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from BuffDispObject import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dBUFF_X_OFFSET = 5
    dBUFF_Y_OFFSET = 2

    dBUFF_GAP = 1

    dFLAG_NONE = 0x00
    dFLAG_OTHER_WORLD = 0x01
    dFLAG_LEADER = 0x02
    dFLAG_DEATH = 0x04


#////////////////////////////////////////////////////////////////////////
#	CPartyMemberBuffGui
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pBuff(NULL)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, hHandle) -> "RwBool":
    NTL_FUNCTION( "CPartyMemberBuffGui::Create" )

    if not CNtlPLGui.Create("", "", ""):
        NTL_RETURN(False)

    m_hOwnerHandle = hHandle

    m_pBuff = NTL_NEW CBuffDispGui

    byShowFlag = MAKE_BIT_FLAG(BUFF_TYPE_BLESS) + MAKE_BIT_FLAG(BUFF_TYPE_CURSE)
    m_pBuff.Create(byShowFlag, CBuffDispGui.SMALL_ICONSIZE, dBUFF_X_OFFSET, dBUFF_Y_OFFSET, DIALOG_PARTYMENU, CBuffDispGui.FAKEBUFF)
    m_pBuff.Show(True)

    LinkMsg(g_EventSobInfoUpdate)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CPartyMemberBuffGui::Destroy")

    if m_pBuff:
        m_pBuff.Destroy()
        NTL_DELETE( m_pBuff )

    UnLinkMsg(g_EventSobInfoUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    m_pBuff.Update( fElapsed )

def Show(self, bShow) -> "VOID":
    m_pBuff.Show(bShow)

def SetPosition(self, iXPos, iYPos) -> "VOID":
    m_pBuff.SetMove(CRectangle(iXPos, iYPos, iXPos, iYPos))

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if GetIconMoveManager().IsActive():
        return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CPartyMemberBuffGui::HandleEvents")

    if pMsg.Id == g_EventSobInfoUpdate:
        if Logic_IsUpdateType(EVENT_AIUT_BUFF, pMsg.pData) == False:
            NTL_RETURNVOID()

        pEvent = SNtlEventSobInfoUpdate( pMsg.pData )
        if pEvent.hSerialId != m_hOwnerHandle:
            NTL_RETURNVOID()


        pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
        pMember = sPartyMember( pParty.GetMemberbyKey(m_hOwnerHandle) )
        NTL_ASSERT(pMember, "CPartyMemberBuffGui::HandleEvents, Not exist party member of handle : " << m_hOwnerHandle)
        m_pBuff.SetBuffAll( pMember.pFakeBuffContainer )

    NTL_RETURNVOID()


#////////////////////////////////////////////////////////////////////////
#	CPartyMemberGui
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_hSerial(INVALID_SERIAL_ID)
    ,m_byMouse(INVALID_BYTE)
,m_byDisplayFlag(dFLAG_NONE)
,m_pBuff(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, hSerial, pcText, byClass) -> "RwBool":
    NTL_FUNCTION( "CPartyMemberGui::Create" )

    if not CNtlPLGui.Create("gui\\PartyMember.rsr", "gui\\PartyMember.srf", "gui\\PartyMember.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_PARTY_MENU)

    rect: "CRectangle" = None

    # 종족과 직업 그림
    m_pTributarySimbol = (gui.CPanel*)GetComponent( "TributaryPanel" )

    # 파티 맴버 스태틱
    rect.SetRectWH(19, 4, 104, 20)
    m_pNameStatic = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pNameStatic.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pNameStatic.SetEffectMode(TE_SHADOW)
    m_pNameStatic.SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE)
    m_pNameStatic.SetText(pcText)
    m_pNameStatic.Enable(False)

    # LP 게이지
    m_pLPGauge = (gui.CProgressBar*)GetComponent( "LPGauge" )
    m_pLPGauge.Enable(False)
    #
    # // LP 스태틱
    # rect.SetRectWH(32, 25, 42, 13);
    # m_pLPStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_RIGHT);
    # m_pLPStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pLPStatic->SetEffectMode(TE_SHADOW);
    # m_pLPStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pLPStatic->Enable(false);
    #
    # // 슬래쉬 스태틱
    # rect.SetRectWH(74, 25, 4, 13);
    # m_pLPSlachStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_CENTER);
    # m_pLPSlachStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pLPSlachStatic->SetEffectMode(TE_SHADOW);
    # m_pLPSlachStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pLPSlachStatic->SetText("/");
    # m_pLPSlachStatic->Enable(false);
    #
    # // MaxLP 스태틱
    # rect.SetRectWH(78, 25, 42, 13);
    # m_pMaxLPStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_LEFT);
    # m_pMaxLPStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pMaxLPStatic->SetEffectMode(TE_SHADOW);
    # m_pMaxLPStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pMaxLPStatic->Enable(false);
    # EP 게이지
    m_pEPGauge = (gui.CProgressBar*)GetComponent( "EPGauge" )
    m_pEPGauge.Enable(False)

    #
    # // EP 스태틱
    # rect.SetRectWH(32, 34, 42, 13);
    # m_pEPStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_RIGHT);
    # m_pEPStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pEPStatic->SetEffectMode(TE_SHADOW);
    # m_pEPStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pEPStatic->Enable(false);
    #
    # // 슬래쉬 스태틱
    # rect.SetRectWH(74, 34, 4, 13);
    # m_pEPSlachStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_CENTER);
    # m_pEPSlachStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pEPSlachStatic->SetEffectMode(TE_SHADOW);
    # m_pEPSlachStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pEPSlachStatic->SetText("/");
    # m_pEPSlachStatic->Enable(false);
    #
    # // MaxLP 스태틱
    # rect.SetRectWH(78, 34, 42, 13);
    # m_pMaxEPStatic = NTL_NEW gui::CStaticBox( rect, m_pThis, GetNtlGuiManager()->GetSurfaceManager(), COMP_TEXT_LEFT);
    # m_pMaxEPStatic->CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR);
    # m_pMaxEPStatic->SetEffectMode(TE_SHADOW);
    # m_pMaxEPStatic->SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE);
    # m_pMaxEPStatic->Enable(false);
    # 레벨
    rect.SetRectWH(5, 28, 22, 13)
    m_pLevel = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pLevel.CreateFontStd( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pLevel.SetEffectMode(TE_SHADOW)
    m_pLevel.SetEffectValue(DEFAULT_SHADOW_EFFECT_VALUE)
    m_pLevel.Clear()
    m_pLevel.Enable(False)

    # 다른 월드에 있는 파티원의 패널
    m_srfOtherWorldPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfAbsentee" ) )

    # 사망시 패널
    m_srfDeathPanel.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfDeathPanel" ) )

    # 리더 마크
    m_srfLeaderMark.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfPartyLeaderMark_for_MemberGui" ) )
    m_srfLeaderMark.SetPositionfromParent(12, 12)

    # 사망 마크
    m_srfDeathMark.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfDeathMark_for_MemberGui" ) )
    m_srfDeathMark.SetPositionfromParent(12, 12)

    # 멀리 떨어진 파티원
    m_srfTooFarMark.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfTooFarMark_for_MemberGui" ) )
    m_srfTooFarMark.SetPositionfromParent(12, 12)

    # LP 경고 표시등
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "PartyMember.srf", "srfWarning" )
    m_feEmergency.SetSurface( surface )
    m_feEmergency.SetTime( 1000.0, 0.5 )
    m_feEmergency.SetAlpha( 0, 255 )
    m_feEmergency.SetSize( surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetWidth() + 5, surface.m_Original.rtRect.GetHeight(), surface.m_Original.rtRect.GetHeight() + 5 )


    # 종족과 직업 그림
    SetClass(byClass)

    # 버프 윈도우
    m_pBuff = NTL_NEW CPartyMemberBuffGui
    m_pBuff.Create(hSerial)

    # 맴버 핸들 저장
    m_hSerial = hSerial

    # sig
    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CPartyMemberGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CPartyMemberGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CPartyMemberGui.OnMove )
    m_slotMouseEnter = m_pThis.SigMouseEnter().Connect( self, CPartyMemberGui.OnMouseEnter )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CPartyMemberGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CPartyMemberGui.OnMouseLeave )
    m_slotPostPaint = m_pLevel.SigPaint().Connect( self, CPartyMemberGui.OnPostPaint )

    Show(True)

    LinkMsg(g_EventPartyUpdateValue)
    LinkMsg(g_EventIconPopupResult)
    LinkMsg(g_EventChangeCharName)

    GetNtlGuiManager().AddUpdateFunc(self)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CPartyMemberGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_JUST_WTEXT or GetInfoWndManager().GetRequestGui() == DIALOG_PARTYMENU:
        GetInfoWndManager().ShowInfoWindow( False )

    if m_pBuff:
        m_pBuff.Destroy()
        NTL_DELETE(m_pBuff)

    UnLinkMsg(g_EventPartyUpdateValue)
    UnLinkMsg(g_EventIconPopupResult)
    UnLinkMsg(g_EventChangeCharName)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pBuff.Update(fElapsed)
    m_feEmergency.Update(fElapsed)

def GetHandle(self) -> "SERIAL_HANDLE":
    return m_hSerial

def SetLP(self, iValue, iMaxValue) -> "VOID":
    if iValue / iMaxValue < dLPWARNING_RATE and iValue > 0:
        if not m_feEmergency.IsWork():
            m_feEmergency.StartProc( True )
    else:
        if m_feEmergency.IsWork():
            m_feEmergency.EndProc()

    m_pLPGauge.SetRange(0, iMaxValue)
    m_pLPGauge.SetPos(iValue)

    #m_pLPStatic->SetText(iValue);
    #m_pMaxLPStatic->SetText(iMaxValue);

    if iValue == 0:
        BIT_FLAG_SET(m_byDisplayFlag, dFLAG_DEATH)
    else:
        BIT_FLAG_UNSET(m_byDisplayFlag, dFLAG_DEATH)

        if GetInfoWndManager().GetInfoWndState() == CInfoWndManager.INFOWND_JUST_WTEXT or GetInfoWndManager().GetRequestGui() == DIALOG_PARTYMENU:
            GetInfoWndManager().ShowInfoWindow( False )

def SetEP(self, iValue, iMaxValue) -> "VOID":
    m_pEPGauge.SetRange(0, iMaxValue)
    m_pEPGauge.SetPos(iValue)

    #m_pEPStatic->SetText(iValue);
    #m_pMaxEPStatic->SetText(iMaxValue);

def SetLevel(self, byLevel) -> "VOID":
    m_pLevel.SetText(byLevel)

def SetClass(self, byClass) -> "VOID":
    pSurfaceList = m_pTributarySimbol.GetSurface()
    rtRect = m_pTributarySimbol.GetPosition()
    rClassIconSurface = Logic_GetPCClassIconSurface(byClass, False)

    m_byClass = byClass

    pSurfaceList.clear()

    m_pTributarySimbol.AddSurface(rClassIconSurface)
    m_pTributarySimbol.SetPosition(rtRect.left, rtRect.top)
    m_pTributarySimbol.SetToolTip(Logic_GetClassName(m_byClass))

def SetLeader(self, bLeader) -> "VOID":
    if bLeader:
        m_pNameStatic.SetTextColor(RGB(255, 219, 71), True)
        BIT_FLAG_SET(m_byDisplayFlag, dFLAG_LEADER)
    else:
        m_pNameStatic.SetTextColor(RGB(255, 255, 255), True)
        BIT_FLAG_UNSET(m_byDisplayFlag, dFLAG_LEADER)

def SetOtherWorld(self, bOtherWorld) -> "VOID":
    if bOtherWorld:
        BIT_FLAG_SET(m_byDisplayFlag, dFLAG_OTHER_WORLD)
    else:
        BIT_FLAG_UNSET(m_byDisplayFlag, dFLAG_OTHER_WORLD)

def SetCurEmergencyPulse(self, fPulse) -> "VOID":
    m_feEmergency.SetCurrentPulseTime(fPulse)

def SetEmergencyState(self, bState) -> "VOID":
    m_feEmergency.SetBeginState(bState)

def GetCurEmergencyPulse(self) -> "RwReal":
    if m_feEmergency.IsWork() == False:
        return -1.

    return m_feEmergency.GetCurrentPulseTime()

def GetEmergencyState(self) -> "RwBool":
    return m_feEmergency.GetState()

def ShowBuff(self, bShow) -> "VOID":
    m_pBuff.Show(bShow)

def OnMouseDown(self, key) -> "VOID":
    m_byMouse = key.m_nID

def OnMouseUp(self, key) -> "VOID":
    if m_byMouse != key.m_nID:
        m_byMouse = INVALID_BYTE
        return

    m_byMouse = INVALID_BYTE

    if key.m_nID != UD_LEFT_BUTTON and key.m_nID != UD_RIGHT_BUTTON:
        return


    if key.m_nID == UD_LEFT_BUTTON:
        hTargetSerialId = m_hSerial

        Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

        hTargetSerialId = GetDboGlobal().GetCommunityTarget()

        if m_hSerial != hTargetSerialId:
            if hTargetSerialId != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.CommuTargetRelease(hTargetSerialId)

            if GetDialogManager().GetDialog(DIALOG_TARGER_UI).IsShow() == False:
                CNtlSLEventGenerator.CommuTargetSelect(None, m_hSerial, m_pNameStatic.GetText().c_str(), COMMU_TARGET_PARTY)

        if GetNtlSLGlobal().IsSkillSelectMode():
            Logic_UseProc(GetNtlSLGlobal().GetSkillSelectModeHandle(), INVALID_BYTE, Logic_GetAvatarTargetHandle(), False)

            if GetNtlSLGlobal().IsSkillSelectMode():
                CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
    elif key.m_nID == UD_RIGHT_BUTTON:
        if Logic_I_am_PartyLeader():
            rect = GetPosition()
            CDboEventGenerator.IconPopupShow(True, m_hSerial, PLACE_SUB_PARTYMEMBERUI, 0, rect.right - NTL_ITEM_ICON_SIZE, rect.top - NTL_ITEM_ICON_SIZE)

def OnMove(self, nX, nY) -> "VOID":
    rectParent = GetPosition()
    rtScreen = m_pThis.GetScreenRect()

    m_srfOtherWorldPanel.SetPositionbyParent(rectParent.left, rectParent.top)
    m_srfDeathPanel.SetPositionbyParent(rectParent.left, rectParent.top)

    m_srfLeaderMark.SetPositionbyParent(rectParent.left, rectParent.top)
    m_srfDeathMark.SetPositionbyParent(rectParent.left, rectParent.top)
    m_srfTooFarMark.SetPositionbyParent(rectParent.left, rectParent.top)

    m_pBuff.SetPosition(rectParent.left, rectParent.bottom)

    RwInt32 nCenterX, nCenterY
    surface = m_feEmergency.GetSurface()
    surface.m_Original.rtRect.GetCenterPosition( nCenterX, nCenterY )
    m_feEmergency.SetCenterPos( rtScreen.left + nCenterX, rtScreen.top + nCenterY + 2)

def OnMouseEnter(self, pComponent) -> "VOID":
    pSobObj = GetNtlSobManager().GetSobObject(m_hSerial)
    if pSobObj:
        GetCursorManager().SetDesignatedCursor( CCursorManager.CS_BATTLE_TARGET )

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if BIT_FLAG_TEST(m_byDisplayFlag, dFLAG_DEATH):
        if GetInfoWndManager().GetInfoWndState() != CInfoWndManager.INFOWND_JUST_WTEXT and GetInfoWndManager().GetRequestGui() != DIALOG_PARTYMENU:
            pText = GetDisplayStringManager().GetString("DST_KNOCKDOWN")
            rtScreen = m_pThis.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left, rtScreen.top, pText, DIALOG_PARTYMENU )

        return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )
    GetCursorManager().SetDesignatedCursor( CCursorManager.CS_INVALID_CURSOR )

def OnPostPaint(self) -> "VOID":
    # 마크
    if BIT_FLAG_TEST(m_byDisplayFlag, dFLAG_DEATH):
        m_srfDeathMark.Render()
    elif BIT_FLAG_TEST(m_byDisplayFlag, dFLAG_LEADER):
        m_srfLeaderMark.Render()

    m_feEmergency.Render()

    # 패널
    if BIT_FLAG_TEST(m_byDisplayFlag, dFLAG_DEATH):
        m_srfDeathPanel.Render()
    elif BIT_FLAG_TEST(m_byDisplayFlag, dFLAG_OTHER_WORLD):
        m_srfTooFarMark.Render()
        m_srfOtherWorldPanel.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CPartyMemberGui::HandleEvents")

    if msg.Id == g_EventPartyUpdateValue:
        pPacket = SNtlEventPartyUpdate(msg.pData)

        match pPacket.iMessage:
            case PMT_PARTY_LEADER_CHANGE:
                if m_hSerial == pPacket.hSerialId:
                    SetLeader(True)
                else:
                    SetLeader(False)

                break
            case PMT_EP:
                if m_hSerial == pPacket.hSerialId:
                    SetEP(pPacket.uiValue, pPacket.iValue2)

                break
            case PMT_LP:
                if m_hSerial == pPacket.hSerialId:
                    SetLP(pPacket.uiValue, pPacket.iValue2)

                break
            case PMT_LEVEL:
                if m_hSerial == pPacket.hSerialId:
                    SetLevel(pPacket.uiValue)

                break
            case PMT_CLASS:
                if m_hSerial == pPacket.hSerialId:
                    SetClass(pPacket.uiValue)

                break
    elif msg.Id == g_EventIconPopupResult:
        pPacket = SDboEventIconPopupResult(msg.pData)
        if pPacket.nSrcPlace != PLACE_SUB_PARTYMEMBERUI:
            return

        if m_hSerial != pPacket.uiSerial:
            return

        if pPacket.nWorkId == PMW_PARTY_LEADER_CHANGE:
            # 파티장 위임
            GetDboGlobal().GetGamePacketGenerator().SendPartyChangeLeader(m_hSerial)
        elif pPacket.nWorkId == PMW_PARTY_KICK_OUT:
            # 파티 강퇴
            GetDboGlobal().GetGamePacketGenerator().SendPartyKickOut(m_hSerial)
    elif msg.Id == g_EventChangeCharName:
        if IsShow():
            pEvent = SNtlEventChangeCharName(msg.pData)

            if _wcsicmp(m_pNameStatic.GetText().c_str(), pEvent.wchOldCharName) == 0:
                m_pNameStatic.SetText(pEvent.wchCharName)

    NTL_RETURNVOID()

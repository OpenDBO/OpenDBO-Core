# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HpGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/HpGui.cpp` (1178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "precomp_dboclient.h"
from HpGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLMailSystem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# GameTable
from ItemTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from BuffDispObject import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)

PCSTATUS_UPDATE_INFOWND_TIME = 1.0

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self, arg1) -> "VOID":
    m_fCurrentRPChargingTime = 0.0
    m_fRPChargingTime = 0.0
    m_fDestValue = 0.0
    m_fCurrentValue = 0.0
    m_nMaxValue = 100
    m_eRPChargeType = TYPE_NONE

    m_hSound = INVALID_SOUND_HANDLE
    m_pBuff = None

    m_pnlWeight = None
    m_byWeightLevel = INVALID_BYTE

    m_eAirColor = TYPE_DISABLE

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHpGui::Create")

    if not CNtlPLGui.Create("", "gui\\Aggro.srf", ""):
        NTL_RETURN(False)

    if not CNtlPLGui.Create("", "gui\\AirPoint.srf", ""):
        NTL_RETURN(False)

    if not CNtlPLGui.Create("", "gui\\HpScouter.srf", ""):
        NTL_RETURN(False)

    if not CNtlPLGui.Create("", "gui\\StatusBar.srf", "gui\\HP.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgPcStatus")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    m_ppgbHp = (gui.CProgressBar*)GetComponent("pgbLP")
    m_ppgbEp = (gui.CProgressBar*)GetComponent( "pgbEP" )
    m_ppgbRp = (gui.CProgressBar*)GetComponent( "pgbRP" )
    m_ppgbRpBall = (gui.CProgressBar*)GetComponent( "pgbRPBall" )
    m_sttLevel = (gui.CStaticBox*)GetComponent("sttLevel")
    m_sttHp = (gui.CStaticBox*)GetComponent("sttLP")
    m_sttMp = (gui.CStaticBox*)GetComponent("sttEP")

    m_ppnlAggro = (gui.CPanel*)GetComponent("pnlAggro")
    m_psttTargetAggroPoint = (gui.CStaticBox*)GetComponent("sttTargetAggroPoint")
    m_ppnlAggro.SetToolTip(GetDisplayStringManager().GetString("DST_AGGROPT_AVATAR"))


    m_ppnlRpBack = (gui.CPanel*)GetComponent( "pnlRPBack" )
    m_ppnlRpBallBack = (gui.CPanel*)GetComponent( "pnlRPBall" )
    m_psttNickName = (gui.CStaticBox*)GetComponent("sttNickName")
    m_pbtnAvatar = (gui.CButton*)GetComponent( "btnAvatarSelect" )

    m_pbtnPost = (gui.CButton*)GetComponent( "btnPostButton" )

    m_ppnlBattleCombating = (gui.CPanel*)GetComponent("pnlBattleCombating")
    m_ppnlBattleCombatingToolTip = (gui.CPanel*)GetComponent("pnlBattleCombatingToolTip")
    m_ppnlBattleCombatingToolTip.SetToolTip(GetDisplayStringManager().GetString("DST_TIPS_BATTLECOMBATING"))

    # flight
    m_ppnlAirPoint = (gui.CPanel*)GetComponent("pnlAirPoint")
    m_ppnlAirPoint.SetToolTip(GetDisplayStringManager().GetString("DST_AIR_CAN_NOT_FLY"))
    m_psttAirHeight = (gui.CStaticBox*)GetComponent("sttAirHeight")
    m_psttAirPoint = (gui.CStaticBox*)GetComponent("sttAirPoint")

    # scouter
    m_pPn_HpScouterBg = (gui.CPanel*)GetComponent("Pn_HpScouterBg")
    m_pBtn_HpScouterOption = (gui.CButton*)GetComponent("Btn_HpScouterOption")
    m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_NON"))

    m_pnlBattleAttributeWeapon = (gui.CPanel*)GetComponent("pnlBattleAttributeWeapon")
    m_pnlBattleAttributeArmor = (gui.CPanel*)GetComponent("pnlBattleAttributeArmor")
    m_pnlBattleAttributeWeapon.Show(True)
    m_pnlBattleAttributeArmor.Show(True)

    m_slotWeaponMouseEnter = m_pnlBattleAttributeWeapon.SigMouseEnter().Connect(self, CHpGui.OnMouseBattleAttrAttackEnter)
    m_slotWeaponMouseLeave = m_pnlBattleAttributeWeapon.SigMouseLeave().Connect(self, CHpGui.OnMouseBattleAttrAttackLeave)
    m_slotArmorMouseEnter = m_pnlBattleAttributeArmor.SigMouseEnter().Connect(self, CHpGui.OnMouseBattleAttrDefenseEnter)
    m_slotArmorMouseLeave = m_pnlBattleAttributeArmor.SigMouseLeave().Connect(self, CHpGui.OnMouseBattleAttrDefenseLeave)

    # weight level icon, top-right of the bar like TW (it draws the 32x32 srfLimitBuff at screen 239,4 with the dialog at 5,2)
    rtWeight: "CRectangle" = None
    rtWeight.SetRectWH(234, 2, 32, 32)
    m_pnlWeight = NTL_NEW gui.CPanel(rtWeight, m_pThis, GetNtlGuiManager().GetSurfaceManager())
    m_slotWeightMouseEnter = m_pnlWeight.SigMouseEnter().Connect(self, CHpGui.OnMouseWeightEnter)
    m_slotWeightMouseLeave = m_pnlWeight.SigMouseLeave().Connect(self, CHpGui.OnMouseWeightLeave)
    UpdateWeight()

    m_slotMove = m_pThis.SigMove().Connect(self, CHpGui.OnMove)
    m_sloTracking = m_pThis.SigResize().Connect(self, CHpGui.OnResize)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHpGui.OnPaint)
    m_slotPaintLast = m_pbtnPost.SigPaint().Connect(self, CHpGui.OnPaintLast)
    m_slotClickPost = m_pbtnPost.SigClicked().Connect(self, CHpGui.OnClickPost)
    m_slogPaintPost = m_pbtnPost.SigPaint().Connect(self, CHpGui.OnPaintPost)
    # m_slotPowerPaint = m_ppnlPowerText->SigPaint().Connect( this, &CHpGui::OnPowerPaint );
    # m_slotPowerMove = m_ppnlPowerText->SigMove().Connect( this, &CHpGui::OnPowerMove )
    m_slotAvatarFocused = m_pbtnAvatar.SigFocused().Connect(self, CHpGui.OnAvatarFocused)
    m_slotAvatarClick = m_pbtnAvatar.SigClicked().Connect(self, CHpGui.OnAvatarClick)

    # AvatarBtn은 버튼이 아닌것처럼. 사운드 없애기
    m_pbtnAvatar.SetClickSound( None )
    m_pbtnAvatar.SetDisableSound( None )
    m_pbtnAvatar.SetFocusSound( None )

    # RP는 0으로 세팅
    m_ppgbRp.SetRange( 0, 100 )
    m_ppgbRp.SetPos( 0 )

    m_ppgbRpBall.SetRange( 0, 7 )
    m_ppgbRpBall.SetPos( 0 )

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        NTL_RETURN(False)

    pLOBBY_CHARACTER = pLobby.GetCharacter( pLobby.GetSelectedCharacterIndex() )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURN(False)

    m_psttNickName.SetText(pLOBBY_CHARACTER.tSummary.awchName)

    # Tooltip
    m_ppgbRpBall.SetToolTip( GetDisplayStringManager().GetString( "DST_RPBALL_TOOLTIP" ) )
    m_sttLevel.SetToolTip( GetDisplayStringManager().GetString( "DST_STATUS_LEVEL" ) )

    rect = m_pThis.GetScreenRect()
    m_surCharacter.SetRectWH( rect.left + 10, rect.top + 7, 81, 81 )
    m_surCharacter.SetFilterTexture( Logic_CreateTexture( "8181.png" ) )



    # Buff
    m_pBuff = NTL_NEW CBuffDispGui
    NTL_ASSERT( m_pBuff, "CHpGui::Create : Buff is not allocated. Not enough memory" )

    byShowFlag = MAKE_BIT_FLAG(BUFF_TYPE_BLESS) + MAKE_BIT_FLAG(BUFF_TYPE_CURSE) + MAKE_BIT_FLAG(BUFF_TYPE_SUB)
    m_pBuff.Create(byShowFlag, CBuffDispGui.NORMAL_ICONSIZE, 5, 5, DIALOG_HP )
    m_pBuff.Show( True )

    # Effect
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", "srfEmergencyEffect" )
    m_feEmergency.SetSurface( surface )
    m_feEmergency.SetTime( 0.0, 0.5 )
    m_feEmergency.SetAlpha( 0, 255 )
    m_feEmergency.SetSize( surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetWidth() + 5, surface.m_Original.rtRect.GetHeight(), surface.m_Original.rtRect.GetHeight() + 5 )

    m_feNewMail.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", "srfEffectNewMail" ) )
    m_feNewMail.SetTime( 0.0, 0.5 )
    m_feNewMail.SetAlpha( 0, 150 )

    m_feMailFull.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", "srfEffectMailFull" ) )
    m_feMailFull.SetTime( 0.0, 0.5 )
    m_feMailFull.SetAlpha( 0, 150 )

    m_feBattleCombat.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("StatusBar.srf", "srfBattleCombatingFlicker"))
    m_feBattleCombat.SetTime(0.0, 0.5)
    m_feBattleCombat.SetAlpha(0, 150)

    acBuffer = ""
    WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_STATUS"), -1, acBuffer, 256, None, None)
    m_pbtnPost.SetToolTip(acBuffer)

    # hidden by default
    m_ppnlAggro.Show(False)

    # hidden by default
    m_ppnlBattleCombating.Show(False)
    m_ppnlBattleCombatingToolTip.Show(False)
    m_feBattleCombat.SetRenderTop(True)

    # disable air default
    m_ppnlAirPoint.Show(False)
    m_surMidAir.Show(False)

    # Event link
    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventPartyUpdateValue, 0)
    LinkMsg(g_EventUpdateRP)
    LinkMsg(g_EventUpdateRpStock)
    LinkMsg(g_EventMailSystemNfy, 0)
    LinkMsg(g_EventGameServerChangeOut)
    LinkMsg(g_EventRPCharge)
    LinkMsg(g_EventBattleCombatMode)
    LinkMsg(g_EventEnableAir)
    LinkMsg(g_EventSetAp)
    LinkMsg(g_EventSobUpdateLPStatusNfy)
    LinkMsg(g_EventChangeCharName)
    LinkMsg(g_EventScouter)

    # Update Link
    GetNtlGuiManager().AddUpdateBeforeFunc( self )
    GetNtlGuiManager().AddUpdateFunc( self )

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CHpGui::Destroy")

    # Buff
    if m_pBuff:
        m_pBuff.Destroy()
        NTL_DELETE( m_pBuff )

    Logic_DeleteTexture( m_surCharacter.GetFilterTexture() )
    m_surCharacter.UnsetFilterTexture()

    # Event unlink
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventPartyUpdateValue)
    UnLinkMsg(g_EventUpdateRP)
    UnLinkMsg(g_EventUpdateRpStock)
    UnLinkMsg(g_EventMailSystemNfy)
    UnLinkMsg(g_EventGameServerChangeOut)
    UnLinkMsg(g_EventRPCharge)
    UnLinkMsg(g_EventBattleCombatMode)
    UnLinkMsg(g_EventEnableAir)
    UnLinkMsg(g_EventSetAp)
    UnLinkMsg(g_EventSobUpdateLPStatusNfy)
    UnLinkMsg(g_EventChangeCharName)
    UnLinkMsg(g_EventScouter)

    # Update Unlink
    GetNtlGuiManager().RemoveUpdateBeforeFunc( self )
    GetNtlGuiManager().RemoveUpdateFunc( self )

    m_surMidAir.UnsetTexture()

    NTL_DELETE( m_pnlWeight )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if m_eRPChargeType != TYPE_NONE:
        m_fCurrentRPChargingTime += fElapsed

        if m_fCurrentRPChargingTime >= m_fRPChargingTime:
            m_fCurrentRPChargingTime = m_fRPChargingTime

            if m_eRPChargeType == TYPE_DECREASE_END:
                m_eRPChargeType = TYPE_NONE

        fValue = gui.GetResultLineInterpolation( m_fCurrentRPChargingTime, m_fRPChargingTime, m_fCurrentValue, m_fDestValue )

        SetRPValue( fValue, m_nMaxValue )
        Logic_SetRp( GetNtlSLGlobal().GetSobAvatar(), fValue )

        #CHAR buf[256];
        #sprintf_s( buf, 256, "value : %f, charging : %d, CurrentTime : %f, ChargingTime : %f", fValue, m_eRPChargeType, m_fCurrentRPChargingTime, m_fRPChargingTime );
        #NTL_WARNING( 0, buf );

    # m_LPGaugeAnimation.Update( fElapsed, m_ppgbHp );
    # m_EPGagueAnimation.Update( fElapsed, m_ppgbEp );

    m_pBuff.Update( fElapsed )

    UpdateAir()

    m_feEmergency.Update( fElapsed )
    m_feNewMail.Update( fElapsed )
    m_feMailFull.Update( fElapsed )
    m_feBattleCombat.Update(fElapsed)

def UpdateBeforeCamera(self, fElapsed) -> None:
    if not IsShow():
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pCharProxy = CNtlSobCharProxy(pSobAvatar.GetSobProxy())
    m_texCharacter.Load(pCharProxy.UIPcStatusBarRender())
    m_surCharacter.SetTexture( m_texCharacter )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )
    m_pBuff.Show( bOpen )
    m_pPn_HpScouterBg.Show(bOpen)

    return 1

def IsMouseOnAvatar(self, arg1) -> "RwBool":
    return ( m_pbtnAvatar.IsFocused() ) ? True : False

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CHpGui::HandleEvents")

    if pMsg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate(pMsg.pData)
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

        if pSobAvatar.GetSerialID() != pUpdate.hSerialId:
            NTL_RETURNVOID()

        if pUpdate.uiUpdateType & EVENT_AIUT_ATTR:
            uiHp = Logic_GetLp(pSobAvatar)
            uiMaxHp = Logic_GetMaxLp(pSobAvatar)
            uiEp = Logic_GetEp(pSobAvatar)
            uiMaxEp = Logic_GetMaxEp(pSobAvatar)
            byLevel = Logic_GetLevel(pSobAvatar)

            m_nMaxValue = Logic_GetMaxRp(pSobAvatar)
            m_ppgbRp.SetRange(0, m_nMaxValue)
            nRp = Logic_GetRp(pSobAvatar)
            m_ppgbRp.SetPos(nRp)

            m_sttLevel.SetText(byLevel)
            m_ppgbHp.SetRange(0, uiMaxHp)
            m_ppgbHp.SetPos(uiHp)
            #m_LPGaugeAnimation.SetValue( uiHp, uiMaxHp, m_ppgbHp, TRUE );
            m_ppgbEp.SetRange( 0, uiMaxEp )
            m_ppgbEp.SetPos(uiEp)
            #m_EPGagueAnimation.SetValue( uiEp, uiMaxEp, m_ppgbEp, TRUE );
            m_sttHp.Format("%u / %u",uiHp,uiMaxHp)
            m_sttMp.Format("%u / %u",uiEp,uiMaxEp)

            CalcBattleAttribute()

        # weight changes with the equipment and the weight limit attribute
        if pUpdate.uiUpdateType & (EVENT_AIUT_ATTR | EVENT_AIUT_ITEM):
            UpdateWeight()

        if pUpdate.uiUpdateType & EVENT_AIUT_BUFF:
            m_pBuff.SetBuffAll(pSobAvatar.GetSerialID() )

        # Avatar가 초기 생성된 후 GUI에 데이터 입력하라는 최초 단일의 시그널이 EVENT_AIUT_SKILL.
        if pUpdate.uiUpdateType & EVENT_AIUT_SKILL:
            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
            SetMaxRPBall(pAvatarInfo.byMaxRpStock)

        # 실신 상태 일때는 모든 RP, RPBall은 수동으로 리셋한다.
        if pUpdate.uiUpdateType & EVENT_AIUT_DIE:
            SetRPValue( 0, m_nMaxValue )
            m_ppgbRpBall.SetPos( 0 )

            Logic_SetRp( pSobAvatar, 0, m_nMaxValue )
            Logic_SetRpStock( pSobAvatar, 0 )
            m_eRPChargeType = TYPE_NONE
    elif pMsg.Id == g_EventSobUpdateLPStatusNfy:
        pData = SNtlEventSobUpdateLPStatusNfy( pMsg.pData )

        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            if pData.bEmergency:
                if not m_feEmergency.IsWork():
                    m_feEmergency.StartProc( True )

                    m_hSound = Logic_PlayGUISound(GSD_HEART_BEAT)
            else:
                if m_feEmergency.IsWork():
                    m_feEmergency.EndProc()
                    GetSoundManager().Stop( m_hSound )
    elif pMsg.Id == g_EventPartyUpdateValue:
        pPacket = SNtlEventPartyUpdate(pMsg.pData)

        match pPacket.iMessage:
            case PMT_PARTY_LEADER_CHANGE:
                if pPacket.hSerialId == Logic_GetAvatarHandle():
                    m_psttNickName.SetColor(255, 255, 0)
                else:
                    m_psttNickName.SetColor(255, 255, 255)

                break
    elif pMsg.Id == g_EventRPCharge:
        pData = SDboEventRPCharge( pMsg.pData )
        m_fCurrentRPChargingTime = 0.0

        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
        pAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )

        if pData.bStop:
            m_eRPChargeType = TYPE_NONE
        else:
            m_fCurrentValue = pAvatarInfo.sCharPf.wCurRP

            if pData.bIncrease:
                m_fDestValue = pAttr.GetMaxRp()
                m_fRPChargingTime = ( m_fDestValue - m_fCurrentValue ) / ( pAttr.m_wRpRegen / 1 )
                m_eRPChargeType = TYPE_INCREASE
            else:
                m_fDestValue = 0.0
                m_fRPChargingTime = m_fCurrentValue / ( pAttr.m_wRpDimimutionRate / 4 )
                m_eRPChargeType = TYPE_DECREASE

        #CHAR buf[256];
        #sprintf_s( buf, 256, "RPCharge bIncrease : %d, bStop : %d, lastRPRegen : %u, lastDimimutionRate : %u, currentRP = %d", pData->bIncrease, pData->bStop, pAttr->m_wLastRpRegen, pAttr->m_wLastRpDimimutionRate, pAttr->GetRp() );
        #NTL_WARNING( 0, buf );
    elif pMsg.Id == g_EventUpdateRP:
        pData = SDboEventUpdateRP( pMsg.pData )
        pAttr = CNtlSobAvatarAttr( GetNtlSLGlobal().GetSobAvatar().GetSobAttr() )

        SetRPValue( pData.nRP, pData.nMaxRP )

        if m_eRPChargeType == TYPE_INCREASE:
            m_fRPChargingTime = ( m_fDestValue - pData.nRP ) / ( pAttr.m_wRpRegen / 1 )
        elif m_eRPChargeType == TYPE_DECREASE or m_eRPChargeType == TYPE_DECREASE_END:
            m_eRPChargeType = TYPE_NONE
    elif pMsg.Id == g_EventUpdateRpStock:
        pData = SDboEventUpdateRpStock(pMsg.pData)

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

        pAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr() )
        nMaxRP = pAttr.GetMaxRp()
        uiRpStock = pAvatarInfo.sCharPf.byCurRPBall
        uiMaxRpStock = pAvatarInfo.byMaxRpStock

        # If RP increases, RP drops directly to zero
        if pData.nRpStock > uiRpStock:
            if pData.nRpStock < uiMaxRpStock:
                SetRPValue( 0, nMaxRP )
                Logic_SetRp(pAvatar, 0 )

                m_fCurrentRPChargingTime = 0.0
                m_fCurrentValue = 0.0
                m_fRPChargingTime = m_fDestValue / ( pAttr.m_wRpRegen / 1 )

                #	DBO_WARNING_MESSAGE("UpdateRPBallIncrease: " << pData->nRpStock);
            else:
                SetRPValue( 0, nMaxRP )
                Logic_SetRp(pAvatar, 0 )

                #	DBO_WARNING_MESSAGE("Reached MaxRPBall: " << pData->nRpStock);
                m_eRPChargeType = TYPE_NONE

            Logic_PlayGUISound(GSD_RP_FULL)
        elif pData.nRpStock < uiRpStock:
            if pData.bDropByTime:
                SetRPValue( nMaxRP, nMaxRP )
                Logic_SetRp(pAvatar, nMaxRP )

                m_fCurrentRPChargingTime = 0.0
                m_fCurrentValue = nMaxRP
                m_fRPChargingTime = nMaxRP / ( pAttr.m_wRpDimimutionRate / 4 )

                if pData.nRpStock == 0:
                    m_eRPChargeType = TYPE_DECREASE_END

                #RwChar buf[256];
                #sprintf_s( buf, 256, "UpdateRPBallDecrease : %d, State : %d", pData->nRpStock, m_eRPChargeType );
                #NTL_WARNING( 0, buf );

        if pData.nRpStock < uiMaxRpStock:
            # RP Gauge이미지 변경
            buf = [None] * 256  # was RwChar[256]
            sprintf_s( buf, 256, "srfNewRPGauge%d", pData.nRpStock )
            m_ppgbRp.ClearSurface()
            m_ppgbRp.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", buf ) )
            m_ppgbRp.SetPos( m_ppgbRp.GetPos() )

        m_ppgbRpBall.SetPos( pData.nRpStock )

        # RpBall Max 갯수가 바뀌면 적용.
        if pData.nMaxRpStock != uiMaxRpStock:
            SetMaxRPBall( pData.nMaxRpStock )
    elif pMsg.Id == g_EventMailSystemNfy:
        pEvent = SNtlEventMailSystemNfy( pMsg.pData )

        # In Hp Gui, you always receive and handle the type that occurs.
        if pEvent.uiNotifyType != CNtlMailSystem.MAILSYSTEM_NOTIFY_TYPE_NONE:
            return

        acBuffer = [None] * 1024  # was char[1024]
        awcBuffer = [None] * 1024  # was WCHAR[1024]

        swprintf_s(awcBuffer, 1024, L"%s", GetDisplayStringManager().GetString("DST_MAILSYSTEM_STATUS"))
        pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
        uiUnreadMailCount = pMailSystem.GetUnreadMailCountNormal() + pMailSystem.GetUnreadMailCountManager()
        bMailFull = False
        bUnreadMail = False

        if uiUnreadMailCount > 0:
            awcTemp = [None] * 1024  # was WCHAR[1024]
            swprintf_s(awcTemp, 1024, GetDisplayStringManager().GetString("DST_MAILSYSTEM_STATUS_UNREAD"), uiUnreadMailCount)
            swprintf_s(awcBuffer, 1024, L"%s\\n%s", awcBuffer, awcTemp)

            bUnreadMail = True

        if pMailSystem.GetMailCount() >= NTL_MAX_MAIL_SLOT_COUNT:
            swprintf_s(awcBuffer, 1024, L"%s\\n%s", awcBuffer, GetDisplayStringManager().GetString("DST_MAILSYSTEM_STATUS_FULL"))
            Logic_PlayGUISound("System\\GENERAL_BLINK.wav")
            bMailFull = True

        SetEffectRunable(m_feNewMail, not bMailFull and bUnreadMail)
        SetEffectRunable(m_feMailFull, bMailFull)

        WideCharToMultiByte(GetACP(), 0, awcBuffer, -1, acBuffer, 1024, None, None)
        m_pbtnPost.SetToolTip(acBuffer)
    elif pMsg.Id == g_EventBattleCombatMode:
        pEvent = SDboEventBattleCombatMode(pMsg.pData)

        m_ppnlBattleCombating.Show(pEvent.bCombatMode)
        m_ppnlBattleCombatingToolTip.Show(pEvent.bCombatMode)

        SetEffectRunable(m_feBattleCombat, pEvent.bCombatMode)

        GetNtlSLGlobal().GetAvatarInfo().bCombatMode = pEvent.bCombatMode
    elif pMsg.Id == g_EventEnableAir:
        pEvent = SNtlEventEnableAir(pMsg.pData)

        EnableAir(pEvent.bFlag)
    elif pMsg.Id == g_EventSetAp:
        pEvent = SNtlEventSetAp(pMsg.pData)

        SetAP(pEvent.nAp / 1000, pEvent.nMaxAp / 1000)
    elif pMsg.Id == g_EventGameServerChangeOut:
        m_pBuff.ClearBuff()
    elif pMsg.Id == g_EventChangeCharName:
        pEvent = SNtlEventChangeCharName(pMsg.pData)

        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

        if pSobAvatar.GetCharID() == pEvent.charid:
            m_psttNickName.SetText(pEvent.wchCharName)
    elif pMsg.Id == g_EventScouter:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pSobAvatar:
            return

        pEvent = pMsg.pData

        if pEvent.iType == SCOUTER_EVENT_STATUS:
            bChangeStatus = (pEvent.uiUserData > 0) ? True : False
            bStatusOn = (pEvent.iUserData2 > 0) ? True : False

            if bChangeStatus:
                if Logic_IsValidScouterEquipped(False):
                    if bStatusOn:
                        GetAlarmManager().AlarmMessage("DST_SCOUTERITEM_ON_EQUIPMENT")
                        m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_ON"))
                        m_pBtn_HpScouterOption.ClickEnable(True)
                    else:
                        GetAlarmManager().AlarmMessage("DST_SCOUTERITEM_OFF_EQUIPMENT")
                        m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_OFF"))
                        m_pBtn_HpScouterOption.ClickEnable(False)

                    GetNtlStorageManager().SetData(dSTORAGE_CHARACTER_SCOUTER_ON, bStatusOn)
                    pSobAvatar.GetOtherParam().SetScouterOn(bStatusOn)

                    # like retail, turning the scouter back on measures the current target again
                    hTarget = Logic_GetAvatarTargetHandle()
                    if bStatusOn and hTarget != INVALID_SERIAL_ID:
                        CNtlSLEventGenerator.ScouterEvent(SCOUTER_EVENT_MEASURE_POWER_START, hTarget)
                else:
                    m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_NON"))
                    m_pBtn_HpScouterOption.ClickEnable(False)
                    pSobAvatar.GetOtherParam().SetScouterOn(False)
            else:
                if Logic_IsValidScouterEquipped(False):
                    if GetNtlStorageManager().GetBoolData(dSTORAGE_CHARACTER_SCOUTER_ON):
                        GetAlarmManager().AlarmMessage("DST_SCOUTERITEM_ON_EQUIPMENT")
                        m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_ON"))
                        m_pBtn_HpScouterOption.ClickEnable(True)
                        pSobAvatar.GetOtherParam().SetScouterOn(True)
                    else:
                        GetAlarmManager().AlarmMessage("DST_SCOUTERITEM_OFF_EQUIPMENT")
                        m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_OFF"))
                        m_pBtn_HpScouterOption.ClickEnable(False)
                        pSobAvatar.GetOtherParam().SetScouterOn(False)
                else:
                    m_pBtn_HpScouterOption.SetToolTip(GetDisplayStringManager().GetString("DST_SCOUTER_BUTTON_EXPLANATION_NON"))
                    m_pBtn_HpScouterOption.ClickEnable(False)

                    pSobAvatar.GetOtherParam().SetScouterOn(False)


    NTL_RETURNVOID()

def SetEffectRunable(self, flickerEffect, bRun) -> "VOID":
    if bRun:
        if not flickerEffect.IsWork():
            flickerEffect.StartProc( True )
    else:
        if flickerEffect.IsWork():
            flickerEffect.EndProc()

def SetRPValue(self, nValue, nMaxValue) -> "VOID":
    m_ppgbRp.SetRange( 0, nMaxValue )
    m_ppgbRp.SetPos( nValue )

def SetMaxRPBall(self, nMaxRPBall) -> "VOID":
    buf = [None] * 256  # was RwChar[256]
    sprintf_s( buf, "srfRPBallBack%d", nMaxRPBall )

    m_ppnlRpBallBack.GetSurface().clear()
    m_ppnlRpBallBack.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", buf ) )

def SetAirGuiPosition(self) -> None:
    m_surMidAir.SetPosition(m_psttAirPoint.GetScreenRect().left + 8.5, (m_psttAirPoint.GetScreenRect().bottom / 2) - 7)

def UpdateAir(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())

    CheckAir()

    m_rRoundAir.StartProc(pSobAvatarAttr.GetMaxAp(), False, True)

    if pSobAvatarAttr.GetAp() > 0:
        m_rRoundAir.Update(pSobAvatarAttr.GetAp())

    SetAirGuiPosition()
    m_rRoundAir.SetPosition(m_ppnlAirPoint.GetScreenRect().left + 3, m_ppnlAirPoint.GetScreenRect().top + 4)

    if m_bIsWorldAirPossible:
        nMaxAP = pSobAvatarAttr.GetMaxAp()
        if nMaxAP == 0:
            nMaxAP = DBO_CHAR_DEFAULT_AP

        SetAP(pSobAvatarAttr.GetAp() / 1000, nMaxAP / 1000)
        CalculateAirHeight()
    else:
        m_rRoundAir.EndProc()

def CheckAir(self) -> None:
    bIsWorldAirPossible = False

    if Logic_IsPassiveAirPossibleUi():
        bIsWorldAirPossible = True

    m_ppnlAirPoint.Show(Logic_IsAirPossible())
    m_ppnlAirPoint.SetPriority(0)

    m_surMidAir.Show(bIsWorldAirPossible)

    if m_bIsWorldAirPossible != bIsWorldAirPossible:
        if not bIsWorldAirPossible:
            m_ppnlAirPoint.SetToolTip(GetDisplayStringManager().GetString("DST_AIR_CAN_NOT_FLY"))
            m_eAirColor = TYPE_DISABLE
            m_rRoundAir.EndProc()
        else:
            m_ppnlAirPoint.SetToolTip(GetDisplayStringManager().GetString("DST_AIR_AP_GUI_COMMENT"))

    m_bIsWorldAirPossible = bIsWorldAirPossible

def EnableAir(self, bFlag) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())

    if bFlag:
        CheckAir()

        nMaxAP = pSobAvatarAttr.GetMaxAp()
        if nMaxAP == 0:
            nMaxAP = DBO_CHAR_DEFAULT_AP

        SetAP(pSobAvatarAttr.GetAp() / 1000, nMaxAP / 1000)
        m_rRoundAir.SetClippingRect(*m_ppnlAirPoint.GetClippingRect())
        CalculateAirHeight()

    m_ppnlAirPoint.Show(bFlag)
    m_ppnlAirPoint.SetPriority(0)
    m_surMidAir.Show(bFlag)

def SetAP(self, nAP, nMaxAP) -> None:
    nPercent = nAP * 100 / nMaxAP
    rec = m_psttAirPoint.GetScreenRect()
    if nPercent >= 0 and nPercent < 33:  # RED
        if m_eAirColor != TYPE_RED:
            m_surMidAir.UnsetTexture()
            m_surMidAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeMiddleRed"))
            m_rRoundAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeRoundRed"))
            SetAirGuiPosition()
            m_eAirColor = TYPE_RED
    elif nPercent > 33 and nPercent < 66:  # YELLOW
        if m_eAirColor != TYPE_YELLOW:
            m_surMidAir.UnsetTexture()
            m_surMidAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeMiddleYellow"))
            m_rRoundAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeRoundYellow"))
            SetAirGuiPosition()
            m_eAirColor = TYPE_YELLOW
    elif nPercent > 66:  # BLUE
        if m_eAirColor != TYPE_BLUE:
            m_surMidAir.UnsetTexture()
            m_surMidAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeMiddleBlue"))
            m_rRoundAir.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("AirPoint.srf", "srfTimeRoundBlue"))
            SetAirGuiPosition()
            m_eAirColor = TYPE_BLUE

    m_psttAirPoint.Format("%u/%u", nAP, nMaxAP)

def CalculateAirHeight(self) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if m_bIsWorldAirPossible and pSobAvatar.IsAirMode():
        pPos = &pSobAvatar.GetPosition()

        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(pPos, sHStuff)

        nHeight = (pPos.y - sHStuff.fFinialHeight)

        m_psttAirHeight.Format("%uM", nHeight)
    else:
        m_psttAirHeight.SetText("AP")

def OnPaint(self, arg1) -> "VOID":
    m_surCharacter.Render()

def OnMove(self, nX, nY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_surCharacter.SetRectWH( rect.left + 10, rect.top + 7, 81, 81 )

    m_pBuff.SetMove( rect )

    RwInt32 nCenterX, nCenterY
    surface = m_feEmergency.GetSurface()
    surface.m_Original.rtRect.GetCenterPosition( nCenterX, nCenterY )
    m_feEmergency.SetCenterPos( rect.left + nCenterX, rect.top + nCenterY )

    rect = m_pbtnPost.GetScreenRect()
    nCenterX = rect.left + ((rect.right - rect.left) / 2)
    nCenterY = rect.top + ((rect.bottom - rect.top) / 2)
    m_feNewMail.SetCenterPos(nCenterX, nCenterY)
    m_feMailFull.SetCenterPos(nCenterX, nCenterY)


    rect = m_ppnlBattleCombating.GetScreenRect()
    nCenterX = rect.left + ((rect.right - rect.left) / 2)
    nCenterY = rect.top + ((rect.bottom - rect.top) / 2)

    m_feBattleCombat.SetCenterPos(nCenterX, nCenterY)

def OnResize(self, nX, nY) -> "VOID":
    rect = m_pThis.GetScreenRect()
    m_surCharacter.SetRectWH(rect.left + 10, rect.top + 7, 81, 81)

    m_pBuff.SetMove(rect)

def OnPaintLast(self, arg1) -> "VOID":
    m_feEmergency.Render()

def OnClickPost(self, pComponent) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #GetDboGlobal()->GetGamePacketGenerator()->SendMailStartReq(INVALID_SERIAL_ID);

def OnPaintPost(self) -> "VOID":
    m_feNewMail.Render()
    m_feMailFull.Render()
    m_feBattleCombat.Render()

    if m_eAirColor != TYPE_DISABLE:
        m_rRoundAir.Render()
        m_surMidAir.Render()
        m_psttAirHeight.Paint()

#VOID CHpGui::OnPowerPaint(VOID)
#{
#	m_numPower.Render();
#}
#
#VOID CHpGui::OnPowerMove( RwInt32 nOldX, RwInt32 nOldY )
#{
#	CRectangle rtScreen = m_ppnlPowerText->GetScreenRect();
#	m_numPower.SetPosition( rtScreen.left, rtScreen.top );
#}

def OnAvatarFocused(self, pComponent, bFocused) -> "VOID":
    if GetDialogManager().IsMode(DIALOGMODE_UNKNOWN):
        if bFocused:
            GetCursorManager().SetDesignatedCursor(CCursorManager.CS_BATTLE_TARGET)
        else:
            GetCursorManager().SetDesignatedCursor(CCursorManager.CS_INVALID_CURSOR)

def OnAvatarClick(self, pComponent) -> "VOID":
    Logic_PlayGUISound(GSD_SYSTEM_MOUSE_CLICK_HV)

    if GetNtlSLGlobal().IsSkillSelectMode():
        Logic_UseProc(GetNtlSLGlobal().GetSkillSelectModeHandle(), INVALID_BYTE, Logic_GetAvatarHandle(), False)

        if GetNtlSLGlobal().IsSkillSelectMode():
            CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
    else:
        Logic_AvatarTarget()

# VOID CHpGui::OnClickScouter(gui::CComponent* pComponent)
# {
# GetDialogManager()->SwitchDialog(DIALOG_SCOUTER_OLD_BODY);
# }


def OnMouseBattleAttrAttackEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    m_sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_WEAPON_INFO

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_BATTLEATTRIBUTE, rtScreen.left, rtScreen.top, void(m_sBattleAttr), DIALOG_STATUS)

def OnMouseBattleAttrAttackLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_BATTLEATTRIBUTE == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def OnMouseBattleAttrDefenseEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    m_sBattleAttr.eBattleAttrInfoType = stINFOWND_BATTLEATTR.TYPE_ATTR_ARMOR_INFO

    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_BATTLEATTRIBUTE_ARMOR, rtScreen.left, rtScreen.top, void(m_sBattleAttr), DIALOG_STATUS)


def OnMouseBattleAttrDefenseLeave(self, pComponent) -> "VOID":
    if DIALOG_STATUS == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_BATTLEATTRIBUTE_ARMOR == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow(False)

def UpdateWeight(self, arg1) -> "VOID":
    if not m_pnlWeight:
        return

    byLevel = Logic_GetAvatarOverweightLevel()

    if byLevel != m_byWeightLevel:
        m_pnlWeight.GetSurface().clear()
        m_pnlWeight.AddSurface( Logic_GetOverweightIconSurface( byLevel ) )

        m_byWeightLevel = byLevel

    # keep an open tooltip in sync
    if DIALOG_HP == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_WEIGHT == GetInfoWndManager().GetInfoWndState():
        rtScreen = m_pnlWeight.GetScreenRect()
        GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_WEIGHT, rtScreen.left, rtScreen.top, None, DIALOG_HP )

def OnMouseWeightEnter(self, pComponent) -> "VOID":
    rtScreen = pComponent.GetScreenRect()

    GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_WEIGHT, rtScreen.left, rtScreen.top, None, DIALOG_HP )

def OnMouseWeightLeave(self, pComponent) -> "VOID":
    if DIALOG_HP == GetInfoWndManager().GetRequestGui() and CInfoWndManager.INFOWND_WEIGHT == GetInfoWndManager().GetInfoWndState():
        GetInfoWndManager().ShowInfoWindow( False )

def CalcBattleAttribute(self, arg1) -> "VOID":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return

    pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())
    pAvatarProxy = CNtlSobCharProxy(pSobAvatar.GetSobProxy())

    SetBattleAttribute(pSobAvatarAttr.GetMainBattleAttr())
    SetBattleAttribute2(pSobAvatarAttr.GetArmorBattleAttr())

    m_sBattleAttr.bySourceWeaponAttr = pSobAvatarAttr.GetMainBattleAttr()
    m_sBattleAttr.bySourceArmorAttr = pSobAvatarAttr.GetArmorBattleAttr()

    # 占쏙옙占시놂옙迦占쏙옙占쏙옙
    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_HONEST] = pSobAvatarAttr.m_fHonestOffense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_HONEST] = pSobAvatarAttr.m_fHonestDefense

    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_STRANGE] = pSobAvatarAttr.m_fStrangeOffense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_STRANGE] = pSobAvatarAttr.m_fStrangeDefense

    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_WILD] = pSobAvatarAttr.m_fWildOffense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_WILD] = pSobAvatarAttr.m_fWildDefense

    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_ELEGANCE] = pSobAvatarAttr.m_fEleganceOffense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_ELEGANCE] = pSobAvatarAttr.m_fEleganceDefense

    m_sBattleAttr.afSourceOffenceBonus[BATTLE_ATTRIBUTE_FUNNY] = pSobAvatarAttr.m_fFunnyOffense
    m_sBattleAttr.afSourceDefenceBonus[BATTLE_ATTRIBUTE_FUNNY] = pSobAvatarAttr.m_fFunnyDefense


def SetBattleAttribute(self, byBattleAttribute) -> "VOID":
    surface = Logic_GetBattleAttributeIconSurface(byBattleAttribute, True)

    m_pnlBattleAttributeWeapon.GetSurface().clear()
    m_pnlBattleAttributeWeapon.AddSurface(surface)

def SetBattleAttribute2(self, byBattleAttribute) -> "VOID":

    surface = Logic_GetBattleAttributeIconSurface(byBattleAttribute, True)

    m_pnlBattleAttributeArmor.GetSurface().clear()
    m_pnlBattleAttributeArmor.AddSurface(surface)

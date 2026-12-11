# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetStatusBarGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PetStatusBarGui.cpp` (519 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PetStatusBarGui import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

#sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# dbo
from BuffDispObject import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

SUR_CHAR_LEFT_OFFSET = 13
SUR_CHAR_TOP_OFFSET = 17

CPetStatusBarGui* CPetStatusBarGui.m_pInstance = None


def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> None:
    m_bDelete = False
    m_uiPetID = INVALID_SERIAL_ID
    m_bShowInfo = True

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\PetStatusBar.srf", "gui\\PetStatusBar.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgPetStatus")

    m_ppgbHp = (gui.CProgressBar*)GetComponent("pgbLP")
    m_ppgbEp = (gui.CProgressBar*)GetComponent( "pgbEP" )
    m_sttHp = (gui.CStaticBox*)GetComponent("sttLP")
    m_sttMp = (gui.CStaticBox*)GetComponent("sttEP")
    m_psttNickName = (gui.CStaticBox*)GetComponent("sttNickName")
    m_pbtnPetInfo = (gui.CButton*)GetComponent( "btnInfoButton")
    m_pPnlInfoBack = (gui.CPanel*)GetComponent("pnlInfoBack")
    m_pSttInfoLPLabel = (gui.CStaticBox*)GetComponent("sttInfoLP")
    m_pSttInfoEPLabel = (gui.CStaticBox*)GetComponent("sttInfoEP")
    m_pSttInfoHRLabel = (gui.CStaticBox*)GetComponent("sttInfoHitRate")
    m_pSttInfoDRLabel = (gui.CStaticBox*)GetComponent("sttInfoDodgeRate")
    m_pSttInfoPOLabel = (gui.CStaticBox*)GetComponent("sttInfoOffense")
    m_pSttInfoPDLabel = (gui.CStaticBox*)GetComponent("sttInfoPhysicalDefense")
    m_pSttInfoEDLabel = (gui.CStaticBox*)GetComponent("sttInfoEnergyDefense")
    m_pSttInfoLP = (gui.CStaticBox*)GetComponent("sttInfoLPVal")
    m_pSttInfoEP = (gui.CStaticBox*)GetComponent("sttInfoEPVal")
    m_pSttInfoHR = (gui.CStaticBox*)GetComponent("sttInfoHRVal")
    m_pSttInfoDR = (gui.CStaticBox*)GetComponent("sttInfoDRVal")
    m_pSttInfoPO = (gui.CStaticBox*)GetComponent("sttInfoOffenseVal")
    m_pSttInfoPD = (gui.CStaticBox*)GetComponent("sttInfoPDVal")
    m_pSttInfoED = (gui.CStaticBox*)GetComponent("sttInfoEDVal")
    #   m_ppnlPowerText = (gui::CPanel*)GetComponent( "pnlPowerText" );

    # Power Number
    # m_numPower.Create( ND_LEFT );
    # m_numPower.SetSurface( 0, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_0" ) );
    # m_numPower.SetSurface( 1, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_1" ) );
    # m_numPower.SetSurface( 2, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_2" ) );
    # m_numPower.SetSurface( 3, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_3" ) );
    # m_numPower.SetSurface( 4, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_4" ) );
    # m_numPower.SetSurface( 5, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_5" ) );
    # m_numPower.SetSurface( 6, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_6" ) );
    # m_numPower.SetSurface( 7, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_7" ) );
    # m_numPower.SetSurface( 8, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_8" ) );
    # m_numPower.SetSurface( 9, GetNtlGuiManager()->GetSurfaceManager()->GetSurface( "CommonNumber.srf", "srfPowerFont_9" ) );
    # m_numPower.SetParentPos( 115, 0 );
    # m_numPower.SetNumGap(-5);


    # Font
    m_sttHp.CreateFontStd(DETAIL_FONT, 80, DEFAULT_FONT_ATTR)
    m_sttMp.CreateFontStd(DETAIL_FONT, 80, DEFAULT_FONT_ATTR)
    m_pSttInfoLPLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoEPLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoHRLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoDRLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoPOLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoPDLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoEDLabel.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoLP.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoEP.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoHR.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoDR.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoPO.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoPD.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pSttInfoED.CreateFontStd(DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)

    # label
    m_pSttInfoHRLabel.SetText(GetDisplayStringManager().GetString("DST_STATUS_ATTACK_RATE"))
    m_pSttInfoDRLabel.SetText(GetDisplayStringManager().GetString("DST_STATUS_DODGE"))
    m_pSttInfoPOLabel.SetText(GetDisplayStringManager().GetString("DST_STATUS_ATTACK"))
    m_pSttInfoPDLabel.SetText(GetDisplayStringManager().GetString("DST_PET_STATUS_PHYSICAL_DEFENSE"))
    m_pSttInfoEDLabel.SetText(GetDisplayStringManager().GetString("DST_PET_STATUS_ENERGY_DEFENSE"))

    # Event
    m_slotMove = m_pThis.SigMove().Connect( self, CPetStatusBarGui.OnMove )
    m_slotPaint = m_pThis.SigPaint().Connect(self, CPetStatusBarGui.OnPaint)
    m_slotPaintLast = m_psttNickName.SigPaint().Connect(self, CPetStatusBarGui.OnPaintLast)
    # m_slotPowerPaint = m_ppnlPowerText->SigPaint().Connect(this, &CPetStatusBarGui::OnPaintPower);
    # m_slotPowerMove = m_ppnlPowerText->SigMove().Connect(this, &CPetStatusBarGui::OnMovePower);
    m_slotInfoBtnClick = m_pbtnPetInfo.SigClicked().Connect(self, CPetStatusBarGui.OnClickInfoBtn)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CPetStatusBarGui.OnCaptureMouseDown)
    m_slotCaptureMouseUp = GetNtlGuiManager().GetGuiManager().SigCaptureMouseUp().Connect(self, CPetStatusBarGui.OnCaptureMouseUp)

    # m_surCharacter.SetFilterTexture( Logic_CreateTexture( "8181.png" ) );

    # Buff
    m_pBuff = NTL_NEW CBuffDispGui()
    DBO_ASSERT( m_pBuff, "CPetStatusBarGui::Create : Buff is not allocated. Not enough memory" )
    byShowFlag = MAKE_BIT_FLAG(BUFF_TYPE_BLESS) + MAKE_BIT_FLAG(BUFF_TYPE_CURSE)
    m_pBuff.Create(byShowFlag, CBuffDispGui.NORMAL_ICONSIZE, 5, 5, DIALOG_HP )
    m_pBuff.Show( True )

    # Effect
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "PetStatusBar.srf", "srfEmergencyEffect" )
    m_feEmergency.SetSurface( surface )
    m_feEmergency.SetTime( 1000.0, 0.5 )
    m_feEmergency.SetAlpha( 0, 255 )
    m_feEmergency.SetSize( surface.m_Original.rtRect.GetWidth(), surface.m_Original.rtRect.GetWidth() + 5, surface.m_Original.rtRect.GetHeight(), surface.m_Original.rtRect.GetHeight() + 5 )

    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventSummonPet,0, 0x7000)

    # Update Link
    #GetNtlGuiManager()->AddUpdateBeforeFunc( this );
    GetNtlGuiManager().AddUpdateFunc( self )

    ToggleInfo()

    Show( False )

    return True

def Destroy(self) -> None:
    # Buff
    if m_pBuff:
        m_pBuff.Destroy()
        NTL_DELETE( m_pBuff )

    # Logic_DeleteTexture( m_surCharacter.GetFilterTexture() );
    # m_surCharacter.UnsetFilterTexture();

    Logic_DeleteTexture( m_surCharacter.GetTexture() )
    m_surCharacter.UnsetTexture()

    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventSummonPet)

    # Update Unlink
    #GetNtlGuiManager()->RemoveUpdateBeforeFunc( this );
    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> None:
    if m_bDelete:
        CPetStatusBarGui.DeleteInstance()
        return

    if m_pBuff:
        m_pBuff.Update(fElapsed)

    if IsShow():
        m_feEmergency.Update(fElapsed)

def UpdateBeforeCamera(self, fElapsed) -> None:
    if not IsShow():
        return

    # TODO: 일러스트로 대체
    if m_uiPetID:
        pSobPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiPetID))
        pCharProxy = CNtlSobCharProxy(pSobPet.GetSobProxy())
        m_texCharacter.Load(pCharProxy.UIPcStatusBarRender())
        m_surCharacter.SetTexture( m_texCharacter )

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if m_pBuff:
        m_pBuff.Show(bOpen)

    return True

def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = m_pThis.GetScreenRect()

    # 일러스트
    m_surCharacter.SetRectWH( rect.left + SUR_CHAR_LEFT_OFFSET, rect.top + SUR_CHAR_TOP_OFFSET, 38, 38 )

    # Emergency Effect
    RwInt32 nCenterX, nCenterY
    surface = m_feEmergency.GetSurface()
    surface.m_Original.rtRect.GetCenterPosition(nCenterX, nCenterY)
    m_feEmergency.SetCenterPos(rect.left + nCenterX, rect.top + nCenterY)

    # 버프 아이콘
    m_pBuff.SetMove(rect)

def OnPaint(self, arg1) -> "VOID":
    # Pet Illust
    m_surCharacter.Render()

def OnPaintLast(self, arg1) -> "VOID":
    m_feEmergency.Render()

def GetInstance(self) -> "CPetStatusBarGui":
    if not m_pInstance:
        m_pInstance = NTL_NEW CPetStatusBarGui("Pet Status Bar")
        if not m_pInstance.Create():
            NTL_DELETE(m_pInstance)
            return None

    return m_pInstance

def DeleteInstance(self) -> None:
    NTL_DELETE(m_pInstance)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobInfoUpdate:  # Pet의 정보가 Update 되었을때
        pUpdate = SNtlEventSobInfoUpdate(pMsg.pData)

        if pUpdate.hSerialId == INVALID_SERIAL_ID:
            return

        if m_uiPetID != pUpdate.hSerialId:
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ATTR:
            UpdatePetInfo()

        if pUpdate.uiUpdateType & EVENT_AIUT_BUFF:
            m_pBuff.SetBuffAll( m_uiPetID )

        # UpdatePetPowerValue();
    elif pMsg.Id == g_EventSummonPet:  # Pet이 죽었을때 UI도 삭제한다.
        pData = SDboEventSummonPet(pMsg.pData)

        if pData.bCreate:
            pass  # TODO(snake): port the rest of this
            # UpdatePetPowerValue();
        elif pData.uiSerialID == m_uiPetID:
            m_uiPetID = INVALID_SERIAL_ID

            if m_pBuff:
                m_pBuff.ClearBuff()

            GetDialogManager().CloseDialog( DIALOG_PET_STATUSBAR )

def SetPetID(self, uiSerialId) -> None:
    m_uiPetID = uiSerialId

    pPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiPetID))
    if pPet:
        UpdatePetInfo()

        # Illust
        pPetAttr = CNtlSobPetAttr( pPet.GetSobAttr() )
        if pPetAttr == None:
            DBO_ASSERT( 0 , "CPetStatusBarGui::SetPetID - pPetAttr is NULL" )

        # 이전에 있던 Texture 삭제
        if m_surCharacter.GetTexture():
            Logic_DeleteTexture( m_surCharacter.GetTexture() )
            m_surCharacter.UnsetTexture()

        acPetIllustBuffer = [None] * 256  # was CHAR[256]
        sprintf_s( acPetIllustBuffer, 256, "Pet_%s.png", pPetAttr.GetModelName() )

        # Create Textrue
        m_surCharacter.SetTexture( Logic_CreateTexture( acPetIllustBuffer, TEXTYPE_ICON ) )

def UpdatePetInfo(self) -> None:
    pSobPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiPetID))
    if not pSobPet:
        return

    pPetAttr = CNtlSobPetAttr(pSobPet.GetSobAttr())
    if not pPetAttr:
        return

    uiLP = Logic_GetLp(pSobPet)
    uiMaxLP = Logic_GetMaxLp(pSobPet)
    uiEP = Logic_GetEp(pSobPet)
    uiMaxEP = Logic_GetMaxEp(pSobPet)

    m_ppgbHp.SetRange(0, uiMaxLP)
    m_ppgbHp.SetPos(uiLP)
    m_ppgbEp.SetRange( 0, uiMaxEP )
    m_ppgbEp.SetPos( uiEP )
    m_sttHp.Format("%u/%u",uiLP,uiMaxLP)
    m_sttMp.Format("%u/%u",uiEP,uiMaxEP)
    m_psttNickName.SetText(Logic_GetName(pSobPet))

    # Info Window
    buf = [0,]

    sprintf_s(buf, "%u", uiLP)
    m_pSttInfoLP.SetText(buf)

    sprintf_s(buf, "%u", uiEP)
    m_pSttInfoEP.SetText(buf)

    # Pet의 Status는 차후에 서버로 부터 정보를 받아서 표시한다.
    sprintf_s(buf, "%u", pPetAttr.m_wAttackRate)
    m_pSttInfoHR.SetText(buf)

    sprintf_s(buf, "%u", pPetAttr.m_wDodgeRate)
    m_pSttInfoDR.SetText(buf)

    # 물리/기공 속성에 따라서 펫의 공격력을 표시한다.
    if BATTLE_ATTACK_TYPE_PHYSICAL == pPetAttr.m_pNpcTbl.byAttack_Type:  # 물리 공격 펫
        sprintf_s(buf, "%u", pPetAttr.m_wPhysicalOffence)
    else:  # 기공 공격 펫
        sprintf_s(buf, "%u", pPetAttr.m_wEnergyOffence)

    m_pSttInfoPO.SetText(buf)

    sprintf_s(buf, "%u", pPetAttr.m_wPhysicalDefence)
    m_pSttInfoPD.SetText(buf)

    sprintf_s(buf, "%u", pPetAttr.m_wEnergyDefence)
    m_pSttInfoED.SetText(buf)

    if uiLP / uiMaxLP <= 0.2:
        if not m_feEmergency.IsWork():
            m_feEmergency.StartProc( True )
    else:
        if m_feEmergency.IsWork():
            m_feEmergency.EndProc()

#VOID CPetStatusBarGui::UpdatePetPowerValue()
#{
#	CNtlSobPet* pPet = reinterpret_cast<CNtlSobPet*>( GetNtlSobManager()->GetSobObject( m_uiPetID ) );
#	CNtlSobPetAttr* pAttr = reinterpret_cast<CNtlSobPetAttr*>( pPet->GetSobAttr() );
#	RwUInt32 uiPower = Dbo_CalculatePowerLevel(
#		pAttr->m_Str, pAttr->m_Con, pAttr->m_Foc, pAttr->m_Dex, pAttr->m_Sol, pAttr->m_Eng,
#		pAttr->m_wPhysicalOffence, pAttr->m_wPhysicalDefence, pAttr->m_wEnergyOffence, pAttr->m_wEnergyDefence,
#		pAttr->m_wAttackRate, pAttr->m_wDodgeRate, pAttr->m_wCurseSuccessRate, pAttr->m_wCurseToleranceRate,
#		pAttr->m_wPhysicalCriticalRate, pAttr->m_wEnergyCriticalRate, pAttr->m_wAttackSpeedRate,
#		(WORD)pAttr->GetMaxLp(), (WORD)pAttr->GetMaxEp(), (WORD)pAttr->GetLp(), (WORD)pAttr->GetEp(), (BYTE)pAttr->GetRpStock(), pAttr->GetLevel(), 0 );
#
#    m_numPower.SetNumber(uiPower);
#}

def OnClickInfoBtn(self, pComponent) -> "VOID":
    ToggleInfo()

def ToggleInfo(self) -> None:
    m_bShowInfo = not m_bShowInfo

    m_pPnlInfoBack.Show(m_bShowInfo)
    m_pSttInfoLPLabel.Show(m_bShowInfo)
    m_pSttInfoEPLabel.Show(m_bShowInfo)
    m_pSttInfoHRLabel.Show(m_bShowInfo)
    m_pSttInfoDRLabel.Show(m_bShowInfo)
    m_pSttInfoPOLabel.Show(m_bShowInfo)
    m_pSttInfoPDLabel.Show(m_bShowInfo)
    m_pSttInfoEDLabel.Show(m_bShowInfo)
    m_pSttInfoLP.Show(m_bShowInfo)
    m_pSttInfoEP.Show(m_bShowInfo)
    m_pSttInfoHR.Show(m_bShowInfo)
    m_pSttInfoDR.Show(m_bShowInfo)
    m_pSttInfoPO.Show(m_bShowInfo)
    m_pSttInfoPD.Show(m_bShowInfo)
    m_pSttInfoED.Show(m_bShowInfo)

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_PET_STATUSBAR, key.m_fX, key.m_fY)

    if m_pThis.GetScreenRect().PtInRect( key.m_fX, key.m_fY ):
        if key.m_nID == UD_LEFT_BUTTON:
            m_pThis.CaptureMouse()

def OnCaptureMouseUp(self, key) -> "VOID":
    if m_pThis.GetScreenRect().PtInRect( key.m_fX, key.m_fY ):
        if key.m_nID == UD_LEFT_BUTTON:
            if m_pThis.IsMouseCaptured():
                hTarget = Logic_GetAvatarTargetHandle()

                if m_uiPetID != hTarget:
                    Logic_SobTarget(m_uiPetID, INVALID_BYTE)

                m_pThis.ReleaseMouse()

#VOID CPetStatusBarGui::OnPaintPower( VOID )
#{
#    m_numPower.Render();
#}
#
#VOID CPetStatusBarGui::OnMovePower( RwInt32 nOldX, RwInt32 nOldY )
#{
#    CRectangle rtScreen = m_ppnlPowerText->GetScreenRect();
#    m_numPower.SetPosition( rtScreen.left, rtScreen.top );
#}

def GetPetID(self) -> "RwUInt32":
    return m_uiPetID

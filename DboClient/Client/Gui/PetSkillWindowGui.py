# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetSkillWindowGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PetSkillWindowGui.cpp` (580 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from PetSkillWindowGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# PL
from NtlPlDef import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

#Simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

PET_SLOT_TOOLTIP_OFFSET_X = 5
PET_SLOT_TOOLTIP_OFFSET_Y = -5

CPetSkillWindowGui* CPetSkillWindowGui.m_pInstance = None

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> None:
    m_uiSummonPetID = INVALID_SERIAL_ID
    m_uiItemPetID = INVALID_SERIAL_ID
    m_bVisibeFocus = False
    m_uiInfoFlag = None

    for i in range(0, SUMMON_PET_MAX_SKILL):
        m_pSobSkillIcon[i] = None

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\PetSkillBar.srf", "gui\\PetSkillBar.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgPetSlot")
    m_pPnlSummonPetBack = (gui.CPanel*)GetComponent("pnlSummonPetBack")
    m_pPnlItemPetBack = (gui.CPanel*)GetComponent("pnlItemPetBack")
    m_pPnlTransformCancelBack = (gui.CPanel*)GetComponent("pnlTransformCancelBack")
    m_pBtnSummonClose = (gui.CButton*)GetComponent("btnSummonClose")
    m_pBtnItemClose = (gui.CButton*)GetComponent("btnItemClose")
    m_pBtnSummonAttack = (gui.CButton*)GetComponent("btnSummonAttack")
    m_pBtnTransformCancel = (gui.CButton*)GetComponent("btnTransformCancel")

    m_slotPaint = m_pBtnSummonAttack.SigPaint().Connect(self, CPetSkillWindowGui.OnPaint)
    m_slotClickCloseBtn1 = m_pBtnSummonClose.SigClicked().Connect(self, CPetSkillWindowGui.OnClickSummonCloseBtn)
    m_slotClickCloseBtn2 = m_pBtnItemClose.SigClicked().Connect(self, CPetSkillWindowGui.OnClickItemCloseBtn)
    m_slotClickTransformCancel = m_pBtnTransformCancel.SigClicked().Connect(self, CPetSkillWindowGui.OnClickTransformCancel)
    m_slotClickSummonAttack = m_pBtnSummonAttack.SigMouseUp().Connect(self, CPetSkillWindowGui.OnClickSummonAttack)
    m_slotMouseDownSummonAttack = m_pBtnSummonAttack.SigMouseDown().Connect(self, CPetSkillWindowGui.OnMouseDownSummonAttack)
    m_slotMouseEnter = m_pBtnSummonAttack.SigMouseEnter().Connect(self, CPetSkillWindowGui.OnMouseEnter)
    m_slotMove = m_pThis.SigMove().Connect( self, CPetSkillWindowGui.OnMove )
    m_slotMouseLeave = m_pBtnSummonAttack.SigMouseLeave().Connect(self, CPetSkillWindowGui.OnMouseLeave)
    m_slotMouseMove = m_pThis.SigMouseMove().Connect(self, CPetSkillWindowGui.OnMouseMove)
    m_slotMouseDialogLeave = m_pThis.SigMouseLeave().Connect(self, CPetSkillWindowGui.OnMouseDialogLeave)

    # Surface 설정
    m_surFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    for i in range(0, SUMMON_PET_MAX_SKILL):
        m_CoolTimeEffect[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect" ))

    m_surAttackBtnUp = GetNtlGuiManager().GetSurfaceManager().GetSurface("PetSkillBar.srf", "srfSummonPetAttackBtn")
    m_surAttackBtnDown = GetNtlGuiManager().GetSurfaceManager().GetSurface("PetSkillBar.srf", "srfSummonPetAttackBtnDown")
    m_surTransformNamek = GetNtlGuiManager().GetSurfaceManager().GetSurface("PetSkillBar.srf", "srfTransformCancelNamek")
    m_surTransformSaiya = GetNtlGuiManager().GetSurfaceManager().GetSurface("PetSkillBar.srf", "srfTransformCancelSaiya")
    m_surTransformMajin = GetNtlGuiManager().GetSurfaceManager().GetSurface("PetSkillBar.srf", "srfTransformCancelSaiya")

    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventSummonPet)

    # Update Link
    GetNtlGuiManager().AddUpdateBeforeFunc( self )
    GetNtlGuiManager().AddUpdateFunc( self )

    Show( False )

    return True

def Destroy(self) -> None:
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventSummonPet)

    # Update Unlink
    GetNtlGuiManager().RemoveUpdateBeforeFunc( self )
    GetNtlGuiManager().RemoveUpdateFunc( self )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> None:
    UpdateSkillIcon(fElapsed)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        AdjustDialog()
        UpdatePetInfo()

    return True

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobInfoUpdate:  # Pet의 정보가 Update 되었을때

    elif pMsg.Id == g_EventSummonPet:  # Pet이 죽었을때
        pData = SDboEventSummonPet(pMsg.pData)
        if not pData.bCreate:
            if pData.uiSerialID == m_uiSummonPetID:
                m_uiSummonPetID = INVALID_SERIAL_ID
                m_uiInfoFlag &= ~E_PET_TYPE_SUMMON
            elif pData.uiSerialID == m_uiItemPetID:
                m_uiItemPetID = INVALID_SERIAL_ID
                m_uiInfoFlag &= ~E_PET_TYPE_ITEM

            for i in range(0, SUMMON_PET_MAX_SKILL):
                m_pSobSkillIcon[i] = None

            if m_uiInfoFlag:
                AdjustDialog()
            else:
                GetDialogManager().CloseDialog( DIALOG_PET_SKILL_SLOT )
    elif pMsg.Id == g_EventTransform:
        pData = SNtlEventTransform(pMsg.pData)
        if pData.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
            bTransForm = pData.sApsectState.sAspectStateBase.byAspectStateId != ASPECTSTATE_INVALID ? True : False
            SetTransformCancel(bTransForm)

        if m_uiInfoFlag:
            AdjustDialog()
        else:
            GetDialogManager().CloseDialog( DIALOG_PET_SKILL_SLOT )

def AdjustDialog(self) -> None:
    if m_uiInfoFlag:
        if m_uiInfoFlag & E_PET_TYPE_SUMMON:
            m_pPnlSummonPetBack.Show(True)
            m_pBtnSummonClose.Show(True)
            m_pBtnSummonAttack.Show(True)
        else:
            m_pPnlSummonPetBack.Show(False)
            m_pBtnSummonClose.Show(False)
            m_pBtnSummonAttack.Show(False)

        if m_uiInfoFlag & E_TRANSFORM_CANCEL:
            # 위치
            if m_uiInfoFlag & E_PET_TYPE_SUMMON:
                m_pPnlTransformCancelBack.SetPosition(179, 0)
                m_pBtnTransformCancel.SetPosition(179, 0)
            else:
                m_pPnlTransformCancelBack.SetPosition(0, 0)
                m_pBtnTransformCancel.SetPosition(0, 0)

            # 서페이스
            m_pBtnTransformCancel.GetSurfaceFocus().clear()
            m_pBtnTransformCancel.GetSurfaceUp().clear()
            m_pBtnTransformCancel.GetSurfaceDown().clear()
            match Logic_GetPlayerRace(GetNtlSLGlobal().GetSobAvatar()):
                case RACE_HUMAN:
                    m_pBtnTransformCancel.AddSurfaceFocus(m_surTransformSaiya)
                m_pBtnTransformCancel.AddSurfaceUp(m_surTransformSaiya)
                m_pBtnTransformCancel.AddSurfaceDown(m_surTransformSaiya)
                break
                case RACE_NAMEK:
                    m_pBtnTransformCancel.AddSurfaceFocus(m_surTransformNamek)
                m_pBtnTransformCancel.AddSurfaceUp(m_surTransformNamek)
                m_pBtnTransformCancel.AddSurfaceDown(m_surTransformNamek)
                break
                case RACE_MAJIN:
                    m_pBtnTransformCancel.AddSurfaceFocus(m_surTransformMajin)
                m_pBtnTransformCancel.AddSurfaceUp(m_surTransformMajin)
                m_pBtnTransformCancel.AddSurfaceDown(m_surTransformMajin)
                break

            m_pPnlTransformCancelBack.Show(True)
            m_pBtnTransformCancel.Show(True)
        else:
            m_pPnlTransformCancelBack.Show(False)
            m_pBtnTransformCancel.Show(False)

        # NOTE: 아이템펫은 아직 없다.
        if m_uiInfoFlag & E_PET_TYPE_ITEM:
            m_pPnlItemPetBack.Show(True)
            m_pBtnItemClose.Show(True)
        else:
            m_pPnlItemPetBack.Show(False)
            m_pBtnItemClose.Show(False)

def OnPaint(self, arg1) -> "VOID":
    if m_uiSummonPetID:
        if m_bVisibeFocus:
            m_surFocus.Render()

        for i in range(0, SUMMON_PET_MAX_SKILL):
            if m_surSummonSkill[i].GetTexture():
                m_surSummonSkill[i].Render()

            m_CoolTimeEffect[i].Render()

def GetInstance(self) -> "CPetSkillWindowGui":
    if not m_pInstance:
        m_pInstance = NTL_NEW CPetSkillWindowGui("Pet Skill Bar")
        if not m_pInstance.Create():
            NTL_DELETE(m_pInstance)
            return None

    return m_pInstance

def DeleteInstance(self) -> None:
    NTL_DELETE(m_pInstance)

def SetPetID(self, uiSerialID, ePetType) -> None:
    m_uiInfoFlag |= ePetType

    if ePetType == E_PET_TYPE_SUMMON:
        m_uiSummonPetID = uiSerialID
    elif ePetType == E_PET_TYPE_ITEM:
        m_uiItemPetID = uiSerialID

    if not GetDialogManager().IsOpenDialog( DIALOG_PET_SKILL_SLOT ):
        GetDialogManager().OpenDialog( DIALOG_PET_SKILL_SLOT )
    else:
        AdjustDialog()
        UpdatePetInfo()

def SetTransformCancel(self, bEnable) -> None:
    if bEnable:
        m_uiInfoFlag |= E_TRANSFORM_CANCEL

        GetDialogManager().OpenDialog( DIALOG_PET_SKILL_SLOT )
    else:
        m_uiInfoFlag &= ~E_TRANSFORM_CANCEL

def OnClickSummonCloseBtn(self, pComponent) -> "VOID":
    # 클로즈 버튼을 누르면 소환 취소 된다.
    pSobPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiSummonPetID))
    if not pSobPet:
        return

    API_GetSLPacketGenerator().SendPetDismissReq(pSobPet.GetServerSyncAvatarType())

    m_uiSummonPetID = None
    m_uiInfoFlag &= ~E_PET_TYPE_SUMMON
    AdjustDialog()

def OnClickItemCloseBtn(self, pComponent) -> "VOID":
    # 클로즈 버튼을 누르면 소환 취소 된다.
    pSobPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiItemPetID))
    if not pSobPet:
        return

    API_GetSLPacketGenerator().SendPetDismissReq(pSobPet.GetServerSyncAvatarType())

    m_uiItemPetID = None
    m_uiInfoFlag &= ~E_PET_TYPE_ITEM
    AdjustDialog()

def UpdatePetInfo(self) -> None:
    # 펫의 스킬정보를 가져와서 Skill Window에 표시한다.
    SetSkillIcon()

def OnMouseDownSummonAttack(self, key) -> "VOID":
    # 버튼위에 마우스 우클릭시 버튼 다운 이미지 표시
    if not m_uiSummonPetID:
        return

    if key.m_nID != UD_RIGHT_BUTTON:
        return

    #m_pBtnSummonAttack->SetPosition(2, 2);
    #m_pBtnSummonAttack->SetWidth(NTL_ITEM_ICON_SIZE - 4);
    #m_pBtnSummonAttack->SetHeight(NTL_ITEM_ICON_SIZE - 4);

    m_pBtnSummonAttack.GetSurfaceFocus().clear()
    m_pBtnSummonAttack.AddSurfaceFocus(m_surAttackBtnDown)
    m_pBtnSummonAttack.CaptureMouse()

def OnClickSummonAttack(self, key) -> "VOID":
    if not m_uiSummonPetID:
        return

    # Only attack when right-clicking the mouse.
    if key.m_nID != UD_RIGHT_BUTTON:
        return

    m_pBtnSummonAttack.GetSurfaceFocus().clear()
    m_pBtnSummonAttack.AddSurfaceFocus(m_surAttackBtnUp)
    m_pBtnSummonAttack.ReleaseMouse()

    # peessi: When the UI disappears while in MouseCapture state, cancel the action for consistency.
    if not m_pBtnSummonAttack.IsVisibleTruly():
        return

    #// Make the pet attack the set target.
    # Process of commanding the pet to the server
    pSobPet = CNtlSobPet(GetNtlSobManager().GetSobObject(m_uiSummonPetID))
    if not pSobPet:
        return

    hTarget = Logic_GetAvatarTargetHandle()
    if hTarget == INVALID_SERIAL_ID:
        return

    if not Logic_IsEnemyTagetFromPetActor(pSobPet, hTarget):  # Check if the target can be attacked.
        return

    API_GetSLPacketGenerator().SendPetAttackTargetNfy(pSobPet.GetServerSyncAvatarType())

    # CNtlSLEventGenerator::SobPetBeginAttack(m_uiSummonPetID, hTarget);

def OnMouseEnter(self, pComponent) -> "VOID":
    m_bVisibeFocus = True  # Highlight the icon focus.

    # Display the tooltip.
    nX = m_pThis.GetPosition().left
    nY = m_pThis.GetPosition().top - 60
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_JUST_WTEXT, nX, nY, GetDisplayStringManager().GetString("DST_PET_TOOLTIP_ATTACK"), DIALOG_PET_SKILL_SLOT)

def OnMove(self, iOldX, iOldY) -> "VOID":
    pQuickSlotGui = GetDialogManager().GetDialog(DIALOG_QUICKSLOT)
    rect = pQuickSlotGui.GetPosition()
    nPosX = rect.left
    nPosY = rect.top - 38

    m_surFocus.SetRectWH(nPosX, nPosY, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
    for i in range(0, SUMMON_PET_MAX_SKILL):
        nX = nPosX + (i + 1) * 35
        m_surSummonSkill[i].SetRectWH(nX, nPosY, NTL_ITEM_ICON_SIZE, NTL_ITEM_ICON_SIZE)
        m_CoolTimeEffect[i].SetPosition(nX, nPosY)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_bVisibeFocus = False

    # Remove the tooltip.
    if GetInfoWndManager().GetRequestGui() == DIALOG_PET_SKILL_SLOT:
        GetInfoWndManager().ShowInfoWindow(False)

def SetSkillIcon(self) -> None:
    if not m_uiSummonPetID:
        for i in range(0, SUMMON_PET_MAX_SKILL):
            m_pSobSkillIcon[i] = None
        return

    pSobPet = GetNtlSobManager().GetSobObject(m_uiSummonPetID)
    if not pSobPet:
        return

    for i in range(0, SUMMON_PET_MAX_SKILL):
        pSobSkill = pSobPet.GetSkillContainer().GetSkill(i)
        if not pSobSkill:
            m_pSobSkillIcon[i] = None
            m_surSummonSkill[i].UnsetTexture()
            continue

        m_pSobSkillIcon[i] = pSobSkill.GetIcon()
        m_surSummonSkill[i].SetTexture(gui.CTexture(m_pSobSkillIcon[i].GetImage()))

def UpdateSkillIcon(self, fElapsedTime) -> None:
    for i in range(0, SUMMON_PET_MAX_SKILL):
        if m_pSobSkillIcon[i]:
            if m_pSobSkillIcon[i].GetIconState() == CNtlSobIcon.ICON_STATE_COOLING and not m_CoolTimeEffect[i].IsWork():
                m_CoolTimeEffect[i].StartProc(m_pSobSkillIcon[i].GetMaxCoolingTime())
            elif m_pSobSkillIcon[i].GetIconState() != CNtlSobIcon.ICON_STATE_COOLING and m_CoolTimeEffect[i].IsWork():
                m_CoolTimeEffect[i].EndProc()

    for i in range(0, SUMMON_PET_MAX_SKILL):
        if m_CoolTimeEffect[i].IsWork() and m_pSobSkillIcon[i]:
            fCurrentTime = 0.0

            # 스킬의 남은 쿨타임을 가져온다.
            fCurrentTime = m_pSobSkillIcon[i].GetCoolingTime()
            m_CoolTimeEffect[i].Update(fCurrentTime)


def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    nX += m_pThis.GetPosition().left
    nY += m_pThis.GetPosition().top

    bIn = False
    for i in range(0, SUMMON_PET_MAX_SKILL):
        if m_pSobSkillIcon[i] and m_surSummonSkill[i].GetTexture():
            if m_surSummonSkill[i].PtInRect(nX, nY):
                GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_SKILL, nX, nY, m_pSobSkillIcon[i].GetSobObj(), DIALOG_PET_SKILL_SLOT)
                bIn = True
                break

    if not bIn:
        if GetInfoWndManager().GetRequestGui() == DIALOG_PET_SKILL_SLOT:
            GetInfoWndManager().ShowInfoWindow(False)

def OnMouseDialogLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_PET_SKILL_SLOT:
        GetInfoWndManager().ShowInfoWindow(False)

def OnClickTransformCancel(self, pComponent) -> "VOID":
    GetDboGlobal().GetGamePacketGenerator().SendTransformCancelReq()

def GetInfoFlag(self) -> "RwUInt32":
    return m_uiInfoFlag

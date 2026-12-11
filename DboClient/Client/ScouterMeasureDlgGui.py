# -*- coding: utf-8 -*-
"""
DboClient/Client/ScouterMeasureDlgGui.py

Python module, lovingly hand-ported from `DboClient/Client/ScouterMeasureDlgGui.cpp` (737 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ScouterMeasureDlgGui import *  # noqa: F403 (it is fine)


# core
from math import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)
# table
from ItemTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)

# dbo
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)


# time schudle
dTIME_DISPLAY_POWER = 4.

dTIME_LIMIT = 15.



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_bOutofOrder(false) -> ",":
        m_bShowCombatInfo = False

def __del__(self):
    NTL_FUNCTION("CScouterMeasureDlgGui::~CScouterMeasureDlgGui")

    NTL_RETURNVOID()

def Create(self) -> "RwBool":
    NTL_FUNCTION("CScouterMeasureDlgGui::Create")

    if not CNtlPLGui.Create("", "gui\\ScouterMeasureDlg.srf", "gui\\ScouterMeasureDlg.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(0)


    m_pFlaMeasureBg = (gui.CFlash*)GetComponent("flaMeasureBg")
    m_pFlaMeasureBg.PlayMovie(False)

    m_pFlashDirect = (gui.CFlash*)GetComponent("flaMeasureDirect")
    m_pFlashDirect.PlayMovie(False)

    m_pPn_AttackRate = (gui.CPanel*)GetComponent("Pn_AttackRate")
    m_pPn_DodgeRate = (gui.CPanel*)GetComponent("Pn_DodgeRate")

    m_pdlgPhysicalEnergy = (gui.CDialog*)GetComponent("dlgPhysicalEnergy")

    m_pPn_OffenceBg = (gui.CPanel*)GetComponent("Pn_OffenceBg")
    m_pPn_DefenceBg = (gui.CPanel*)GetComponent("Pn_DefenceBg")
    m_pPn_AttackEnergyName = (gui.CPanel*)GetComponent("Pn_AttackEnergyName")

    m_pPn_EnergyOffece = (gui.CPanel*)GetComponent("Pn_EnergyOffece")
    m_pPgb_PhysicalOffence = (gui.CProgressBar*)GetComponent("Pgb_PhysicalOffence")

    m_pPn_EnergyDefence = (gui.CPanel*)GetComponent("Pn_EnergyDefence")
    m_pPgb_PhysicalDefence = (gui.CProgressBar*)GetComponent("Pgb_PhysicalDefence")

    m_pStb_PhysicalOffence = (gui.CStaticBox*)GetComponent("Stb_PhysicalOffence")
    m_pStb_EnergyOffece = (gui.CStaticBox*)GetComponent("Stb_EnergyOffece")
    m_pStb_PhysicalDefence = (gui.CStaticBox*)GetComponent("Stb_PhysicalDefence")
    m_pStb_EnergyDefence = (gui.CStaticBox*)GetComponent("Stb_EnergyDefence")

    rect: "CRectangle" = None

    # Number indicating red power
    m_Number[NUMBERCOLOR_RED].Create()
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_0"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_1"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_2"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_3"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_4"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_5"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_6"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_7"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_8"))
    m_Number[NUMBERCOLOR_RED].SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureRed_9"))
    m_Number[NUMBERCOLOR_RED].SetNumGap(-5)

    # Number indicating yellow power
    m_Number[NUMBERCOLOR_YELLOW].Create()
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_0"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_1"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_2"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_3"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_4"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_5"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_6"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_7"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_8"))
    m_Number[NUMBERCOLOR_YELLOW].SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureYellow_9"))
    m_Number[NUMBERCOLOR_YELLOW].SetNumGap(-5)

    # Number indicating white power
    m_Number[NUMBERCOLOR_WHITE].Create()
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_0"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_1"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_2"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_3"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_4"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_5"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_6"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_7"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_8"))
    m_Number[NUMBERCOLOR_WHITE].SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterMeasureWhite_9"))
    m_Number[NUMBERCOLOR_WHITE].SetNumGap(-5)

    # Distance
    m_NumberDistance.Create()
    m_NumberDistance.SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_0"))
    m_NumberDistance.SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_1"))
    m_NumberDistance.SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_2"))
    m_NumberDistance.SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_3"))
    m_NumberDistance.SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_4"))
    m_NumberDistance.SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_5"))
    m_NumberDistance.SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_6"))
    m_NumberDistance.SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_7"))
    m_NumberDistance.SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_8"))
    m_NumberDistance.SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterUnitNum_9"))
    m_NumberDistance.SetNumGap(-4)
    m_NumberDistance.SetRate(.8f)

    m_srfDistanceMark.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterDistanceMark"))
    m_srfDistanceUnit.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterDistanceUnit"))

    m_numberHitRate.Create()
    m_numberHitRate.SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_0"))
    m_numberHitRate.SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_1"))
    m_numberHitRate.SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_2"))
    m_numberHitRate.SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_3"))
    m_numberHitRate.SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_4"))
    m_numberHitRate.SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_5"))
    m_numberHitRate.SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_6"))
    m_numberHitRate.SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_7"))
    m_numberHitRate.SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_8"))
    m_numberHitRate.SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_9"))
    m_numberHitRate.SetNumGap(-4)
    m_numberHitRate.SetRate(.9f)

    m_numberDodge.Create()
    m_numberDodge.SetSurface(NC_0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_0"))
    m_numberDodge.SetSurface(NC_1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_1"))
    m_numberDodge.SetSurface(NC_2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_2"))
    m_numberDodge.SetSurface(NC_3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_3"))
    m_numberDodge.SetSurface(NC_4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_4"))
    m_numberDodge.SetSurface(NC_5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_5"))
    m_numberDodge.SetSurface(NC_6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_6"))
    m_numberDodge.SetSurface(NC_7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_7"))
    m_numberDodge.SetSurface(NC_8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_8"))
    m_numberDodge.SetSurface(NC_9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber3.srf", "srfScouterEtcNum_9"))
    m_numberDodge.SetNumGap(-4)
    m_numberDodge.SetRate(.9f)

    GetNtlGuiManager().AddUpdateFunc(self)

    # Sig
    m_slotPaint = m_pThis.SigPaint().Connect(self, CScouterMeasureDlgGui.OnPaint)

    LinkMsg(g_EventScouter)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventSobTargetSelectRelease)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CScouterMeasureDlgGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    Clear()

    UnLinkMsg(g_EventScouter)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventSobTargetSelectRelease)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Clear(self) -> "VOID":
    MeasurePower_Destroy()

def StartMeasure(self) -> "VOID":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    uiSerial = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER)

    if uiSerial == INVALID_SERIAL_ID:
        return

    pScouterItem = CNtlSobItem(GetNtlSobManager().GetSobObject(uiSerial))
    pScouterItemAttr = CNtlSobItemAttr(pScouterItem.GetSobAttr())

    if pScouterItemAttr.GetDur() == 0:
        return

    if MeasurePower_Init() == False:
        return

    GetDialogManager().OpenDialog(DIALOG_SCOUTER_MEASURE)

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pFlaMeasureBg.Update(fElapsed)
    m_pFlashDirect.Update(fElapsed)

    m_scouterData.fTimer += fElapsed

    if dTIME_LIMIT <= m_scouterData.fTimer:
        EndDisplayImmediately()
        return

    if m_bOutofOrder:
        if m_scouterData.fTimer >= m_scouterData.fTimeRecievePower:
            EndDisplayImmediately()
            return
        else:
            return


    if m_scouterData.bShowScouterBack == False:
        m_scouterData.fTimeDisplayPower += fElapsed

def MeasurePower_Init(self) -> "RwBool":
    hTarget = Logic_GetAvatarTargetHandle()
    if hTarget == INVALID_SERIAL_ID:
        # No target
        GetAlarmManager().AlarmMessage("DST_TARGET_NONE")
        return False

    # It is already being measured.
    if m_scouterData.hTarget == hTarget:
        return False

    pSob = GetNtlSobManager().GetSobObject(hTarget)
    NTL_ASSERT(pSob, "CScouterMeasureDlgGui::MeasurePower_Init, Not exist target of handle " << hTarget)
    if pSob.GetClassID() == SLCLASS_AVATAR or pSob.GetClassID() == SLCLASS_PLAYER or pSob.GetClassID() == SLCLASS_NPC or pSob.GetClassID() == SLCLASS_MONSTER or pSob.GetClassID() == SLCLASS_PET:
        m_scouterData.hTarget = hTarget
        m_scouterData.pSobTarget = pSob

        #
        m_pFlaMeasureBg.RestartMovie()

        #
        m_pFlashDirect.RestartMovie()

        Logic_PlayGUISound(GSD_SYSTEM_SCOUTER_SCAN)

        MeasurePower_AskPowertoServer()

        return True

    return False

def MeasurePower_Destroy(self) -> "VOID":
    m_scouterData.hTarget = INVALID_SERIAL_ID
    m_scouterData.pSobTarget = None
    m_scouterData.dwDisplayFlag = 0
    m_scouterData.fTimer = 0.

    m_scouterData.bShowScouterBack = True
    m_scouterData.uiOffencePower = 0
    m_scouterData.uiMoreMeasureCount = 0
    m_scouterData.fTimeRecievePower = 0.
    m_scouterData.fTimeAdjustPower = 0.
    m_scouterData.fTimeDisplayPower = 0.
    m_scouterData.iAdjustCount = 0
    m_scouterData.bAskPower = False

def MeasurePower_Display(self, uiPower, nPhysOffence, nPhysDefence, nEnergyOffence, nEnergyDefence, nHitRate, nDodge) -> "VOID":
    m_scouterData.uiMoreMeasureCount += 1
    m_scouterData.fTimeRecievePower = m_scouterData.fTimer
    m_scouterData.uiOffencePower = uiPower
    m_scouterData.iAdjustCount = 0
    m_scouterData.bAskPower = False

    m_bShowCombatInfo = Logic_ExistScouterEffect(ACTIVE_SCOUTER_CHECK_ABILITY_ATTACK)

    if m_bShowCombatInfo:
        if nPhysOffence <= 0:
            nPhysOffence = 1
        if nPhysDefence <= 0:
            nPhysDefence = 1
        if nEnergyOffence <= 0:
            nEnergyOffence = 1
        if nEnergyDefence <= 0:
            nEnergyDefence = 1

        fTotalOffence = float(nPhysOffence + nEnergyOffence)
        fTotalDefence = float(nPhysDefence + nEnergyDefence)

        fPhysicalOffencePercent = (nPhysOffence / fTotalOffence) * 100.
        fPhysicalDefencePercent = (nPhysDefence / fTotalDefence) * 100.

        fEnergyOffencePercent = (nEnergyOffence / fTotalOffence) * 100.
        fEnergyDefencePercent = (nEnergyDefence / fTotalDefence) * 100.

        m_pPgb_PhysicalOffence.SetPos(fEnergyOffencePercent)
        m_pPgb_PhysicalDefence.SetPos(fEnergyDefencePercent)

        m_pStb_PhysicalOffence.Format("%d%%", (fPhysicalOffencePercent + 0.5))
        m_pStb_PhysicalOffence.Show()

        m_pStb_EnergyOffece.Format("%d%%", (fEnergyOffencePercent + 0.5))
        m_pStb_EnergyOffece.Show()

        m_pStb_PhysicalDefence.Format("%d%%", (fPhysicalDefencePercent + 0.5))
        m_pStb_PhysicalDefence.Show()

        m_pStb_EnergyDefence.Format("%d%%", (fEnergyDefencePercent + 0.5))
        m_pStb_EnergyDefence.Show()

        m_pdlgPhysicalEnergy.Show()

        m_pPn_AttackRate.Show()
        m_pPn_DodgeRate.Show()

        m_numberHitRate.SetNumber(nHitRate)
        m_numberDodge.SetNumber(nDodge)
    else:
        m_pStb_PhysicalOffence.Show(False)
        m_pStb_EnergyOffece.Show(False)
        m_pStb_PhysicalDefence.Show(False)
        m_pStb_EnergyDefence.Show(False)

        m_pdlgPhysicalEnergy.Show(False)
        m_pPn_AttackRate.Show(False)
        m_pPn_DodgeRate.Show(False)



    pSobObj = GetNtlSobManager().GetSobObject(m_scouterData.hTarget)
    if pSobObj.GetClassID() == SLCLASS_MONSTER:
        pMonsterAttr = CNtlSobMonsterAttr(pSobObj.GetSobAttr())
        pMobData = pMonsterAttr.GetMobTbl()
        bHaveScanData = False

        pGroupScouter = GetNtlStorageManager().GetStorageGroup(eNTL_STORAGE_GROUP_SCOUTER)

        if pGroupScouter.IsUseMonsterScouter(pMobData.dwMobGroup) or pMobData.bShow_Name:
            bHaveScanData = True


        pGroupScouter.UseMonsterScouter(pMobData.dwMobGroup, m_scouterData.uiOffencePower)
        #	CDboEventGenerator::TargetStatusRefresh();

        if bHaveScanData == False:
            it: "CNtlSobGroup.MapObject.iterator" = None
            pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_MONSTER)

            pTargetMonsterAttr = None
            for it in range(pSobGroup.GetObjects().begin(), pSobGroup.GetObjects().end()):
                pMonster = CNtlSobMonster(it.second)
                pTargetMonsterAttr = CNtlSobMonsterAttr(pMonster.GetSobAttr())
                pMOB_TBLDAT = pTargetMonsterAttr.GetMobTbl()

                if pMobData.dwMobGroup == pMOB_TBLDAT.dwMobGroup:
                    Logic_SetHeadNameColor(it.second)

def MeasurePower_AskPowertoServer(self) -> "VOID":
    # Make a renewal request to the server.
    GetDboGlobal().GetGamePacketGenerator().SendScouterMeasure(m_scouterData.hTarget)
    m_scouterData.bAskPower = True

def EndDisplayImmediately(self) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_SCOUTER_MEASURE)

def OnPaint(self) -> "VOID":
    if m_scouterData.hTarget == INVALID_SERIAL_ID:
        return

    focusPos: "CPos" = None
    v3Pos: "RwV3d" = None
    fTargetHeight: "RwReal" = None
    rect: "CRectangle" = None
    byNumberColor: "RwUInt8" = None

    pAttr = CNtlSobAvatarAttr(GetNtlSLGlobal().GetSobAvatar().GetSobAttr())

    fPowerRate = m_scouterData.uiOffencePower / pAttr.GetAP()

    v3Pos = m_scouterData.pSobTarget.GetPosition()
    fTargetHeight = m_scouterData.pSobTarget.GetSobProxy().GetPLEntityHeight()

    if fPowerRate >= 1.6:
        byNumberColor = NUMBERCOLOR_RED
    elif fPowerRate >= 1.3:
        byNumberColor = NUMBERCOLOR_YELLOW
    else:
        byNumberColor = NUMBERCOLOR_WHITE

    if GetGuiFuntor().Calc3DPosTo2D(v3Pos, fTargetHeight / 2, None, focusPos):
        rect.left = focusPos.x - 800 / 2
        rect.top = focusPos.y - 800 / 2
        rect.right = focusPos.x + 800 / 2
        rect.bottom = focusPos.y + 800 / 2

        m_pFlaMeasureBg.Show(True)
        m_pFlaMeasureBg.SetPosition(rect)
        m_pFlashDirect.Show(True)
        m_pFlashDirect.SetPosition(rect)

        RwInt32 iPosX, iPosY
        rtRect: "CRectangle" = None
        v3Distance: "RwV3d" = None

        # adjust
        iPosX = focusPos.x - 85
        iPosY = focusPos.y - 80

        # Power Level
        m_Number[byNumberColor].SetNumber(m_scouterData.uiOffencePower)
        m_Number[byNumberColor].SetPosition(iPosX, iPosY)
        m_Number[byNumberColor].Render()

        # 'M'
        rtRect = m_Number[byNumberColor].GetScreenRect()
        iPosX = rtRect.right
        iPosY = rtRect.bottom + 5
        m_srfDistanceUnit.SetPosition(iPosX, iPosY)
        m_srfDistanceUnit.Render()

        # Distance Number
        m_srfDistanceUnit.GetRect(rtRect)
        v3Distance = m_scouterData.pSobTarget.GetPosition() - GetNtlSLGlobal().GetSobAvatar().GetPosition()

        m_NumberDistance.SetNumber(RwV3dLength(v3Distance))
        m_NumberDistance.SetPosition(rtRect.left - 5, iPosY)
        m_NumberDistance.Render()

        # Distance Mark
        rtRect = m_NumberDistance.GetScreenRect()
        m_srfDistanceMark.SetPosition(rtRect.left - m_srfDistanceMark.GetWidth() - 5, iPosY)
        m_srfDistanceMark.Render()

        # stats
        if m_bShowCombatInfo:
            rtRect = m_Number[byNumberColor].GetScreenRect()

            # Hit Rate Number
            m_numberHitRate.SetPosition(rtRect.right + 20, iPosY + 30)
            m_numberHitRate.Render()
            # Hit Rate Text
            m_pPn_AttackRate.SetPosition(m_numberHitRate.GetScreenRect().left - m_pPn_AttackRate.GetWidth() - 10, iPosY + 29)

            # Dodge Number
            m_numberDodge.SetPosition(rtRect.right + 20, iPosY + 48)
            m_numberDodge.Render()
            # Dodge Text
            m_pPn_DodgeRate.SetPosition(m_numberDodge.GetScreenRect().left - m_pPn_DodgeRate.GetWidth() - 10, iPosY + 47)

            # Combat Info
            iPosX = ((rect.left + rect.right) / 2) - (m_pdlgPhysicalEnergy.GetWidth() / 2)

            m_pdlgPhysicalEnergy.SetPosition(iPosX, focusPos.y + 70)
            m_pdlgPhysicalEnergy.Show()

            m_pPn_AttackRate.Show()
            m_pPn_DodgeRate.Show()
    else:
        m_pFlaMeasureBg.Show(False)
        m_pFlashDirect.Show(False)
        m_pdlgPhysicalEnergy.Show(False)
        m_pPn_AttackRate.Show(False)
        m_pPn_DodgeRate.Show(False)

def SwitchDialog(self, bOpen) -> "RwInt32":
    m_bOutofOrder = False

    if bOpen:
        Show(True)
    else:
        Clear()
        Show(False)

    return True

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CScouterMeasureDlgGui::HandleEvents")


    if msg.Id == g_EventScouter:
        pEvent = msg.pData

        match pEvent.iType:
            case SCOUTER_EVENT_STATUS:
                if pEvent.iUserData2 == False and m_scouterData.hTarget != INVALID_SERIAL_ID:
                    EndDisplayImmediately()
            break
            case SCOUTER_EVENT_MEASURE_POWER_START:
                if m_scouterData.hTarget != INVALID_SERIAL_ID:
                    EndDisplayImmediately()

                StartMeasure()
            break
            case SCOUTER_EVENT_MEASURE_MEASURE_RESULT:
                if m_scouterData.hTarget != pEvent.uiUserData:
                    return

                ArmorBattleAttr = 0
                MainBattleAttr = 0

                IsDragonball = False

                MobTblidx = INVALID_TBLIDX

                if m_scouterData.uiMoreMeasureCount == 0:
                    # Use the scouter to measure your combat power for the tutorial.
                    hHandle = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER)
                    pITEM_TBLDAT = Logic_GetItemDataFromSob(hHandle)
                    uiClassID = m_scouterData.pSobTarget.GetClassID()
                    uiTargetTableIndex = 0xffffffff

                    match uiClassID:
                        case SLCLASS_AVATAR:
                            NTL_RETURNVOID()
                        break
                        case SLCLASS_PLAYER:
                            pPlayer = CNtlSobPlayerAttr(m_scouterData.pSobTarget.GetSobAttr())
                            uiTargetTableIndex = pPlayer.GetPcTbl().tblidx
                            ArmorBattleAttr = pPlayer.GetArmorBattleAttr()
                            MainBattleAttr = pPlayer.GetMainBattleAttr()
                        break
                        case SLCLASS_NPC:
                            pNPC = CNtlSobNpcAttr(m_scouterData.pSobTarget.GetSobAttr())
                            uiTargetTableIndex = pNPC.GetNpcTbl().tblidx
                            ArmorBattleAttr = pNPC.GetNpcTbl().byBattle_Attribute
                        break
                        case SLCLASS_MONSTER:
                            pMonster = CNtlSobMonsterAttr(m_scouterData.pSobTarget.GetSobAttr())
                            uiTargetTableIndex = pMonster.GetMobTbl().dwMobGroup
                            ArmorBattleAttr = pMonster.GetMobTbl().byBattle_Attribute
                            IsDragonball = pMonster.IsHaveDragonBall()

                            pMonster.GetMobTbl().dwAi_Bit_Flag

                            MobTblidx = pMonster.GetMobTbl().tblidx
                        break
                        case SLCLASS_PET:
                            pPet = CNtlSobPetAttr(m_scouterData.pSobTarget.GetSobAttr())
                            uiTargetTableIndex = pPet.GetNpcTbl().tblidx
                            ArmorBattleAttr = pPet.GetNpcTbl().byBattle_Attribute
                        break
                        case _:
                            NTL_ASSERT(False, "CScouterMeasureDlgGui::HandleEvents, g_EventScouter, SCOUTER_EVENT_MEASURE_MEASURE_RESULT, Can not measure target of class ID : " << uiClassID)
                        break

                    CNtlSLEventGenerator.TSScoutUse(pITEM_TBLDAT.tblidx, uiClassID, uiTargetTableIndex)
                    Logic_SendTutorialCondition(ETL_CONDITION_TYPE_SCOUTER_POWERLEVEL)

                    MeasurePower_Display(pEvent.iUserData2, pEvent.iUserData3, pEvent.iUserData4, pEvent.iUserData5, pEvent.iUserData6, pEvent.iUserData7, pEvent.iUserData8)
                else:
                    MeasurePower_Display(pEvent.iUserData2, pEvent.iUserData3, pEvent.iUserData4, pEvent.iUserData5, pEvent.iUserData6, pEvent.iUserData7, pEvent.iUserData8)
            break
            case SCOUTER_EVENT_MEASURE_ERROR:
                if m_scouterData.hTarget == pEvent.uiUserData:
                    EndDisplayImmediately()
            break
            case SCOUTER_EVENT_EXIT_AFTER_OUT_OF_ORDER:
                EndDisplayImmediately()
            break
            case SCOUTER_EVENT_EXIT:
                EndDisplayImmediately()
            break

            case _:
                break
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32(msg.pData)
        if m_scouterData.hTarget == *pDeleteSerial:
            EndDisplayImmediately()
    elif msg.Id == g_EventSobTargetSelectRelease:
        pEvent = msg.pData

        if m_scouterData.hTarget == pEvent.hSerialId:
            EndDisplayImmediately()

    NTL_RETURNVOID()

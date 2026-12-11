# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLogic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLogic.cpp` (8359 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

from psapi import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NpcTable import *  # noqa: F403 (it is fine)
from PcTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from CharmTable import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from DragonBallTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from DboNavi import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from WorldZoneTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# framework
from NtlTimer import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLDamageBox import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

# simulation
from NtlSobGroup import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectProxy import *  # noqa: F403 (it is fine)
from NtlSobDynamicObject import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectProxy import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSLParty import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlSobCharProxyTransform import *  # noqa: F403 (it is fine)
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
from NtlSobCharProxyEquip import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupScouter import *  # noqa: F403 (it is fine)


g_fCharColliAngle = 0.75
g_fCharSlippingAngle = 0.5
g_uiFlashBalloonWidth = 300
g_uiFlashBalloonHeight = 150
g_fMatrixTime = 0.15
g_fMatrixValue = 0.1
g_fMatrixDelayTime = 0.15
g_fMatrixCamera = 2.0
g_bDispPacketLockMsg = False
g_bDispServerMsg = False

g_byShadowRed = 166
g_byShadowGreen = 166
g_byShadowBlue = 166

g_fTestVal = 1.0
g_fTestVal2 = 1.0
g_fTestVal3 = 1.0

g_nTestVal = 75

g_nBroadCastGuiPosX = 600
g_uiTargetMarkingId = INVALID_SERIAL_ID

g_bActiveAnimSync = True

g_uiLimitMemory = 950
g_uiCreateHitEffectRate = 6

g_v3Default = [1., 1., 1.]




#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# �Լ� ������ ���
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

g_fnGetNPCJobName = None

def LinkCallback_GetNPCJobName(fn) -> None:
    g_fnGetNPCJobName = fn

def Logic_GetSLNPCJobName(byJob) -> "WCHAR":
    if not g_fnGetNPCJobName:
        return None

    return g_fnGetNPCJobName(byJob)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# memory
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_GetCurMemory(PageFaultCount, PeakWorkingSetSize, WorkingSetSize, QuotaPeakPagedPoolUsage, QuotaPagedPoolUsage, QuotaPeakNonPagedPoolUsage, QuotaNonPagedPoolUsage, PagefileUsage, PeakPagefileUsage) -> "bool":
    pmc: "PROCESS_MEMORY_COUNTERS" = None

    if 0 == GetProcessMemoryInfo( GetCurrentProcess(), pmc, len( pmc ) ):
        return False

    PageFaultCount = pmc.PageFaultCount
    PeakWorkingSetSize = pmc.PeakWorkingSetSize
    WorkingSetSize = pmc.WorkingSetSize
    QuotaPeakPagedPoolUsage = pmc.QuotaPeakPagedPoolUsage
    QuotaPagedPoolUsage = pmc.QuotaPagedPoolUsage
    QuotaPeakNonPagedPoolUsage = pmc.QuotaPeakNonPagedPoolUsage
    QuotaNonPagedPoolUsage = pmc.QuotaNonPagedPoolUsage
    PagefileUsage = pmc.PagefileUsage
    PeakPagefileUsage = pmc.PeakPagefileUsage

    return True

def Logic_CalcLimitMemory(TotalPhysMemory) -> None:
    g_uiLimitMemory = 2068

def Logic_IsCreateHitEffect() -> "RwBool":
    PageFaultCount: "DWORD" = None
    PeakWorkingSetSize: "SIZE_T" = None
    WorkingSetSize: "SIZE_T" = None
    QuotaPeakPagedPoolUsage: "SIZE_T" = None
    QuotaPagedPoolUsage: "SIZE_T" = None
    QuotaPeakNonPagedPoolUsage: "SIZE_T" = None
    QuotaNonPagedPoolUsage: "SIZE_T" = None
    PagefileUsage: "SIZE_T" = None
    PeakPagefileUsage: "SIZE_T" = None


    bRes = Logic_GetCurMemory(PageFaultCount, PeakWorkingSetSize, WorkingSetSize, QuotaPeakPagedPoolUsage, QuotaPagedPoolUsage, QuotaPeakNonPagedPoolUsage, QuotaNonPagedPoolUsage, PagefileUsage, PeakPagefileUsage)

    if not bRes:
        return True

    LimitMemory = 1024*1024*g_uiLimitMemory

    if PagefileUsage > LimitMemory or CNtlTimer.GetFps() < 1.0:
        if rand() % g_uiCreateHitEffectRate == 0:
            return True
        else:
            return False

    return True


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# game master key definition
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_IsDevUser() -> "RwBool":
    pMasterInfo = API_GetSLDevMasterInformation()
    if pMasterInfo == None or not pMasterInfo.bDevUser:
        return False

    return True


def Logic_IsUIDevInfoVisible() -> "RwBool":
    return True  # BY DANEOS


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# monster/player logic
# 占쏙옙占쏙옙 : 占쌈듸옙占쏙옙 table data占쏙옙 占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌈듸옙占쏙옙 占심곤옙占싱댐옙.
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# actor 占쌈쇽옙 logic

def Logic_GetName(pSobObj) -> "WCHAR":
    if not pSobObj:
        return None

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetName()

    return None

def Logic_SetLp(pSobObj, uiLp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())

        iMaxLp = pSobLifeAttr.GetMaxLp()
        if uiLp > iMaxLp:
            uiLp = iMaxLp

        pSobLifeAttr.SetLp(uiLp)

        CNtlSLEventGenerator.SobUpdate(pSobActor.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_SetLp(pSobObj, uiLp, uiMaxLp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())

        if uiLp > uiMaxLp:
            uiLp = uiMaxLp

        pSobLifeAttr.SetLp(uiLp)
        pSobLifeAttr.SetMaxLp(uiMaxLp)

        CNtlSLEventGenerator.SobUpdate(pSobActor.GetSerialID(), EVENT_AIUT_ATTR, 0)


def Logic_SetLpPlusMinus(pSobObj, iDeltaLp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        iCurrLp = Logic_GetLp (pSobObj)

        iCurrLp = iCurrLp - iDeltaLp
        if iCurrLp < 0:
            iCurrLp = 0

        Logic_SetLp(pSobObj, iCurrLp)


def Logic_GetLp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_LP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetLp()

    return NTL_INVALID_LP



def Logic_GetMaxLp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_LP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetMaxLp()

    return NTL_INVALID_LP

def Logic_SetEp(pSobObj, uiEp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        pSobLifeAttr.SetEp(uiEp)

        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_SetEp(pSobObj, uiEp, uiMaxEp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        pSobLifeAttr.SetEp(uiEp)
        pSobLifeAttr.SetMaxEp(uiMaxEp)

        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_GetEp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_EP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetEp()

    return NTL_INVALID_EP

def Logic_GetMaxEp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_EP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetMaxEp()

    return NTL_INVALID_EP

def Logic_SetRp(pSobObj, uiRp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        GetNtlSLGlobal().GetAvatarInfo().sCharPf.wCurRP = uiRp
        #CNtlSLEventGenerator::SobUpdate(pSobObj->GetSerialID(), EVENT_AIUT_ATTR, 0);

def Logic_SetRp(pSobObj, uiRp, uiMaxRp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        pSobLifeAttr.SetMaxRp(uiMaxRp)

        GetNtlSLGlobal().GetAvatarInfo().sCharPf.wCurRP = uiRp

        #CNtlSLEventGenerator::SobUpdate(pSobObj->GetSerialID(), EVENT_AIUT_ATTR, 0);

def Logic_GetRp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_RP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return GetNtlSLGlobal().GetAvatarInfo().sCharPf.wCurRP

    return NTL_INVALID_RP

def Logic_GetMaxRp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_RP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetMaxRp()

    return NTL_INVALID_RP


def Logic_SetRpStock(pSobObj, uiRpStock) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())

        if uiRpStock > GetNtlSLGlobal().GetAvatarInfo().sCharPf.byCurRPBall:
            # RP Stock占쏙옙 占시띰옙占쏙옙占쏙옙 占싱븝옙트
            if Logic_GetActorStateId(pSobActor) == NTL_FSMSID_CHARGING:
                pSobActor.GetSobProxy().CreatePLEffect(NTL_VID_RPBALL_UP, pSobActor.GetPosition())

            Logic_SetRp( pSobObj, 0 )

        GetNtlSLGlobal().GetAvatarInfo().sCharPf.byCurRPBall = uiRpStock
        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_SetRpStockMax(pSobObj, uiRpStockMax) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        GetNtlSLGlobal().GetAvatarInfo().byMaxRpStock = uiRpStockMax
        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_GetRpStock(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_RP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return GetNtlSLGlobal().GetAvatarInfo().sCharPf.byCurRPBall

    return NTL_INVALID_RP

def Logic_GetMaxRpStock(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_RP

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return GetNtlSLGlobal().GetAvatarInfo().byMaxRpStock

    return NTL_INVALID_RP

def Logic_SetAp(pSobObj, nAp, nMaxAp) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor(pSobObj)
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())

        if nAp > nMaxAp:
            nAp = nMaxAp

        pSobLifeAttr.SetAp(nAp)
        pSobLifeAttr.SetMaxAp(nMaxAp)

        CNtlSLEventGenerator.SobSetAp(nAp, nMaxAp)

def Logic_SetLevel(pSobObj, byLevel) -> None:
    if not pSobObj:
        return

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        pSobLifeAttr.SetLevel(byLevel)
        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR | EVENT_AIUT_ATTR_LEVELUP, 0)

def Logic_GetLevel(pSobObj) -> "RwUInt8":
    if not pSobObj:
        return NTL_INVALID_LEVEL

    pSobActor = CNtlSobActor( pSobObj )
    if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
        pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
        return pSobLifeAttr.GetLevel()

    return NTL_INVALID_LEVEL

# exp
def Logic_SetExp(pSobObj, uiExp) -> None:
    if not pSobObj:
        return

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pAvatarAttr = CNtlSobAvatarAttr(pSobObj.GetSobAttr())
        pAvatarAttr.m_uiExp = uiExp

        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0)

def Logic_GetExp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_EXP

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pAvatarAttr = CNtlSobAvatarAttr(pSobObj.GetSobAttr())
        return pAvatarAttr.m_uiExp

    return NTL_INVALID_EXP

def Logic_SetMaxExp(pSobObj, uiMaxExp) -> None:
    if not pSobObj:
        return

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pAvatarAttr = CNtlSobAvatarAttr(pSobObj.GetSobAttr())
        pAvatarAttr.m_uiMaxExp = uiMaxExp

        CNtlSLEventGenerator.SobUpdate(pSobObj.GetSerialID(), EVENT_AIUT_ATTR, 0 )

def Logic_GetMaxExp(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NTL_INVALID_EXP

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pAvatarAttr = CNtlSobAvatarAttr(pSobObj.GetSobAttr())
        return pAvatarAttr.m_uiMaxExp

    return NTL_INVALID_EXP

def Logic_SetZenny(uiZenny) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    Logic_PlayGUISound(GSD_SYSTEM_USE_MONEY)

    pAvatarAttr.m_uiZenny = uiZenny
    CNtlSLEventGenerator.SobUpdate( pAvatar.GetSerialID(), EVENT_AIUT_ZENNY, 0 )

def Logic_GetZenny() -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    uiAdjustedZenny = pAvatarAttr.m_uiZenny

    for i in range(0, SAdjustZennyInfo.NUM_TYPE):
        uiAdjustedZenny += GetNtlSLGlobal().GetAdjustZennyInfo().GetAdjustZenny( i )

    return uiAdjustedZenny

def Logic_SetHlsCash(dwCash) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    pAvatarAttr.m_dwHlsCash = dwCash

def Logic_GetHlsCash() -> "DWORD":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    return pAvatarAttr.m_dwHlsCash

def Logic_SetWaguCoin(dwCoin) -> None:
    GetNtlSLGlobal().GetAvatarInfo().wWaguCoin = dwCoin

def Logic_GetWaguCoin() -> "DWORD":
    return GetNtlSLGlobal().GetAvatarInfo().wWaguCoin

def Logic_SetEventCoin(dwCoin) -> None:
    GetNtlSLGlobal().GetAvatarInfo().wEventCoin = dwCoin

def Logic_GetEventCoin() -> "DWORD":
    return GetNtlSLGlobal().GetAvatarInfo().wEventCoin

def Logic_SetWaguPoint(dwPoint) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    pAvatarAttr.m_dwWaguPoint = dwPoint

def Logic_GetWaguPoint() -> "DWORD":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    return pAvatarAttr.m_dwWaguPoint

def Logic_SetSp(uiSp) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    pAvatarAttr.m_uiSp = uiSp
    CNtlSLEventGenerator.SobUpdate( pAvatar.GetSerialID(), EVENT_AIUT_SKILL_SP, 0 )

def Logic_GetSp() -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    return pAvatarAttr.m_uiSp

def Logic_SetHonorPoint(uiHonorPoint) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    pAvatarAttr.m_uiHonorPoint = uiHonorPoint
    CNtlSLEventGenerator.SobUpdate( pAvatar.GetSerialID(), EVENT_AIUT_POINT_HONOR, 0 )

def Logic_GetHonorPoint() -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    return pAvatarAttr.m_uiHonorPoint

def Logic_SetMudosaPoint(uiMudosaPoint) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    pAvatarAttr.m_uiMudosaPoint = uiMudosaPoint
    CNtlSLEventGenerator.SobUpdate( pAvatar.GetSerialID(), EVENT_AIUT_POINT_MUDOSA, 0 )

def Logic_GetMudosaPoint() -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pAvatar == None:
        return 0

    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )

    return pAvatarAttr.m_uiMudosaPoint

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# avatar status value
def Logic_SetStatus(pSobObj, byAttributeTotalCount, pData, byBattle_Attribute_Ofence, byBattle_Attribute_Defence) -> None:
    if pSobObj == None:
        return

    pAvatar = None
    pAvatarAttr = None

    if pSobObj.GetClassID() != SLCLASS_AVATAR and pSobObj.GetClassID() != SLCLASS_PLAYER and pSobObj.GetClassID() != SLCLASS_PET:
        return

    if pSobObj.GetClassID() == SLCLASS_AVATAR:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

        pAvatarAttr.SetMainBattleAttr(byBattle_Attribute_Ofence)
        pAvatarAttr.SetArmorBattleAttr(byBattle_Attribute_Defence)

    pBattleAttr = CNtlSobBattleAttr(pSobObj.GetSobAttr())

    sAttrData: "sAVATAR_ATTRIBUTE" = None

    sAttrData.Str = pBattleAttr.m_Str
    sAttrData.Con = pBattleAttr.m_Con
    sAttrData.Foc = pBattleAttr.m_Foc
    sAttrData.Dex = pBattleAttr.m_Dex
    sAttrData.Sol = pBattleAttr.m_Sol
    sAttrData.Eng = pBattleAttr.m_Eng
    sAttrData.MaxLp = pBattleAttr.GetMaxLp()
    sAttrData.wMaxEP = pBattleAttr.GetMaxEp()
    sAttrData.MaxAp = pBattleAttr.GetMaxAp()
    sAttrData.wMaxRP = pBattleAttr.GetMaxRp()
    sAttrData.wLpRegen = pBattleAttr.m_wLpRegen
    sAttrData.wLpSitdownRegen = pBattleAttr.m_wLpSitdownRegen
    sAttrData.wLpBattleRegen = pBattleAttr.m_wLpBattleRegen
    sAttrData.wEpRegen = pBattleAttr.m_wEpRegen
    sAttrData.wEpSitdownRegen = pBattleAttr.m_wEpSitdownRegen
    sAttrData.wEpBattleRegen = pBattleAttr.m_wEpBattleRegen

    sAttrData.wPhysicalOffence = pBattleAttr.m_wPhysicalOffence
    sAttrData.wPhysicalDefence = pBattleAttr.m_wPhysicalDefence
    sAttrData.wEnergyOffence = pBattleAttr.m_wEnergyOffence
    sAttrData.wEnergyDefence = pBattleAttr.m_wEnergyDefence
    sAttrData.wAttackRate = pBattleAttr.m_wAttackRate
    sAttrData.wDodgeRate = pBattleAttr.m_wDodgeRate
    sAttrData.wBlockRate = pBattleAttr.m_wBlockRate
    sAttrData.wBlockDamageRate = pBattleAttr.m_wBlockDamageRate
    sAttrData.wCurseSuccessRate = pBattleAttr.m_wCurseSuccessRate
    sAttrData.wCurseToleranceRate = pBattleAttr.m_wCurseToleranceRate
    sAttrData.wPhysicalCriticalRate = pBattleAttr.m_wPhysicalCriticalRate
    sAttrData.wEnergyCriticalRate = pBattleAttr.m_wEnergyCriticalRate
    sAttrData.fPhysicalCriticalDamageRate = pBattleAttr.m_fPhysicalCriticalDamageRate
    sAttrData.fEnergyCriticalDamageRate = pBattleAttr.m_fEnergyCriticalDamageRate
    sAttrData.fRunSpeed = pBattleAttr.GetRunSpeed()
    sAttrData.fFlySpeed = pBattleAttr.GetFlySpeed()
    sAttrData.fFlyDashSpeed = pBattleAttr.GetFlyDashSpeed()
    sAttrData.fFlyAccelSpeed = pBattleAttr.GetFlyAccelSpeed()
    sAttrData.wAttackSpeedRate = pBattleAttr.m_wAttackSpeedRate
    sAttrData.fAttackRange = pBattleAttr.GetAttackRange()
    sAttrData.fCastingTimeChangePercent = pBattleAttr.GetCastingTimeModifier()
    sAttrData.fCoolTimeChangePercent = pBattleAttr.GetCoolingTimeModifier()
    sAttrData.fKeepTimeChangePercent = pBattleAttr.GetKeepingTimeModifier()
    sAttrData.fDotTimeChangeAbsolute = pBattleAttr.GetDOTTimeModifier()
    sAttrData.fRequiredEpChangePercent = pBattleAttr.GetRequiredEPModifier()
    sAttrData.fPhysicalReflection = pBattleAttr.m_fPhysicalReflection
    sAttrData.fEnergyReflection = pBattleAttr.m_fEnergyReflection
    sAttrData.wParalyzeToleranceRate = pBattleAttr.m_wParalyzeToleranceRate
    sAttrData.wTerrorToleranceRate = pBattleAttr.m_wTerrorToleranceRate
    sAttrData.wConfuseToleranceRate = pBattleAttr.m_wConfuseToleranceRate
    sAttrData.wStoneToleranceRate = pBattleAttr.m_wStoneToleranceRate
    sAttrData.wCandyToleranceRate = pBattleAttr.m_wCandyToleranceRate
    sAttrData.fParalyzeKeepTimeDown = pBattleAttr.m_fParalyzeKeepTimeDown
    sAttrData.fTerrorKeepTimeDown = pBattleAttr.m_fTerrorKeepTimeDown
    sAttrData.fConfuseKeepTimeDown = pBattleAttr.m_fConfuseKeepTimeDown
    sAttrData.fStoneKeepTimeDown = pBattleAttr.m_fStoneKeepTimeDown
    sAttrData.fCandyKeepTimeDown = pBattleAttr.m_fCandyKeepTimeDown
    sAttrData.fBleedingKeepTimeDown = pBattleAttr.m_fBleedingKeepTimeDown
    sAttrData.fPoisonKeepTimeDown = pBattleAttr.m_fPoisonKeepTimeDown
    sAttrData.fStomachacheKeepTimeDown = pBattleAttr.m_fStomachacheKeepTimeDown
    sAttrData.fCriticalBlockSuccessRate = pBattleAttr.m_fCriticalBlockSuccessRate
    sAttrData.dwLpRecoveryWhenHit = pBattleAttr.m_dwLpRecoveryWhenHit
    sAttrData.fLpRecoveryWhenHitInPercent = pBattleAttr.m_fLpRecoveryWhenHitInPercent
    sAttrData.dwEpRecoveryWhenHit = pBattleAttr.m_dwEpRecoveryWhenHit
    sAttrData.fEpRecoveryWhenHitInPercent = pBattleAttr.m_fEpRecoveryWhenHitInPercent
    sAttrData.wStomachacheDefence = pBattleAttr.m_wStomachacheDefence
    sAttrData.wPoisonDefence = pBattleAttr.m_wPoisonDefence
    sAttrData.wBleedDefence = pBattleAttr.m_wBleedDefence
    sAttrData.wBurnDefence = pBattleAttr.m_wBurnDefence
    sAttrData.fMindCurseImmunity = pBattleAttr.m_fMindCurseImmunity
    sAttrData.fBodyCurseImmunity = pBattleAttr.m_fBodyCurseImmunity
    sAttrData.fChangeCurseImmunity = pBattleAttr.m_fChangeCurseImmunity
    sAttrData.fSkillAnimationSpeedModifier = pBattleAttr.GetSkillAnimationSpeedModifier()
    sAttrData.fSkillAggroBonus = pBattleAttr.m_fSkillAggroBonus
    sAttrData.fSkillAggroBonusInPercent = pBattleAttr.m_fSkillAggroBonusInPercent
    sAttrData.fDirectHealPowerBonus = pBattleAttr.m_fDirectHealPowerBonus
    sAttrData.fDirectHealPowerBonusInPercent = pBattleAttr.m_fDirectHealPowerBonusInPercent
    sAttrData.fHotPowerBonus = pBattleAttr.m_fHotPowerBonus
    sAttrData.fHotPowerBonusInPercent = pBattleAttr.m_fHotPowerBonusInPercent
    sAttrData.fDotValueChangePercent = pBattleAttr.m_fDotValueChangePercent
    sAttrData.wGuardRate = pBattleAttr.m_wGuardRate
    sAttrData.fSkillDamageBlockModeSuccessRate = pBattleAttr.m_fSkillDamageBlockModeSuccessRate
    sAttrData.fCurseBlockModeSuccessRate = pBattleAttr.m_fCurseBlockModeSuccessRate
    sAttrData.fKnockdownBlockModeSuccessRate = pBattleAttr.m_fKnockdownBlockModeSuccessRate
    sAttrData.fHtbBlockModeSuccessRate = pBattleAttr.m_fHtbBlockModeSuccessRate
    sAttrData.fPhysicalArmorPenRate = pBattleAttr.m_fPhysicalArmorPenRate
    sAttrData.fEnergyArmorPenRate = pBattleAttr.m_fEnergyArmorPenRate
    sAttrData.fPhysicalCriticalDefenceRate = pBattleAttr.m_fPhysicalCriticalDefenceRate
    sAttrData.fEnergyCriticalDefenceRate = pBattleAttr.m_fEnergyCriticalDefenceRate

    sAttrData.fHonestOffense = pBattleAttr.m_fHonestOffense
    sAttrData.fHonestDefense = pBattleAttr.m_fHonestDefense

    sAttrData.fWildOffense = pBattleAttr.m_fWildOffense
    sAttrData.fWildDefense = pBattleAttr.m_fWildDefense

    sAttrData.fStrangeOffense = pBattleAttr.m_fStrangeOffense
    sAttrData.fStrangeDefense = pBattleAttr.m_fStrangeDefense

    sAttrData.fEleganceOffense = pBattleAttr.m_fEleganceOffense
    sAttrData.fEleganceDefense = pBattleAttr.m_fEleganceDefense

    sAttrData.fFunnyOffense = pBattleAttr.m_fFunnyOffense
    sAttrData.fFunnyDefense = pBattleAttr.m_fFunnyDefense


    if pSobObj.GetClassID() == SLCLASS_AVATAR:
        sAttrData.wRpRegen = pAvatarAttr.m_wRpRegen
        sAttrData.wRpDimimutionRate = pAvatarAttr.m_wRpDimimutionRate

        sAttrData.wApRegen = pAvatarAttr.m_wApRegen
        sAttrData.wApSitdownRegen = pAvatarAttr.m_wApSitdownRegen
        sAttrData.wApDegen = pAvatarAttr.m_wApDegen

        sAttrData.dwWeightLimit = pAvatarAttr.m_dwWeightLimit
        sAttrData.fItemUpgradeBonusRate = pAvatarAttr.m_fItemUpgradeBonusRate
        sAttrData.byExpBooster = pAvatarAttr.m_byExpBooster
        sAttrData.byQuestDropRate = pAvatarAttr.m_byQuestDropRate

    # Apply data.
    CNtlAvatar.UpdateAvatarAttribute(byAttributeTotalCount, pData, sAttrData)

    pBattleAttr.m_Str = sAttrData.Str
    pBattleAttr.m_Con = sAttrData.Con
    pBattleAttr.m_Foc = sAttrData.Foc
    pBattleAttr.m_Dex = sAttrData.Dex
    pBattleAttr.m_Sol = sAttrData.Sol
    pBattleAttr.m_Eng = sAttrData.Eng

    pBattleAttr.SetMaxLp(sAttrData.MaxLp)
    pBattleAttr.SetMaxEp(sAttrData.wMaxEP)
    pBattleAttr.SetMaxAp(sAttrData.MaxAp)
    pBattleAttr.SetMaxRp(sAttrData.wMaxRP)

    pBattleAttr.m_wLpRegen = sAttrData.wLpRegen
    pBattleAttr.m_wLpSitdownRegen = sAttrData.wLpSitdownRegen
    pBattleAttr.m_wLpBattleRegen = sAttrData.wLpBattleRegen
    pBattleAttr.m_wEpRegen = sAttrData.wEpRegen
    pBattleAttr.m_wEpSitdownRegen = sAttrData.wEpSitdownRegen
    pBattleAttr.m_wEpBattleRegen = sAttrData.wEpBattleRegen

    pBattleAttr.m_wPhysicalOffence = sAttrData.wPhysicalOffence
    pBattleAttr.m_wPhysicalDefence = sAttrData.wPhysicalDefence
    pBattleAttr.m_wEnergyOffence = sAttrData.wEnergyOffence
    pBattleAttr.m_wEnergyDefence = sAttrData.wEnergyDefence
    pBattleAttr.m_wAttackRate = sAttrData.wAttackRate
    pBattleAttr.m_wDodgeRate = sAttrData.wDodgeRate
    pBattleAttr.m_wBlockRate = sAttrData.wBlockRate
    pBattleAttr.m_wBlockDamageRate = sAttrData.wBlockDamageRate
    pBattleAttr.m_wCurseSuccessRate = sAttrData.wCurseSuccessRate
    pBattleAttr.m_wCurseToleranceRate = sAttrData.wCurseToleranceRate
    pBattleAttr.m_wPhysicalCriticalRate = sAttrData.wPhysicalCriticalRate
    pBattleAttr.m_wEnergyCriticalRate = sAttrData.wEnergyCriticalRate
    pBattleAttr.m_fPhysicalCriticalDamageRate = sAttrData.fPhysicalCriticalDamageRate
    pBattleAttr.m_fEnergyCriticalDamageRate = sAttrData.fEnergyCriticalDamageRate

    pBattleAttr.SetRunSpeed(sAttrData.fRunSpeed)
    pBattleAttr.SetFlySpeed(sAttrData.fFlySpeed)
    pBattleAttr.SetFlyDashSpeed(sAttrData.fFlyDashSpeed)
    pBattleAttr.SetFlyAccelSpeed(sAttrData.fFlyAccelSpeed)
    pBattleAttr.SetAttackRange(sAttrData.fAttackRange)
    pBattleAttr.SetCastingTimeModifier(sAttrData.fCastingTimeChangePercent)
    pBattleAttr.SetCoolingTimeModifier(sAttrData.fCoolTimeChangePercent)
    pBattleAttr.SetKeepingTimeModifier(sAttrData.fKeepTimeChangePercent)
    pBattleAttr.SetDOTValueModifier(sAttrData.fDotValueChangePercent)
    pBattleAttr.SetDOTTimeModifier(sAttrData.fDotTimeChangeAbsolute)
    pBattleAttr.SetRequiredEPModifier(sAttrData.fRequiredEpChangePercent)

    if sAttrData.wAttackSpeedRate > 0:
        pBattleAttr.SetAttackAnimSpeed((RwReal)1000 / sAttrData.wAttackSpeedRate)

    pBattleAttr.m_wAttackSpeedRate = sAttrData.wAttackSpeedRate

    pBattleAttr.m_fPhysicalReflection = sAttrData.fPhysicalReflection
    pBattleAttr.m_fEnergyReflection = sAttrData.fEnergyReflection
    pBattleAttr.m_wParalyzeToleranceRate = sAttrData.wParalyzeToleranceRate
    pBattleAttr.m_wTerrorToleranceRate = sAttrData.wTerrorToleranceRate
    pBattleAttr.m_wConfuseToleranceRate = sAttrData.wConfuseToleranceRate
    pBattleAttr.m_wStoneToleranceRate = sAttrData.wStoneToleranceRate
    pBattleAttr.m_wCandyToleranceRate = sAttrData.wCandyToleranceRate
    pBattleAttr.m_fParalyzeKeepTimeDown = sAttrData.fParalyzeKeepTimeDown
    pBattleAttr.m_fTerrorKeepTimeDown = sAttrData.fTerrorKeepTimeDown
    pBattleAttr.m_fConfuseKeepTimeDown = sAttrData.fConfuseKeepTimeDown
    pBattleAttr.m_fStoneKeepTimeDown = sAttrData.fStoneKeepTimeDown
    pBattleAttr.m_fCandyKeepTimeDown = sAttrData.fCandyKeepTimeDown
    pBattleAttr.m_fBleedingKeepTimeDown = sAttrData.fBleedingKeepTimeDown
    pBattleAttr.m_fPoisonKeepTimeDown = sAttrData.fPoisonKeepTimeDown
    pBattleAttr.m_fStomachacheKeepTimeDown = sAttrData.fStomachacheKeepTimeDown
    pBattleAttr.m_fCriticalBlockSuccessRate = sAttrData.fCriticalBlockSuccessRate
    pBattleAttr.m_dwLpRecoveryWhenHit = sAttrData.dwLpRecoveryWhenHit
    pBattleAttr.m_fLpRecoveryWhenHitInPercent = sAttrData.fLpRecoveryWhenHitInPercent
    pBattleAttr.m_dwEpRecoveryWhenHit = sAttrData.dwEpRecoveryWhenHit
    pBattleAttr.m_fEpRecoveryWhenHitInPercent = sAttrData.fEpRecoveryWhenHitInPercent
    pBattleAttr.m_wStomachacheDefence = sAttrData.wStomachacheDefence
    pBattleAttr.m_wPoisonDefence = sAttrData.wPoisonDefence
    pBattleAttr.m_wBleedDefence = sAttrData.wBleedDefence
    pBattleAttr.m_wBurnDefence = sAttrData.wBurnDefence
    pBattleAttr.m_fMindCurseImmunity = sAttrData.fMindCurseImmunity
    pBattleAttr.m_fBodyCurseImmunity = sAttrData.fBodyCurseImmunity
    pBattleAttr.m_fChangeCurseImmunity = sAttrData.fChangeCurseImmunity
    pBattleAttr.SetSkillAnimationSpeedModifier(sAttrData.fSkillAnimationSpeedModifier)
    pBattleAttr.m_fSkillAggroBonus = sAttrData.fSkillAggroBonus
    pBattleAttr.m_fSkillAggroBonusInPercent = sAttrData.fSkillAggroBonusInPercent
    pBattleAttr.m_fDirectHealPowerBonus = sAttrData.fDirectHealPowerBonus
    pBattleAttr.m_fDirectHealPowerBonusInPercent = sAttrData.fDirectHealPowerBonusInPercent
    pBattleAttr.m_fHotPowerBonus = sAttrData.fHotPowerBonus
    pBattleAttr.m_fHotPowerBonusInPercent = sAttrData.fHotPowerBonusInPercent
    pBattleAttr.m_fDotValueChangePercent = sAttrData.fDotValueChangePercent
    pBattleAttr.m_wGuardRate = sAttrData.wGuardRate
    pBattleAttr.m_fSkillDamageBlockModeSuccessRate = sAttrData.fSkillDamageBlockModeSuccessRate
    pBattleAttr.m_fCurseBlockModeSuccessRate = sAttrData.fCurseBlockModeSuccessRate
    pBattleAttr.m_fKnockdownBlockModeSuccessRate = sAttrData.fKnockdownBlockModeSuccessRate
    pBattleAttr.m_fHtbBlockModeSuccessRate = sAttrData.fHtbBlockModeSuccessRate
    pBattleAttr.m_fPhysicalArmorPenRate = sAttrData.fPhysicalArmorPenRate
    pBattleAttr.m_fEnergyArmorPenRate = sAttrData.fEnergyArmorPenRate
    pBattleAttr.m_fPhysicalCriticalDefenceRate = sAttrData.fPhysicalCriticalDefenceRate
    pBattleAttr.m_fEnergyCriticalDefenceRate = sAttrData.fEnergyCriticalDefenceRate

    pBattleAttr.m_fHonestOffense = sAttrData.fHonestOffense
    pBattleAttr.m_fHonestDefense = sAttrData.fHonestDefense

    pBattleAttr.m_fWildOffense = sAttrData.fWildOffense
    pBattleAttr.m_fWildDefense = sAttrData.fWildDefense

    pBattleAttr.m_fStrangeOffense = sAttrData.fStrangeOffense
    pBattleAttr.m_fStrangeDefense = sAttrData.fStrangeDefense

    pBattleAttr.m_fEleganceOffense = sAttrData.fEleganceOffense
    pBattleAttr.m_fEleganceDefense = sAttrData.fEleganceDefense

    pBattleAttr.m_fFunnyOffense = sAttrData.fFunnyOffense
    pBattleAttr.m_fFunnyDefense = sAttrData.fFunnyDefense

    if pSobObj.GetClassID() == SLCLASS_AVATAR:
        pAvatarAttr.m_wRpRegen = sAttrData.wRpRegen
        pAvatarAttr.m_wRpDimimutionRate = sAttrData.wRpDimimutionRate

        pAvatarAttr.m_wApRegen = sAttrData.wApRegen
        pAvatarAttr.m_wApSitdownRegen = sAttrData.wApSitdownRegen
        pAvatarAttr.m_wApDegen = sAttrData.wApDegen

        pAvatarAttr.m_dwWeightLimit = sAttrData.dwWeightLimit
        pAvatarAttr.m_fItemUpgradeBonusRate = sAttrData.fItemUpgradeBonusRate
        pAvatarAttr.m_byExpBooster = sAttrData.byExpBooster
        pAvatarAttr.m_byQuestDropRate = sAttrData.byQuestDropRate

        #----------------------------------------------------------------------------

        CNtlSLEventGenerator.SobUpdate( pAvatar.GetSerialID(), EVENT_AIUT_ATTR, 0)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# heading

def Logic_CharacterHeading(pActor, uiTargetSeriaIId) -> None:
    if not pActor:
        return

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(uiTargetSeriaIId))
    if pTargetActor:
        vPos = pActor.GetPosition()
        vTargetPos = pTargetActor.GetPosition()

        vDir: "RwV3d" = None
        RwV3dSubMacro(vDir, vTargetPos, vPos)
        pActor.SetDirection(vDir)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# speed

def Logic_SetSpeed(pActor, fWalkSpeed, fRunSpeed) -> None:
    if not pActor:
        return

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        pMoveableAttr.SetWalkSpeed(fWalkSpeed)
        pMoveableAttr.SetRunSpeed(fRunSpeed)


def Logic_GetDefaultFrontWalkSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetDefaultWalkSpeed()

    return NTL_DEFAULT_MOVEMENT_SPEED

def Logic_GetFrontWalkSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetWalkSpeed()

    return NTL_DEFAULT_MOVEMENT_SPEED

def Logic_GetDefaultFrontRunSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetDefaultRunSpeed()

    return NTL_DEFAULT_MOVEMENT_SPEED

def Logic_GetFrontRunSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetRunSpeed()

    return NTL_DEFAULT_MOVEMENT_SPEED

def Logic_GetDefaultBackSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED

    return Logic_GetDefaultFrontRunSpeed(pActor)*NTL_BACKWARD_MOVEMENT_SPEED_RATE

def Logic_GetBackSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DEFAULT_MOVEMENT_SPEED_B

    return Logic_GetFrontRunSpeed(pActor)*NTL_BACKWARD_MOVEMENT_SPEED_RATE

def Logic_GetTurningSpeed(pActor) -> "RwReal":
    return 60.


def Logic_IsActorWalkMove(pActor, byMoveForm) -> "RwBool":
    if not pActor:
        return False

    uiClassId = pActor.GetClassID()
    if uiClassId == SLCLASS_MONSTER:
        if byMoveForm != NTL_MOVE_FLAG_RUN:
            return True
    elif uiClassId == SLCLASS_NPC:
        if byMoveForm != NTL_MOVE_FLAG_RUN:
            return True

    return False

def Logic_SetAttackAnimSpeed(pActor, fAnimSpeed) -> None:
    if not pActor:
        return

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        pMoveableAttr.SetAttackAnimSpeed(fAnimSpeed)

def Logic_GetAttackAnimSpeed(pActor) -> "RwReal":
    if not pActor:
        return 1.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetAttackAnimSpeed()

    return 1.0

def Logic_GetSkillAnimSpeed(pActor, pSkillTblData) -> "RwReal":
    if not pActor:
        return 1.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetSkillAnimationSpeedModifier() / 100.

    return 1.0

def Logic_GetRunAnimSpeed(pActor) -> "RwReal":
    if not pActor:
        return 1.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = pActor.GetSobAttr()
        return pMoveableAttr.GetRunAnimSpeed()

    return 1.0

def Logic_GetFrontFlySpeed(pActor) -> "RwReal":
    if not pActor:
        return 8.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetFlySpeed()

    return 8.0

def Logic_GetFlyDashSpeed(pActor) -> "RwReal":
    if not pActor:
        return 8.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetFlyDashSpeed()

    return 8.0

def Logic_GetFlyAccelSpeed(pActor) -> "RwReal":
    if not pActor:
        return 8.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())
        return pMoveableAttr.GetFlyAccelSpeed()

    return 8.0

def Logic_GetDashSpeed(pActor) -> "RwReal":
    if not pActor:
        return NTL_DASH_SPEED

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())

        fDefault = NTL_DEFAULT_MOVEMENT_SPEED

        if pMoveableAttr.GetDefaultRunSpeed() > 0.0:
            fDefault = pMoveableAttr.GetDefaultRunSpeed()

        return Dbo_GetDashSpeed(fDefault, pMoveableAttr.GetRunSpeed())

    return NTL_DASH_SPEED

def Logic_GetDashAnimSpeed(pActor) -> "RwReal":
    fSpeed = Logic_GetDashSpeed(pActor)

    return 1000. / fSpeed

def Logic_GetMaxDashDistanceForward(pActor) -> "float":
    if not pActor:
        return 0.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())

        fDefault = NTL_DEFAULT_MOVEMENT_SPEED

        if pMoveableAttr.GetDefaultRunSpeed() > 0.0:
            fDefault = pMoveableAttr.GetDefaultRunSpeed()

        return Dbo_GetMaxDashDistanceForward(fDefault, pMoveableAttr.GetRunSpeed())

    return NTL_DASH_DISTANCE_F

def Logic_GetMaxDashDistanceBackLeftRight(pActor) -> "float":
    if not pActor:
        return 0.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pMoveableAttr = CNtlSobMoveableAttr(pActor.GetSobAttr())

        fDefault = NTL_DEFAULT_MOVEMENT_SPEED

        if pMoveableAttr.GetDefaultRunSpeed() > 0.0:
            fDefault = pMoveableAttr.GetDefaultRunSpeed()

        return Dbo_GetMaxDashDistanceBackwardLeftRight(fDefault, pMoveableAttr.GetRunSpeed())

    return NTL_DASH_DISTANCE_B

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# player 占쏙옙占쏙옙

def Logic_GetPlayerRace(pActor) -> "RwUInt8":
    if not pActor:
        return RACE_UNKNOWN

    byRace = RACE_UNKNOWN
    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSocialAttr = CNtlSobSocialAttr(pActor.GetSobAttr())
        if pSocialAttr:
            byRace = pSocialAttr.GetRace()

    return byRace

def Logic_GetPlayerClass(pActor) -> "RwUInt8":
    if not pActor:
        return PC_CLASS_UNKNOWN

    byClass = PC_CLASS_UNKNOWN

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSocialAttr = CNtlSobSocialAttr(pActor.GetSobAttr())
        byClass = pSocialAttr.GetClass()

    return byClass

def Logic_GetPlayerGender(pActor) -> "RwUInt8":
    if not pActor:
        return GENDER_UNKNOWN

    byGender = GENDER_UNKNOWN

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSocialAttr = CNtlSobSocialAttr(pActor.GetSobAttr())
        byGender = pSocialAttr.GetGender()

    return byGender

def Logic_SetReputation(pActor, uiReputation) -> None:
    if not pActor:
        return

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSocialAttr = CNtlSobSocialAttr(pActor.GetSobAttr())
        pSocialAttr.SetReputation(uiReputation)
        CNtlSLEventGenerator.SobUpdate(pActor.GetSerialID(), EVENT_AIUT_ATTR, 0 )

def Logic_GetReputation(pActor) -> "RwUInt32":
    if not pActor:
        return 0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_SOCIAL:
        pSocialAttr = CNtlSobSocialAttr(pActor.GetSobAttr())
        return pSocialAttr.GetReputation()

    return 0

def Logic_ConverClasstoRace(byClass) -> "RwUInt8":
    # 클占쏙옙占쏙옙占쏙옙 占쏘떤 占쏙옙占쏙옙占쏙옙 占쏙옙占싹댐옙占쏙옙 占싯아븝옙占쏙옙
    match byClass:
        case PC_CLASS_HUMAN_FIGHTER:
            case PC_CLASS_HUMAN_MYSTIC:
                case PC_CLASS_HUMAN_ENGINEER:
                    case PC_CLASS_STREET_FIGHTER:
                        case PC_CLASS_SWORD_MASTER:
                            case PC_CLASS_CRANE_ROSHI:
                                case PC_CLASS_TURTLE_ROSHI:
                                    case PC_CLASS_GUN_MANIA:
                                        case PC_CLASS_MECH_MANIA:
                                            return RACE_HUMAN
        case PC_CLASS_NAMEK_FIGHTER:
            case PC_CLASS_NAMEK_MYSTIC:
                case PC_CLASS_DARK_WARRIOR:
                    case PC_CLASS_SHADOW_KNIGHT:
                        case PC_CLASS_DENDEN_HEALER:
                            case PC_CLASS_POCO_SUMMONER:
                                return RACE_NAMEK
        case PC_CLASS_MIGHTY_MAJIN:
            case PC_CLASS_WONDER_MAJIN:
                case PC_CLASS_GRAND_MA:
                    case PC_CLASS_ULTI_MA:
                        case PC_CLASS_PLAS_MA:
                            case PC_CLASS_KAR_MA:
                                return RACE_MAJIN

    NTL_ASSERTFAIL("Logic_ConverClasstoRace, Invalid class : " << byClass)
    return RACE_UNKNOWN

def Logic_IsChild(pActor) -> "RwBool":
    if not pActor:
        return False

    pSocialAttr = pActor.GetSobAttr()
    return not pSocialAttr.IsAdult()

def Logic_IsFirstClass(pPlayer) -> "RwBool":
    if not pPlayer:
        return False

    pPlayerAttr = CNtlSobPlayerAttr( pPlayer.GetSobAttr() )
    pPCData = pPlayerAttr.GetPcTbl()

    match pPCData.byClass:
        case PC_CLASS_HUMAN_FIGHTER:
            case PC_CLASS_HUMAN_MYSTIC:
                case PC_CLASS_HUMAN_ENGINEER:
                    case PC_CLASS_NAMEK_FIGHTER:
                        case PC_CLASS_NAMEK_MYSTIC:
                            case PC_CLASS_MIGHTY_MAJIN:
                                case PC_CLASS_WONDER_MAJIN:
                                    return True
        case PC_CLASS_STREET_FIGHTER:
            case PC_CLASS_SWORD_MASTER:
                case PC_CLASS_CRANE_ROSHI:
                    case PC_CLASS_TURTLE_ROSHI:
                        case PC_CLASS_GUN_MANIA:
                            case PC_CLASS_MECH_MANIA:
                                case PC_CLASS_DARK_WARRIOR:
                                    case PC_CLASS_SHADOW_KNIGHT:
                                        case PC_CLASS_DENDEN_HEALER:
                                            case PC_CLASS_POCO_SUMMONER:
                                                case PC_CLASS_GRAND_MA:
                                                    case PC_CLASS_ULTI_MA:
                                                        case PC_CLASS_PLAS_MA:
                                                            case PC_CLASS_KAR_MA:
                                                                return False

    NTL_ASSERTFAIL( "Logic_IsFirstClass : PC Class is wrong " << pPCData.byClass )
    return False

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# attack range

def Logic_GetRadius(pActor) -> "RwReal":
    if not pActor:
        return 0.

    fWidth = pActor.GetSobProxy().GetPLEntityWidth()
    fDepth = pActor.GetSobProxy().GetPLEntityDepth()

    return (fWidth + fDepth) / 4.0

def Logic_GetAttackRange(pActor, hTargetSerial) -> "RwReal":
    fAttackRange = 3.0

    if not pActor:
        return fAttackRange

    bNamekTransform = Logic_IsTransformGreatNamek(pActor)
    if bNamekTransform:
        fAttackRange = DBO_GREAT_NAMEK_ATTACK_RANGE
    else:
        if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
            pSobBattleAttr = CNtlSobBattleAttr(pActor.GetSobAttr())
            fAttackRange = pSobBattleAttr.GetAttackRange()

    # We already add fAttack_Range_Bonus to player attack-range so it is not required to do this.

    # RwUInt32 uiClassId = pActor->GetClassID();
    # if(uiClassId == SLCLASS_PLAYER)
    # {
    # CNtlSobPlayer *pSobPlayer = reinterpret_cast<CNtlSobPlayer*>( pActor );
    # CNtlInventoryBase *pInventory = pSobPlayer->GetEquipInventory();
    # RwUInt32 uiTblId = pInventory->GetEquipTableId(EQUIP_SLOT_TYPE_HAND);
    # if(uiTblId != INVALID_TBLIDX)
    # {
    # CItemTable *pItemTbl = API_GetTableContainer()->GetItemTable();
    # sITEM_TBLDAT *pItemTblData = reinterpret_cast<sITEM_TBLDAT*>( pItemTbl->FindData(uiTblId) );
    #
    # if( !pItemTblData )
    # {
    # DBO_FAIL( "ItemTbl Must be Present!" );
    # return fAttackRange;
    # }
    #
    # fAttackRange += pItemTblData->fAttack_Range_Bonus;
    # }
    # }
    # else if(uiClassId == SLCLASS_AVATAR)
    # {
    # CNtlSobAvatar *pSobAvatar = reinterpret_cast<CNtlSobAvatar*>( pActor );
    # CNtlInventory *pInventory = pSobAvatar->GetInventory();
    # SERIAL_HANDLE hItem = pInventory->GetEquipItem(EQUIP_SLOT_TYPE_HAND);
    # if(hItem != INVALID_SERIAL_ID)
    # {
    # CNtlSobItem *pSobItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject(hItem) );
    # CNtlSobItemAttr *pSobItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pSobItem->GetSobAttr() );
    # sITEM_TBLDAT *pItemTblData = pSobItemAttr->GetItemTbl();
    #
    # if( !pItemTblData )
    # {
    # DBO_FAIL( "ItemTbl Must be Present!" );
    # return fAttackRange;
    # }
    #
    # fAttackRange += pItemTblData->fAttack_Range_Bonus;
    # }
    # }

    pSobTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hTargetSerial) )
    if pSobTarActor:
        fAttackRange += Logic_GetRadius(pSobTarActor)

    return fAttackRange




#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# sob community range

def Logic_GetCommunityRange(pActor) -> "RwReal":
    if not pActor:
        return 2.0

    if pActor.GetClassID() == SLCLASS_NPC:
        if Logic_IsBus(pActor):
            return NTL_MAX_BUS_DISTANCE
        else:
            return NTL_MAX_MERCHANT_DISTANCE
    elif pActor.GetClassID() == SLCLASS_WORLD_ITEM:
        return NTL_WORLD_ITEM_PICK_RANGE
    elif pActor.GetClassID() == SLCLASS_TRIGGER_OBJECT:
        pTriggerAttr = CNtlSobTriggerObjectAttr( pActor.GetSobAttr() )
        fWidth = pActor.GetSobProxy().GetPLEntityWidth()
        fDepth = pActor.GetSobProxy().GetPLEntityDepth()

        fDistance = (fWidth + fDepth) / 4.0

        pObjTblData = pTriggerAttr.GetTriggerObjectTbl()
        if pObjTblData:
            return fDistance + (INVALID_BYTE == pObjTblData.byBoundaryDistance ? 0 : pObjTblData.byBoundaryDistance)
        else:
            return fDistance + NTL_TRIGGER_COMMUNITY_IN_RANGE
    elif pActor.GetClassID() == SLCLASS_DYNAMIC_OBJECT:
        pDynamicAttr = CNtlSobDynamicObjectAttr( pActor.GetSobAttr() )
        fWidth = pActor.GetSobProxy().GetPLEntityWidth()
        fDepth = pActor.GetSobProxy().GetPLEntityDepth()

        fDistance = (fWidth + fDepth) / 4.0

        pDynamicOTbldata = pDynamicAttr.GetDynamicObjectTbl()
        if pDynamicAttr:
            return fDistance + (INVALID_BYTE == pDynamicOTbldata.byBoundaryDistance ? 0 : pDynamicOTbldata.byBoundaryDistance)
        else:
            return fDistance + NTL_DYNAMIC_COMMUNITY_IN_RANGE

    return 2.0

def Logic_GetCommunityOutRange(pActor) -> "RwReal":
    if not pActor:
        return 2.0

    if pActor.GetClassID() == SLCLASS_NPC:
        return NTL_NPC_COMMUNITY_OUT_RANGE
    elif pActor.GetClassID() == SLCLASS_WORLD_ITEM:
        return NTL_WORLD_ITEM_PICK_RANGE
    elif pActor.GetClassID() == SLCLASS_TRIGGER_OBJECT:
        fWidth = pActor.GetSobProxy().GetPLEntityWidth()
        fDepth = pActor.GetSobProxy().GetPLEntityDepth()

        return NTL_TRIGGER_COMMUNITY_OUT_RANGE + (fWidth + fDepth) * 0.5

    return 2.0

def Logic_BeginActorCommunity(pActor, pTarActor) -> None:
    if not pActor:
        return

    uiTarClassId = pTarActor.GetClassID()

    if uiTarClassId == SLCLASS_NPC:
        CNtlSLEventGenerator.SobNpcCommunity(pTarActor.GetSerialID(), True, Logic_GetNPCTriggerId(pTarActor), eEVENT_GEN_TYPE_CLICK_NPC)
    elif uiTarClassId == SLCLASS_WORLD_ITEM:
        CNtlSLEventGenerator.SobPickWorldItem(pTarActor.GetSerialID())
    elif uiTarClassId == SLCLASS_TRIGGER_OBJECT:
        CNtlSLEventGenerator.SobTriggerObjCommunity(pTarActor.GetSerialID(), True, Logic_GetTriggerObjectId(pTarActor), eEVENT_GEN_TYPE_CLICK_OBJECT)
    elif uiTarClassId == SLCLASS_DYNAMIC_OBJECT:
        CNtlSLEventGenerator.SobDynamicObjCommunity(pTarActor.GetSerialID(), True )
    elif uiTarClassId == SLCLASS_PLAYER:
        if FSMUtil_IsPrivateShopping(pTarActor.GetCurrentState()):
            pBeData = CNtlBeCharData( pTarActor.GetBehaviorData() )
            pCtrlStuff = pBeData.GetCtrlStuff()
            CNtlSLEventGenerator.SobPrivateShopCommunity(pTarActor.GetSerialID(), pCtrlStuff.uExtra.sPrivateShop.bShopOwnerEmpty, pCtrlStuff.uExtra.sPrivateShop.byShopState)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# skill use range

def Logic_GetSkillUseRange(pSkillTblData) -> "RwReal":
    if not pSkillTblData:
        return 0.

    fSkillUseRange = pSkillTblData.fUse_Range_Max
    if pSkillTblData.bDash_Able:
        fSkillUseRange += NTL_MAX_DASH_DISTANCE_FOR_SKILL

    return fSkillUseRange

def Logic_IsMasterSkill(hSkillSerial) -> "RwBool":
    pSobSkill = CNtlSobSkill( GetNtlSobManager().GetSobObject(hSkillSerial) )
    if pSobSkill == None:
        return False

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    if pSobSkillAttr == None:
        return False

    return pSobSkillAttr.IsMasterSkill()


def Logic_GetSkillApplyRange(pActor, uiSkillTblidx) -> "RwReal":
    # �ƹ�Ÿ�� ��� ����
    if not pActor or pActor.GetClassID() != SLCLASS_AVATAR:
        return 0.0

    pAvatar = pActor
    pSobSkill = pAvatar.GetSkillContainer().GetSkillFromTableId(uiSkillTblidx)
    if not pSobSkill:
        return 0.0

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    if pSobSkillAttr == None:
        return 0.0

    return pSobSkillAttr.GetSkillTbl().byApply_Area_Size_1

def Logic_GetCurrentCastingTime(pActor) -> "RwReal":
    if not pActor:
        return 0.

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    return pSkillStuff.fCurrCastingTime

def Logic_GetMaxCastingTime(pActor) -> "RwReal":
    if not pActor:
        return 0.

    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    return pSkillStuff.fMaxCastingTime

def Logic_SetSkillReqFlag(bFlag) -> None:
    CNtlSobSkillIcon.m_bUseReq = bFlag
    if not bFlag:
        CNtlSobSkillIcon.m_fUseResTimeOut = 0.0

def Logic_UpdateSkillResTimeOut(fElapsed) -> None:
    if CNtlSobSkillIcon.m_bUseReq:
        CNtlSobSkillIcon.m_fUseResTimeOut += fElapsed
        if CNtlSobSkillIcon.m_fUseResTimeOut >= 5.0:
            Logic_SetSkillReqFlag(False)

def Logic_GetRange(vPos, vTargetPos) -> "float":
    vDist: "RwV3d" = None
    RwV3dSubMacro(vDist, vPos, vTargetPos)
    return RwV3dLength(vDist)

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Active, HTB Skill Time Notifier

def Logic_GetCastingTimeFactor(pActor) -> "RwReal":
    if not pActor:
        return 1.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return 1.0 + pBattleAttr.GetCastingTimeModifier() * 0.01

    return 1.0

def Logic_GetCoolingTimeFactor(pActor) -> "RwReal":
    if not pActor:
        return 1.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return 1.0 + pBattleAttr.GetCoolingTimeModifier() * 0.01

    return 1.0

def Logic_GetKeepingTimeFactor(pActor) -> "RwReal":
    if not pActor:
        return 1.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return 1.0 + pBattleAttr.GetKeepingTimeModifier() * 0.01

    return 1.0

def Logic_GetDOTValueFactor(pActor) -> "RwReal":
    if not pActor:
        return 1.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return 1.0 + pBattleAttr.GetDOTValueModifier() * 0.01

    return 1.0

def Logic_GetDOTTimeFactor(pActor) -> "RwReal":
    if not pActor:
        return 0.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return pBattleAttr.GetDOTTimeModifier()

    return 0.0

def Logic_GetRequiredEPFactor(pActor) -> "RwReal":
    if not pActor:
        return 1.

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE:
        pBattleAttr = CNtlSobBattleAttr( pActor.GetSobAttr() )
        return 1.0 + pBattleAttr.GetRequiredEPModifier() * 0.01

    return 1.0



#RwReal Logic_GetCastingTimeModifier( CNtlSobActor* pActor )
#{
#	if( !pActor )
#		return 0.f;
#
#	if( pActor->GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE )
#	{
#		CNtlSobBattleAttr* pBattleAttr = reinterpret_cast<CNtlSobBattleAttr*>( pActor->GetSobAttr() );
#		return pBattleAttr->GetCastingTimeModifier();
#	}
#
#	return 0.0f;
#}
#
#RwReal Logic_GetCoolingTimeModifier( CNtlSobActor* pActor )
#{
#	if( !pActor )
#		return 0.f;
#
#	if( pActor->GetActorFlags() & SLFLAG_ACTOR_HAVE_BATTLE )
#	{
#		CNtlSobBattleAttr* pBattleAttr = reinterpret_cast<CNtlSobBattleAttr*>( pActor->GetSobAttr() );
#		return pBattleAttr->GetCoolingTimeModifier();
#	}
#
#	return 0.0f;
#}

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# actor占쏙옙 占쏙옙占쏙옙 占쏙옙 mode

# actor占쏙옙 community actor占싸곤옙?(npc, trigger object, world item)
def Logic_IsCommunityActor(pActor) -> "RwBool":
    if not pActor:
        return False

    if pActor.GetFlags() & SLFLAG_TARGET_NEAR_APPROACH:
        return True
        # to do

        # if (pActor->GetClassID() != SLCLASS_NPC)
        # return TRUE;

        # v1 = a1[20];
        # if (v1)
        # return *(_DWORD *)(v1 + 308) == 0;

    return False

def Logic_IsGambleActor(pActor) -> "RwBool":
    if not pActor:
        return False

    if pActor.GetClassID() != SLCLASS_NPC:
        return False

    pNpcAttr = CNtlSobNpcAttr(pActor.GetSobAttr())

    if pNpcAttr == None:
        return False

    pTableData = pNpcAttr.GetNpcTbl()

    if pTableData == None:
        return False

    if pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_GAMBLE_MERCHANT:
        return True

    return False

# operation trigger actor 占싸곤옙?
def Logic_IsOperationTriggerActor(pActor) -> "RwBool":
    if not pActor:
        return False

    if pActor.GetFlags() & SLFLAG_TARGET_TRIGGER_OPERATION:
        return True

    return False

def Logic_GetDirectIdTriggerActor(pActor) -> "RwUInt32":
    if not pActor:
        return INVALID_TBLIDX

    pTriggerObject = CNtlSobTriggerObject(pActor)
    pTriggerObjectAttr = CNtlSobTriggerObjectAttr(pTriggerObject.GetSobAttr())
    pObjTblData = pTriggerObjectAttr.GetTriggerObjectTbl()

    return pObjTblData.objectDirectionIndex

# actor占쏙옙 state id占쏙옙 占싼곤옙占쌔댐옙.
def Logic_GetActorStateId(pActor) -> "RwUInt32":
    if not pActor:
        return NTL_FSMSID_INVALID

    pFSMLayer = pActor.GetFSMLayer()
    if pFSMLayer == None:
        return NTL_FSMSID_INVALID

    pStateBase = pFSMLayer.GetCurrentState()
    if not pStateBase:
        return NTL_FSMSID_INVALID


    return pStateBase.GetStateId()


def Logic_GetActorStateFlags(pActor) -> "RwUInt32":
    if not pActor:
        return NTL_FSMSID_INVALID

    pFSMLayer = pActor.GetFSMLayer()
    if pFSMLayer == None:
        return NTL_FSMSID_INVALID

    pStateBase = pFSMLayer.GetCurrentState()
    if not pStateBase:
        return NTL_FSMSID_INVALID


    return pStateBase.GetFlags()

# actor占쏙옙 target 占싹곤옙 占쌍댐옙 serial id
def Logic_GetActorTargetSerialId(pActor) -> "SERIAL_HANDLE":
    if not pActor:
        return INVALID_SERIAL_ID

    uiClassId = pActor.GetClassID()
    if uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER:
        pBeData = CNtlBeCharData( pActor.GetBehaviorData() )
        pCtrlStuff = pBeData.GetCtrlStuff()
        return pCtrlStuff.hTargetSerialId
    else:
        return INVALID_SERIAL_ID

def Logic_GetSkillActionTargetSerialId(pActor) -> "SERIAL_HANDLE":
    if not pActor:
        return INVALID_SERIAL_ID

    # The skill action packet carries the target, the control target of another client's
    # player is only set when the skill has a casting time and monsters have none at all.
    uiClassId = pActor.GetClassID()
    if uiClassId < SLCLASS_AVATAR or uiClassId > SLCLASS_PET:
        return Logic_GetActorTargetSerialId(pActor)

    pBeData = CNtlBeCharData( pActor.GetBehaviorData() )
    if pBeData:
        pSkillStuff = pBeData.GetSkillStuff()
        if pSkillStuff.hTargetSerialId != INVALID_SERIAL_ID and pSkillStuff.hTargetSerialId != pActor.GetSerialID():
            return pSkillStuff.hTargetSerialId

    return Logic_GetActorTargetSerialId(pActor)


# actor 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占싸곤옙?
def Logic_IsActorBattleMode(pActor) -> "RwBool":
    if not pActor:
        return False

    uiActorState = Logic_GetActorStateId(pActor)

    if uiActorState == NTL_FSMSID_FIGHTING or uiActorState == NTL_FSMSID_FIGHTING_SHRINK or uiActorState == NTL_FSMSID_FIGHTING_POSE or uiActorState == NTL_FSMSID_HURT or uiActorState == NTL_FSMSID_KNOCKDOWN or uiActorState == NTL_FSMSID_SLIDING or uiActorState == NTL_FSMSID_STUN or uiActorState == NTL_FSMSID_SLEEP or uiActorState == NTL_FSMSID_PARALYZE or uiActorState == NTL_FSMSID_SKILL_FOLLOW or uiActorState == NTL_FSMSID_SKILL_READY or uiActorState == NTL_FSMSID_SKILL_CASTING or uiActorState == NTL_FSMSID_SKILL_ACTION:
        return True

    return False

def Logic_CanSkillUse(pActor) -> "RwBool":
    if not pActor:
        return False

    if not (pActor.GetFlags() & SLFLAG_CAN_SKILLUSE):
        return False

    pFSMLayer = pActor.GetFSMLayer()
    if pFSMLayer == None:
        return False

    pStateBase = pFSMLayer.GetCurrentState()
    return FSMUtil_CanSkillUse(pStateBase)


def DepthSortSkillAreaFunc(a, b) -> "int":
    if not a:
        return 1

    ptrA = (a)
    #const SSkillAreaSortStuff *ptrB = (const SSkillAreaSortStuff*)(b);

    fDepthA = ptrA.fDist
    fDepthB = ptrA.fDist

    if fDepthA > fDepthB:
        return -1
    elif fDepthA == fDepthB:
        return 0
    else:
        return 1


def Logic_GetSkillAreaFrontLine(pSobObj, pSobTarObj, fAreaHalfWidth, fAreaDepth) -> "RwLine":
    Line: "RwLine" = None

    Line.start.x = 0.
    Line.start.y = 0.
    Line.start.z = 0.

    Line.end = Line.start

    if not pSobObj or not pSobTarObj:
        return Line

    vAvatarPos = pSobObj.GetPosition()
    vTarPos = pSobTarObj.GetPosition()

    fAvatarModelHalfHeight = pSobObj.GetSobProxy().GetPLEntityHeight()/2.0
    fTargetModelHalfHeight = pSobTarObj.GetSobProxy().GetPLEntityHeight()/2.0

    CNtlMath.MathRwV3dAssign(Line.start, vAvatarPos.x, vAvatarPos.y + fAvatarModelHalfHeight, vAvatarPos.z)
    CNtlMath.MathRwV3dAssign(Line.end, vTarPos.x, vTarPos.y + fTargetModelHalfHeight, vTarPos.z)

    return Line

def Logic_GetSkillAreaTargetSphere(pSobTarObj, fRadius) -> "RwSphere":
    Sphere: "RwSphere" = None

    Sphere.center.x = 0.
    Sphere.center.y = 0.
    Sphere.center.z = 0.

    Sphere.radius = 0.

    if not pSobTarObj:
        return Sphere

    vTarPos = pSobTarObj.GetPosition()
    fTargetModelHalfHeight = pSobTarObj.GetSobProxy().GetPLEntityHeight()/2.0

    CNtlMath.MathRwV3dAssign(Sphere.center, vTarPos.x, vTarPos.y + fTargetModelHalfHeight, vTarPos.z)

    Sphere.radius = fRadius

    return Sphere

def Logic_FindSkillAreaEnemy(listEntity) -> None:
    pSobGroup: "CNtlSobGroup" = None
    it: "CNtlSobGroup.MapObject.iterator" = None

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_MONSTER)
    mapMonster = pSobGroup.GetObjects()
    if pSobGroup:
        for it in range(mapMonster.begin(), mapMonster.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    # to do
    # pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_PET);
    # if (pSobGroup)
    # {
    # CNtlSobGroup::MapObject& mapPlayer = pSobGroup->GetObjects();
    # for (it = mapPlayer.begin(); it != mapPlayer.end(); it++)
    # listEntity.push_back((*it).second);
    # }

def Logic_FindSkillAreaAlliance(listEntity) -> None:
    pSobGroup: "CNtlSobGroup" = None
    it: "CNtlSobGroup.MapObject.iterator" = None

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_AVATAR)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_NPC)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PET)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

def Logic_FindSkillAreaParty(listEntity) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pParty = pSobAvatar.GetParty()
    it_Begin = pParty.Begin()
    it_End = pParty.End()

    pSobObj: "CNtlSob" = None

    while True:  # was: for(; it_Begin != it_End ; ++it_Begin)  TODO(snake): figure out what this loop does
        pMember = sPartyMember( *it_Begin )
        pSobObj = GetNtlSobManager().GetSobObject(pMember.hSerial)
        if pSobObj:
            listEntity.push_back(pSobObj)

def Logic_FindSkillAreaAny(listEntity) -> None:
    pSobGroup: "CNtlSobGroup" = None
    it: "CNtlSobGroup.MapObject.iterator" = None

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_AVATAR)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_MONSTER)
    mapMonster = pSobGroup.GetObjects()
    if pSobGroup:
        for it in range(mapMonster.begin(), mapMonster.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_NPC)
    if pSobGroup:
        mapNpc = pSobGroup.GetObjects()
        for it in range(mapNpc.begin(), mapNpc.end()):
            listEntity.push_back((*it).second)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PET)
    if pSobGroup:
        mapPet = pSobGroup.GetObjects()
        for it in range(mapPet.begin(), mapPet.end()):
            listEntity.push_back((*it).second)

def Logic_FindSkillAreaSummon(listEntity) -> None:
    pSobGroup: "CNtlSobGroup" = None
    it: "CNtlSobGroup.MapObject.iterator" = None

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PET)
    if pSobGroup:
        mapPlayer = pSobGroup.GetObjects()
        for it in range(mapPlayer.begin(), mapPlayer.end()):
            listEntity.push_back((*it).second)

#void Logic_FindSkillAreaAnyNpc(std::list<CNtlSob*>& listEntity)
#{
#	CNtlSobGroup* pSobGroup;
#	CNtlSobGroup::MapObject::iterator it;
#
#	pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_NPC);
#	if (pSobGroup)
#	{
#		CNtlSobGroup::MapObject& mapPlayer = pSobGroup->GetObjects();
#		for (it = mapPlayer.begin(); it != mapPlayer.end(); it++)
#			listEntity.push_back((*it).second);
#	}
#}
#
#void Logic_FindSkillAreaAnyMob(std::list<CNtlSob*>& listEntity)
#{
#	CNtlSobGroup* pSobGroup;
#	CNtlSobGroup::MapObject::iterator it;
#
#	pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_MONSTER);
#	CNtlSobGroup::MapObject& mapMonster = pSobGroup->GetObjects();
#	if (pSobGroup)
#	{
#		for (it = mapMonster.begin(); it != mapMonster.end(); it++)
#			listEntity.push_back((*it).second);
#	}
#}
#
#void Logic_FindSkillAreaAnyAlliance(std::list<CNtlSob*>& listEntity)
#{
#	CNtlSobGroup* pSobGroup;
#	CNtlSobGroup::MapObject::iterator it;
#
#	pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_PLAYER);
#	if (pSobGroup)
#	{
#		CNtlSobGroup::MapObject& mapPlayer = pSobGroup->GetObjects();
#		for (it = mapPlayer.begin(); it != mapPlayer.end(); it++)
#			listEntity.push_back((*it).second);
#	}
#
#	pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_NPC);
#	if (pSobGroup)
#	{
#		CNtlSobGroup::MapObject& mapPlayer = pSobGroup->GetObjects();
#		for (it = mapPlayer.begin(); it != mapPlayer.end(); it++)
#			listEntity.push_back((*it).second);
#	}
#
#	pSobGroup = GetNtlSobManager()->GetSobGroup(SLCLASS_PET);
#	if (pSobGroup)
#	{
#		CNtlSobGroup::MapObject& mapPlayer = pSobGroup->GetObjects();
#		for (it = mapPlayer.begin(); it != mapPlayer.end(); it++)
#			listEntity.push_back((*it).second);
#	}
#}

def Logic_FindSkillArea(byApplyTarget, listEntity) -> "RwBool":
    bSuccess = True

    if byApplyTarget == DBO_SKILL_APPLY_TARGET_ENEMY:
        Logic_FindSkillAreaEnemy(listEntity)
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ALLIANCE:
        Logic_FindSkillAreaAlliance(listEntity)
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_PARTY:
        Logic_FindSkillAreaParty(listEntity)
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ANY:
        Logic_FindSkillAreaAny(listEntity)
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_SUMMON:
        Logic_FindSkillAreaSummon(listEntity)
    #else if (byApplyTarget == DBO_SKILL_APPLY_TARGET_ANY_NPC)
    #	Logic_FindSkillAreaAnyNpc(listEntity);
    #else if (byApplyTarget == DBO_SKILL_APPLY_TARGET_ANY_MOB)
    #	Logic_FindSkillAreaAnyMob(listEntity);
    #else if (byApplyTarget == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE)
    #	Logic_FindSkillAreaAnyAlliance(listEntity);
    else:
        bSuccess = False

    return bSuccess


def Logic_FindSkillApplyValidTarget(byApplyTarget, hSerialId) -> "RwBool":
    if byApplyTarget == DBO_SKILL_APPLY_TARGET_ENEMY:
        if not Logic_IsEnemyTargetFromAvatarActor(hSerialId):
            return False
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ALLIANCE:
        if Logic_IsEnemyTargetFromAvatarActor(hSerialId):
            return False
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_PARTY:
        if Logic_IsEnemyTargetFromAvatarActor(hSerialId):
            return False
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ANY:
        return True
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_SUMMON:
        return False  # to do
    else:
        return False

    return True

def Logic_GetSkillAreaCircle(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    list.iterator it
    list listSobObj

    byApplyTarget = pSkillTblData.byApply_Target

    if not Logic_FindSkillArea(byApplyTarget, listSobObj):
        return

    RwV3d vPos, vSub

    pSobObj: "CNtlSob" = None
    pSobTarObj = GetNtlSobManager().GetSobObject(hTargetSerial)
    NTL_ASSERT(pSobTarObj, "Not Target Object")
    if not pSobTarObj:
        return

    vTarPos = pSobTarObj.GetPosition()

    for it in range(listSobObj.begin(), listSobObj.end()):
        if iValidNum >= 100:
            return

        pSobObj = (*it)
        if pSobObj.GetSerialID() == hTargetSerial:
            continue

        vPos = pSobObj.GetPosition()
        fRange = pSkillTblData.byApply_Area_Size_1
        RwV3dSubMacro(vSub, vPos, vTarPos)
        fDist = RwV3dLength(vSub)

        if fDist < fRange:
            if not Logic_FindSkillApplyValidTarget(byApplyTarget, pSobObj.GetSerialID()):
                continue

            pSortStuff[iValidNum].fDist = fDist
            pSortStuff[iValidNum].hSerialId = pSobObj.GetSerialID()
            iValidNum += 1


def Logic_GetSkillAreaRectangle(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    list.iterator it
    list listSobObj

    byApplyTarget = pSkillTblData.byApply_Target

    if not Logic_FindSkillArea(byApplyTarget, listSobObj):
        return

    RwV3d vPos, vSub

    pSobObj: "CNtlSob" = None
    pSobTarObj = GetNtlSobManager().GetSobObject(hTargetSerial)
    NTL_ASSERT(pSobTarObj, "Not Target Object")
    if not pSobTarObj:
        return
    vTarPos = pSobTarObj.GetPosition()

    for it in range(listSobObj.begin(), listSobObj.end()):
        if iValidNum >= 100:
            return

        pSobObj = (*it)
        if pSobObj.GetSerialID() == hTargetSerial:
            continue

        vPos = pSobObj.GetPosition()
        fRange = pSkillTblData.byApply_Area_Size_1
        RwV3dSubMacro(vSub, vPos, vTarPos)
        fDist = RwV3dLength(vSub)

        if fDist < fRange:
            if not Logic_FindSkillApplyValidTarget(byApplyTarget, pSobObj.GetSerialID()):
                continue

            pSortStuff[iValidNum].fDist = fDist
            pSortStuff[iValidNum].hSerialId = pSobObj.GetSerialID()
            iValidNum += 1

def Logic_GetSkillAreaForward(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    list.iterator it
    list listSobObj

    byApplyTarget = pSkillTblData.byApply_Target

    if not Logic_FindSkillArea(byApplyTarget, listSobObj):
        return

    LineFront: "RwLine" = None
    Sphere: "RwSphere" = None
    fDistance: "RwReal" = None
    RwReal fAreaHalfWidth, fAreaDepth
    RwV3d vPos, vSub

    pSobObj: "CNtlSob" = None
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobTarObj = GetNtlSobManager().GetSobObject(hTargetSerial)
    NTL_ASSERT(pSobTarObj, "Not Target Object")
    if not pSobTarObj:
        return
    vTarPos = pSobTarObj.GetPosition()

    fAreaHalfWidth = pSkillTblData.byApply_Area_Size_1/2.0
    fAreaDepth = pSkillTblData.byApply_Area_Size_2

    LineFront = Logic_GetSkillAreaFrontLine(pSobAvatar, pSobTarObj, fAreaHalfWidth, fAreaDepth)

    for it in range(listSobObj.begin(), listSobObj.end()):
        if iValidNum >= 100:
            return

        pSobObj = (*it)
        if pSobObj.GetSerialID() == hTargetSerial:
            continue

        if not Logic_FindSkillApplyValidTarget(byApplyTarget, pSobObj.GetSerialID()):
            continue

        vPos = pSobObj.GetPosition()
        RwV3dSubMacro(vSub, vPos, vTarPos)
        fDist = RwV3dLength(vSub)

        Sphere = Logic_GetSkillAreaTargetSphere(pSobObj, fAreaHalfWidth)

        if RtLineSphereIntersectionTest(LineFront, Sphere, fDistance):
            pSortStuff[iValidNum].fDist = fDist
            pSortStuff[iValidNum].hSerialId = pSobObj.GetSerialID()
            iValidNum += 1


def Logic_GetSkillAreaFlexibleForward(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    DBO_WARNING_MESSAGE("TO DO")

def Logic_GetSkillAreaDonut(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    DBO_WARNING_MESSAGE("TO DO")

def Logic_GetSkillAreaFan(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    DBO_WARNING_MESSAGE("TO DO")


def Logic_GetSkillAreaTargetParty(hTargetSerial, pSortStuff, iValidNum, pSkillTblData) -> None:
    if not pSkillTblData:
        return

    RwV3d vPos, vSub
    pSobObj: "CNtlSob" = None

    pSobTarObj = GetNtlSobManager().GetSobObject(hTargetSerial)
    vTarPos = pSobTarObj.GetPosition()

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pParty = pSobAvatar.GetParty()
    it_Begin = pParty.Begin()
    it_End = pParty.End()

    while True:  # was: for(; it_Begin != it_End ; ++it_Begin)  TODO(snake): figure out what this loop does
        pMember = sPartyMember( *it_Begin )
        if pMember.hSerial == hTargetSerial:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(pMember.hSerial)
        if pSobObj == None:
            continue


        vPos = pSobObj.GetPosition()
        fRange = pSkillTblData.byApply_Area_Size_1
        RwV3dSubMacro(vSub, vPos, vTarPos)
        fDist = RwV3dLength(vSub)

        if fDist < fRange:
            pSortStuff[iValidNum].fDist = fDist
            pSortStuff[iValidNum].hSerialId = pSobObj.GetSerialID()
            iValidNum += 1

def Logic_GetAvatarSkillAcpplyAreaActor(hTargetSerial, pSkillTblData, listApplyActor) -> None:
    if not pSkillTblData:
        return

    iValidNum = 0
    byReduction = 0
    sAreaSortStuff = [None] * 100  # was SSkillAreaSortStuff[100]
    match pSkillTblData.byApply_Range:
        case DBO_SKILL_APPLY_RANGE_SINGLE:
            break

        case DBO_SKILL_APPLY_RANGE_CIRCLE:
            Logic_GetSkillAreaCircle(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break
        case DBO_SKILL_APPLY_RANGE_RECTANGLE:
            Logic_GetSkillAreaRectangle(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break
        case DBO_SKILL_APPLY_RANGE_FORWARD:
            Logic_GetSkillAreaForward(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break
        case DBO_SKILL_APPLY_RANGE_FLEXIBLE_FORWARD:
            Logic_GetSkillAreaFlexibleForward(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break
        case DBO_SKILL_APPLY_RANGE_DONUT:
            Logic_GetSkillAreaDonut(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break
        case DBO_SKILL_APPLY_RANGE_FAN:
            Logic_GetSkillAreaFan(hTargetSerial, sAreaSortStuff, iValidNum, pSkillTblData)
        break

    if pSkillTblData.byApply_Range > DBO_SKILL_APPLY_RANGE_SINGLE and Logic_FindSkillApplyValidTarget(pSkillTblData.byApply_Target, hTargetSerial) == False:
        pass  # TODO(snake): port the rest of this
        # do nothing
    else:
        byReduction = 1
        listApplyActor.push_back(hTargetSerial)

    if iValidNum > 0:
        qsort(sAreaSortStuff, iValidNum, len(SSkillAreaSortStuff), DepthSortSkillAreaFunc)

        if iValidNum > pSkillTblData.byApply_Target_Max - byReduction:
            iValidNum = pSkillTblData.byApply_Target_Max - byReduction

        for i in range(0, iValidNum):
            listApplyActor.push_back(sAreaSortStuff[i].hSerialId)

def Logic_IsNotFollowMoveSkill(pActor, bySlotIdx) -> "RwBool":
    if not pActor:
        return False

    pSkillTblData = None

    if pActor.GetClassID() == SLCLASS_AVATAR:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pSkillContainer = pSobAvatar.GetSkillContainer()
        pSkillTblData = pSkillContainer.GetSkillFromTable(bySlotIdx)

        pSysEffTable = API_GetTableContainer().GetSystemEffectTable()

        for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
            if pSkillTblData.skill_Effect[i] == INVALID_TBLIDX:
                continue

            pSysEffTblData = sSYSTEM_EFFECT_TBLDAT( pSysEffTable.FindData(pSkillTblData.skill_Effect[i]) )

            if not pSysEffTblData and pSysEffTblData.effectCode == ACTIVE_VISIT:
                return True

    return False

def Logic_GetAvatarSkillApplyArea(pActor, hTargetSerial, bySlotIdx, listApplyActor) -> None:
    if not pActor:
        return

    pSkillTblData = None

    if pActor.GetClassID() == SLCLASS_PET:
        pSobPet = CNtlSobPet( pActor )
        pSkillContainer = pSobPet.GetSkillContainer()
        pSkillTblData = pSkillContainer.GetSkillFromTable(bySlotIdx)
    else:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pSkillContainer = pSobAvatar.GetSkillContainer()
        pSkillTblData = pSkillContainer.GetSkillFromTable(bySlotIdx)

    if not pSkillTblData:
        DBO_FAIL("skill table pointer is null !!!")
        return

    Logic_GetAvatarSkillAcpplyAreaActor(hTargetSerial, pSkillTblData, listApplyActor)

def Logic_GetAvatarSkillApplyArea(hTargetSerial, uiSkillId, listApplyActor) -> None:
    pSkill = GetNtlSLGlobal().GetSobAvatar().GetSkillContainer().GetSkillFromTableId(uiSkillId)
    NTL_ASSERT(pSkill, __FUNCTION__ << "Skill is Not Skill Container")
    if not pSkill:
        return

    pSobSkillAttr = pSkill.GetSobAttr()

    Logic_GetAvatarSkillAcpplyAreaActor(hTargetSerial, pSobSkillAttr.GetSkillTbl(), listApplyActor)

def Logic_IsEnemyTargetFromActor(pActor, hTargetSerial) -> "RwBool":
    if not pActor:
        return False

    uiClassId = pActor.GetClassID()
    if uiClassId == SLCLASS_PET:
        return Logic_IsEnemyTagetFromPetActor(pActor, hTargetSerial)
    elif uiClassId == SLCLASS_AVATAR:
        return Logic_IsEnemyTargetFromAvatarActor(hTargetSerial)
    else:
        return True

def Logic_IsEnemyTargetFromAvatarActor(hTargetSerial) -> "RwBool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return False

    return GetNtlWorldConcept().IsEnemyTargetFromAvatarActor(pSobAvatar, hTargetSerial)

def Logic_IsEnemyTagetFromPetActor(pActor, hTargetSerial) -> "RwBool":
    if pActor.GetClassID() != SLCLASS_PET:
        return False

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return False

    if pSobAvatar.GetSerialID() != pActor.GetOwnerID():
        return False

    return GetNtlWorldConcept().IsEnemyTargetFromAvatarActor(pSobAvatar, hTargetSerial)

def Logic_FindNearEnemyFromAvatarActor() -> "CNtlSobActor":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return None

    # PVP, 占쏙옙크 占쏙옙틀, 천占쏙옙占쏙옙占싹뱄옙占쏙옙회占쏙옙占쏙옙 占쏙옙황占쏙옙 占쌍깍옙 占쏙옙占쏙옙占쏙옙 WorldConcept占쏙옙占쏙옙 타占쏙옙占쏙옙 占싯삼옙占쌔억옙 占싼댐옙.
    return GetNtlWorldConcept().FindNearEnemyFromAvatarActor(pSobAvatar)

# 占쌘듸옙 타占쏙옙占쏙옙占쏙옙 타占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙
@dataclass  # was a struct
class STargetInfo:
    self.pActor: "CNtlSobActor" = None
    self.fDistance: "RwReal" = None

def TargetInfoSorter(elem1, elem2) -> "bool":
    return elem1.fDistance < elem2.fDistance

#/ �Ϲ����� ��쿡�� ã�� �ڵ� Ÿ��
def Logic_GetAutoTarget(pActor) -> "CNtlSobActor":
    if not pActor:
        return None

    MAX_TARGET_LENGTH = 35.0
    nTargetIndex = 0  # 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 타占쏙옙占쏙옙 占쏙옙占쏙옙占싹깍옙 占쏙옙占쏙옙 Static 占쏙옙占쏙옙
    pPrevTargetActor = None  # 占쏙옙占쏙옙 타占쏙옙占쏙옙 占쏙옙占쏙옙占쌔둔댐옙.
    pNearTargetActor = None  # ���� ����� Ÿ���� �����صд�.
    fLen = 0.0

    list vecTargetList
    vecTargetList.reserve(30)

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_MONSTER)
    if pSobGroup:
        pTarActor = None
        sSphere: "RwSphere" = None

        mapObject = pSobGroup.GetObjects()
        it = mapObject.begin()
        while True:  # was: for(; it != mapObject.end(); ++it)  TODO(snake): figure out what this loop does
            pTarActor = (*it).second
            if not pTarActor or pTarActor.IsDie() or not Logic_CanTargetted( pTarActor ) or not Logic_CanAttacked(pTarActor):
                continue

            fLen = CNtlMath.GetLength(pActor.GetPosition(), pTarActor.GetPosition())

            # 占쏙옙占쏙옙 占신몌옙 占싱삼옙占싱몌옙 타占쏙옙占쏙옙 占쏙옙占쏙옙 占십는댐옙
            if fLen > MAX_TARGET_LENGTH:
                continue

            # 占시야울옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 타占쏙옙占쏙옙 占쏙옙占쏙옙 占십는댐옙.
            sSphere.center = pTarActor.GetPosition()
            sSphere.radius = pTarActor.GetSobProxy().GetPLEntityHeight()
            if not RwCameraFrustumTestSphere( GetNtlGameCameraManager().GetCamera().GetCamera(), sSphere ):
                continue

            # If it is shielded by an object, do not target it.
            if Logic_isEnemyTargetOcclusion(pTarActor.GetSerialID()):
                continue

            # ����Ʈ�� ��´�.
            pTargetInfo = NTL_NEW STargetInfo()
            pTargetInfo.fDistance = fLen
            pTargetInfo.pActor = pTarActor
            vecTargetList.push_back(pTargetInfo)

        if not vecTargetList.empty():
            # 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占싼댐옙.
            std.sort(vecTargetList.begin(), vecTargetList.end(), TargetInfoSorter)
            nTargetIndex = nTargetIndex >= vecTargetList.size() ? 0 : nTargetIndex

            if pNearTargetActor != vecTargetList[0].pActor:  # ���� ����� Ÿ���� ����Ǹ� ���� Ÿ�����Ѵ�. (ĳ���� �̵�, �� ��ġ ����)
                nTargetIndex = 0
                pNearTargetActor = vecTargetList[0].pActor

            pTargetActor = vecTargetList[nTargetIndex += 1].pActor

            if pTargetActor == pPrevTargetActor:  # 占쏙옙占쏙옙 타占쌕곤옙 占쏙옙占싸울옙 타占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 타占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
                nTargetIndex = nTargetIndex >= vecTargetList.size() ? 0 : nTargetIndex
                pTarActor = vecTargetList[nTargetIndex += 1].pActor

            pPrevTargetActor = pTargetActor

            for each(STargetInfo* pTargetInfo in vecTargetList)
                NTL_DELETE(pTargetInfo)
            vecTargetList.clear()

            return pTargetActor

    nTargetIndex = 0
    pPrevTargetActor = None
    return None


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# ground fly height

def Logic_IsGroundFlyActor(pActor) -> "RwBool":
    if not pActor:
        return False

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pSobMoveableAttr = CNtlSobMoveableAttr( pActor.GetSobAttr() )
        if pSobMoveableAttr.GetFlyHeight() > 0.0:
            return True

    return False

def Logic_GetGroundFlyHeight(pActor) -> "RwReal":
    if not pActor:
        return 0.0

    if pActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
        pSobMoveableAttr = CNtlSobMoveableAttr( pActor.GetSobAttr() )
        return pSobMoveableAttr.GetFlyHeight()

    return 0.0

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Hit Mark

def Logic_GetVisualHitMark(pActor, eAttackType, bCritical, bPowerEffect) -> "RwChar":
    if not pActor:
        return NTL_VID_HIT_PLAYER_PHYSIC

    if pActor.GetClassID() == SLCLASS_MONSTER:
        match eAttackType:
            case ATTACK_TYPE_PHYSICAL:
                if bCritical:
                    return NTL_VID_HIT_MOB_PHYSIC_CRITICAL
            elif bPowerEffect:
                return NTL_VID_HIT_MOB_PHYSIC_POWER
            else:
                return rand() % 2 ? NTL_VID_HIT_MOB_PHYSIC : NTL_VID_HIT_MOB_PHYSIC_02
            break
            case ATTACK_TYPE_ENERGY:
                if bCritical:
                    return NTL_VID_HIT_MOB_ENERGY_CRITICAL
            elif bPowerEffect:
                return NTL_VID_HIT_MOB_ENERGY_POWER
            else:
                return rand() % 2 ? NTL_VID_HIT_MOB_ENERGY : NTL_VID_HIT_MOB_ENERGY_02
            break
    else:
        match eAttackType:
            case ATTACK_TYPE_PHYSICAL:
                if bCritical:
                    return NTL_VID_HIT_PLAYER_PHYSIC_CRITICAL
            elif bPowerEffect:
                return NTL_VID_HIT_PLAYER_PHYSIC_POWER
            else:
                return rand() % 2 ? NTL_VID_HIT_PLAYER_PHYSIC : NTL_VID_HIT_PLAYER_PHYSIC_02
            break
            case ATTACK_TYPE_ENERGY:
                if bCritical:
                    return NTL_VID_HIT_PLAYER_ENERGY_CRITICAL
            elif bPowerEffect:
                return NTL_VID_HIT_PLAYER_ENERGY_POWER
            else:
                return rand() % 2 ? NTL_VID_HIT_PLAYER_ENERGY : NTL_VID_HIT_PLAYER_ENERGY_02
            break

    return NTL_VID_HIT_PLAYER_PHYSIC

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# item

def Logic_SetItemStack(pSobItem, ucStackNum) -> None:
    if not pSobItem:
        return

    if ucStackNum == 0:
        NTL_ASSERT( pSobItem.GetParentItem(), "SLLogic_SetItemStack : StackItem must be present in Bag" )
        CNtlSLEventGenerator.SobItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pSobItem.GetSerialID(), (pSobItem.GetParentItemSlotIdx() + CONTAINER_TYPE_BAG1), pSobItem.GetItemSlotIdx() )
    else:
        pItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        pItemAttr.SetStackNum( ucStackNum )
        CNtlSLEventGenerator.SobUpdate(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), EVENT_AIUT_ITEM, 0)

def Logic_GetEquipedWeaponItemTableData(pSobObj) -> "sITEM_TBLDAT":
    if not pSobObj:
        return None

    if Logic_IsTransformGreatNamek(pSobObj):
        return None

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pInventory = CNtlSobAvatar( pSobObj ).GetInventory()
        hItem = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_HAND)
        if hItem == INVALID_SERIAL_ID:
            return None

        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hItem) )
        if not pSobItem:
            return None

        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        return pSobItemAttr.GetItemTbl()
    elif uiClassId == SLCLASS_PLAYER:
        pInventory = CNtlSobPlayer( pSobObj ).GetEquipInventory()
        uiItemTblId = pInventory.GetEquipTableId(EQUIP_SLOT_TYPE_HAND)
        if uiItemTblId == INVALID_TBLIDX:
            return None

        pItemTbl = API_GetTableContainer().GetItemTable()
        return sITEM_TBLDAT( pItemTbl.FindData(uiItemTblId) )

    return None

def Logic_GetBootsGrade(pSobObj) -> "RwUInt8":
    if not pSobObj:
        return None

    pInventory = CNtlSobAvatar(pSobObj).GetInventory()
    hItem = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_BOOTS)
    if hItem == INVALID_SERIAL_ID:
        return None

    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hItem))
    if not pSobItem:
        return None

    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    return pSobItemAttr.GetGrade()


def Logic_GetEquipedSubWeaponItemSerial(pSobObj) -> "SERIAL_HANDLE":
    if not pSobObj:
        return INVALID_SERIAL_ID

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pInventory = CNtlSobAvatar( pSobObj ).GetInventory()
        hItem = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_SUB_WEAPON)
        return hItem

    return INVALID_SERIAL_ID

def Logic_GetEquipedItemSerial(pSobObj, bySlotIdx) -> "SERIAL_HANDLE":
    if not pSobObj:
        return INVALID_SERIAL_ID

    uiClassId = pSobObj.GetClassID()

    if uiClassId == SLCLASS_AVATAR:
        pInventory = CNtlSobAvatar( pSobObj ).GetInventory()
        hItem = pInventory.GetEquipItem(bySlotIdx)
        return hItem

    return INVALID_SERIAL_ID

def Logic_IsEquipedStaffWeapon(pItemTblData) -> "RwBool":
    if not pItemTblData:
        return False

    if pItemTblData.byItem_Type == ITEM_TYPE_STAFF:
        return True

    return False


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# skill
def Logic_GetSkillDataFromTable(index) -> "sSKILL_TBLDAT":
    pSKILL_TBLDAT = API_GetTableContainer().GetSkillTable().FindData(index)
    if pSKILL_TBLDAT:
        return pSKILL_TBLDAT

    return None

def Logic_SetSkillExp(uiSkillSlotIdx, wExp) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    pSkillContainer = pSobAvatar.GetSkillContainer()
    pSobSkill = pSkillContainer.GetSkill(uiSkillSlotIdx)
    NTL_ASSERT(pSobSkill, "Logic_SetSkillExp => slot id (" << uiSkillSlotIdx << ") is invalid table vale ")
    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    pSobSkillAttr.m_uiExp = wExp

    #CNtlSLEventGenerator::SobUpdate(pSobAvatar->GetSerialID(), EVENT_AIUT_SKILL_EXP, uiSkillSlotIdx);

g_byActiveRpSkillBonus = DBO_RP_BONUS_TYPE_INVALID

def Logic_SetActiveRpSkillBonus(byRpBonusType) -> None:
    g_byActiveRpSkillBonus = byRpBonusType

def Logic_GetActiveRpSkillBonus() -> "RwUInt8":
    return g_byActiveRpSkillBonus


def Logic_IsSkillSystemEffectCode(index, uiSystemEffectCode) -> "RwBool":
    pSKILL_TBLDAT = API_GetTableContainer().GetSkillTable().FindData(index)
    if not pSKILL_TBLDAT:
        return False

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        pEffectData = API_GetTableContainer().GetSystemEffectTable().FindData(pSKILL_TBLDAT.skill_Effect[i])
        if not pEffectData:
            continue

        if pEffectData.effectCode == uiSystemEffectCode:
            return True

    return False


def Logic_GetSkillSystemEffectValue(index, uiSystemEffect) -> "RwReal":
    pSKILL_TBLDAT = API_GetTableContainer().GetSkillTable().FindData(index)
    if not pSKILL_TBLDAT:
        return 0.0

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        pEffectData = API_GetTableContainer().GetSystemEffectTable().FindData(pSKILL_TBLDAT.skill_Effect[i])
        if not pEffectData:
            continue

        if pEffectData.effectCode == uiSystemEffect:
            return pSKILL_TBLDAT.aSkill_Effect_Value[i]

    return 0.0


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# target

def Logic_GetAvatarActor() -> "CNtlSobActor":
    return GetNtlSLGlobal().GetSobAvatar()

def Logic_GetAvatarHandle() -> "SERIAL_HANDLE":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return INVALID_SERIAL_ID

    return pSobAvatar.GetSerialID()

def Logic_GetAvatarTargetHandle() -> "SERIAL_HANDLE":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return INVALID_SERIAL_ID

    return pSobAvatar.GetTargetID()

def Logic_SobTarget(hTargetSerial, byFollow) -> "bool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return False

    pAnimSyncManager = GetNtlSobManager().GetAnimSyncManager()
    if pAnimSyncManager == None:
        return False

    hTargetSerialId = pSobAvatar.GetTargetID()

    if hTargetSerialId != INVALID_SERIAL_ID and hTargetSerialId != hTargetSerial:
        CNtlSLEventGenerator.SobTargetSelectRelease(hTargetSerialId)
        pAnimSyncManager.RemoveAnimSyncTarget(hTargetSerialId)

    if hTargetSerial != hTargetSerialId or byFollow != INVALID_BYTE:
        pAnimSyncManager.AddAnimSyncTarget(hTargetSerial)

        pSobAvatar.SetTargetID(hTargetSerial)
        CNtlSLEventGenerator.SobTargetSelect(hTargetSerial, byFollow == DBO_MOVE_FOLLOW_AUTO_ATTACK ? True : False)

        API_GetSLPacketGenerator().SendCharTargetSelect(hTargetSerial)

    return True

def Logic_GetAvatarName() -> "WCHAR":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return None

    pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())
    return pSobAvatarAttr.GetName()

def Logic_AvatarTargetStateChange(uiTargetSeriaIId) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    hSerialId = pSobAvatar.GetTargetID()
    if hSerialId == INVALID_SERIAL_ID:
        return

    if hSerialId != uiTargetSeriaIId:
        return

    CNtlSLEventGenerator.AvatarTargetStateChange()

def Logic_AvatarStateChange() -> None:
    CNtlSLEventGenerator.AvatarTargetStateChange()

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# table data 占쏙옙占쏙옙占쏙옙.

def Logic_MakeMobBrief(pBrief, tblidx) -> None:
    if not pBrief:
        return

    pMobTbl = API_GetTableContainer().GetMobTable()
    pMobTblData = sMOB_TBLDAT( pMobTbl.FindData(tblidx) )

    if not pMobTblData:
        DBO_FAIL("monster table error( " << tblidx << " ) ")
        return

    pBrief.tblidx = tblidx
    pBrief.curLp = pMobTblData.dwBasic_LP
    pBrief.wCurEP = pMobTblData.wBasic_EP
    pBrief.maxLp = pMobTblData.dwBasic_LP
    pBrief.wMaxEP = pMobTblData.wBasic_EP
    pBrief.fLastWalkingSpeed = pMobTblData.fWalk_Speed
    pBrief.fLastRunningSpeed = pMobTblData.fRun_Speed

    pBrief.fLastFlyingSpeed = pBrief.fLastFlyingDashSpeed = pBrief.fLastFlyingAccelSpeed = pMobTblData.fRun_Speed

    pBrief.wAttackSpeedRate = pMobTblData.wAttack_Speed_Rate
    pBrief.fSkillAnimationSpeedModifier = DBO_DEFAULT_SKILL_ANIMATION_SPEED_MODIFIER

    pBrief.actionpatternTblIdx = 1

    pBrief.bySizeRate = DBO_DEFAULT_CHARACTER_SIZE_RATE

def Logic_MakeNPCBrief(pBrief, tblidx) -> None:
    if not pBrief:
        return

    pNPCTbl = API_GetTableContainer().GetNpcTable()
    pNPCTblData = sNPC_TBLDAT( pNPCTbl.FindData(tblidx) )

    if not pNPCTblData:
        DBO_FAIL("npc table error( " << tblidx << " ) ")
        return

    pBrief.tblidx = tblidx
    pBrief.fLastWalkingSpeed = pNPCTblData.fWalk_Speed
    pBrief.fLastRunningSpeed = pNPCTblData.fRun_Speed
    pBrief.fLastFlyingSpeed = pBrief.fLastFlyingDashSpeed = pBrief.fLastFlyingAccelSpeed = pNPCTblData.fRun_Speed
    pBrief.curLp = pNPCTblData.dwBasic_LP
    pBrief.wCurEP = pNPCTblData.wBasic_EP
    pBrief.maxLp = pNPCTblData.dwBasic_LP
    pBrief.wMaxEP = pNPCTblData.wBasic_EP
    pBrief.wAttackSpeedRate = pNPCTblData.wAttack_Speed_Rate
    pBrief.nicknameTblidx = 0xffffffff
    pBrief.bySizeRate = DBO_DEFAULT_CHARACTER_SIZE_RATE

def Logic_MakeMobSpawnState(pState, vLoc, vDir) -> None:
    if not pState:
        return

    pState.sCharStateBase.bFightMode = False
    pState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    pState.sCharStateBase.dwConditionFlag = 0
    pState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = 0
    pState.sCharStateBase.dwStateTime = 0
    pState.sCharStateBase.vCurLoc.x = vLoc.x
    pState.sCharStateBase.vCurLoc.y = vLoc.y
    pState.sCharStateBase.vCurLoc.z = vLoc.z
    pState.sCharStateBase.vCurDir.x = vDir.x
    pState.sCharStateBase.vCurDir.y = vDir.y
    pState.sCharStateBase.vCurDir.z = vDir.z

def Logic_MakeNPCSpawnState(pState, vLoc, vDir) -> None:
    if not pState:
        return

    pState.sCharStateBase.bFightMode = False
    pState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    pState.sCharStateBase.dwConditionFlag = 0
    pState.sCharStateBase.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID
    pState.sCharStateBase.dwStateTime = 0
    pState.sCharStateBase.vCurLoc.x = vLoc.x
    pState.sCharStateBase.vCurLoc.y = vLoc.y
    pState.sCharStateBase.vCurLoc.z = vLoc.z
    pState.sCharStateBase.vCurDir.x = vDir.x
    pState.sCharStateBase.vCurDir.y = vDir.y
    pState.sCharStateBase.vCurDir.z = vDir.z

    pState.sCharStateBase.bFightMode = False
    pState.sCharStateBase.eAirState = AIR_STATE_OFF
    pState.sCharStateDetail.sCharStateSpawning.byTeleportType = TELEPORT_TYPE_DEFAULT
    pState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = True
    pState.sCharStateDetail.sCharStateSpawning.bIsFaint = False


def Logic_GetNPCDataFromSob(hSerial) -> "sNPC_TBLDAT":
    pSobNPC = CNtlSobNpc(GetNtlSobManager().GetSobObject(hSerial))
    if pSobNPC:
        pSobNPCAttr = CNtlSobNpcAttr(pSobNPC.GetSobAttr())
        if pSobNPCAttr:
            pNPC_TBLDAT = pSobNPCAttr.GetNpcTbl()
            return pNPC_TBLDAT

    return None

def Logic_GetNPCTriggerId(pSobObj) -> "TBLIDX":
    # Callers may pass the avatar's current target (quest completion in DboTSCQCtrl), which can be a monster or a
    # player: only an NPC's attribute holds an NPC table row.
    if pSobObj and pSobObj.GetClassID() == SLCLASS_NPC:
        pSobNPCAttr = CNtlSobNpcAttr(pSobObj.GetSobAttr())
        if pSobNPCAttr and pSobNPCAttr.GetNpcTbl():
            pNpcTblData = pSobNPCAttr.GetNpcTbl()
            return pNpcTblData.tblidx

    return INVALID_TBLIDX

def Logic_GetQuestNpcDistanceFromAvatar(pSobNpc) -> "RwReal":
    if not pSobNpc:
        return 0.

    vAvatarPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    vNpcPos = pSobNpc.GetPosition()
    vDist: "RwV3d" = None
    RwV3dSubMacro(vDist, vNpcPos, vAvatarPos)
    return RwV3dLength(vDist)

def Logic_IsDragonBallNPC(tblidx) -> "RwBool":
    pDBTable = API_GetTableContainer().GetDragonBallTable()

    it: "CTable.TABLEIT" = None

    pDBTblData: "sDRAGONBALL_TBLDAT" = None

    for it in range(pDBTable.Begin(), pDBTable.End()):
        pDBTblData = sDRAGONBALL_TBLDAT( (*it).second )
        if pDBTblData.dragonNPCTblidx == tblidx:
            return True

    return False

def Logic_IsDragonBallNPCActor(hSerialId) -> "RwBool":
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hSerialId) )
    if pActor == None:
        return False

    if pActor.GetClassID() != SLCLASS_NPC:
        return False

    pNpcAttr = CNtlSobNpcAttr( pActor.GetSobAttr() )
    pNpcTblData = pNpcAttr.GetNpcTbl()

    pDBTable = API_GetTableContainer().GetDragonBallTable()

    it: "CTable.TABLEIT" = None

    pDBTblData: "sDRAGONBALL_TBLDAT" = None

    for it in range(pDBTable.Begin(), pDBTable.End()):
        pDBTblData = sDRAGONBALL_TBLDAT( (*it).second )
        if pDBTblData.dragonNPCTblidx == pNpcTblData.tblidx:
            return True

    return False

def Logic_GetCharmDataFromTable(index) -> "sCHARM_TBLDAT":
    pCHARM_TBLDAT = API_GetTableContainer().GetCharmTable().FindData(index)
    if pCHARM_TBLDAT:
        return pCHARM_TBLDAT

    return None

def Logic_GetMerchantDataFromTable(index) -> "sMERCHANT_TBLDAT":
    pMERCHANT_TBLDAT = API_GetTableContainer().GetMerchantTable().FindData(index)
    if pMERCHANT_TBLDAT:
        return pMERCHANT_TBLDAT

    return None

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Trigger object
def Logic_IsTriggerActive(pSobObj) -> "RwBool":
    if not pSobObj:
        return False

    if pSobObj.GetClassID() == SLCLASS_NPC or pSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
        return True

    return False

def Logic_GetTriggerObjectId(pSobObj) -> "TBLIDX":
    if pSobObj:
        pSobTriggerObjectAttr = CNtlSobTriggerObjectAttr(pSobObj.GetSobAttr())
        if pSobTriggerObjectAttr:
            pTriggerObjectTblData = pSobTriggerObjectAttr.GetTriggerObjectTbl()
            return pTriggerObjectTblData.tblidx

    return INVALID_TBLIDX

def Logic_IsNormalQuest(tID) -> "RwBool":
    if tID >= eQUEST_ID_RANGE_GENERAL_QUEST_MIN and tID < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
        return True

    return False

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Dynamic Object

def Logic_GetDynamicObjTriggerId(pSobObj) -> "TBLIDX":
    # if(pSobObj)
    # {
    # CNtlSobDynamicObjectAttr* pSobDynamicObjectAttr = reinterpret_cast<CNtlSobDynamicObjectAttr*>(pSobObj->GetSobAttr());
    # if(pSobDynamicObjectAttr)
    # {
    # sDYNAMIC_OBJECT_TBLDAT* pDynamicObjectTblData = pSobDynamicObjectAttr->GetDynamicObjectTbl();
    # return pDynamicObjectTblData->tblidx;
    # }
    # }

    return INVALID_TBLIDX

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Item

def Logic_GetItemDataFromTable(index) -> "sITEM_TBLDAT":
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(index)
    if pITEM_TBLDAT:
        return pITEM_TBLDAT

    return None

def Logic_GetItemDataFromSob(hSerial) -> "sITEM_TBLDAT":
    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSerial))
    if pSobItem:
        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        NTL_ASSERT(pSobItemAttr, "Logic_GetItemDataFromSob, Not exist sob item attiribure of handle : " << hSerial)

        # 占쏙옙확占쏙옙 占쏙옙占쏙옙占쏙옙
        if pSobItemAttr.IsNeedToIdentify():
            return None

        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()
        NTL_ASSERT(pITEM_TBLDAT, "Logic_GetItemDataFromSob, Not exist item table of sob item handle  : " << hSerial)

        return pITEM_TBLDAT

    return None

def Logic_GetItemSobAttrFromSobSerial(hSerial) -> "CNtlSobItemAttr":
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
    if pSobItem:
        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        return pSobItemAttr

    return None

def Logic_IsMoveableSubWeapon(pItemTblData) -> "RwBool":
    if not pItemTblData:
        return False

    byItemType = pItemTblData.byItem_Type
    if byItemType == ITEM_TYPE_GEM or byItemType == ITEM_TYPE_DRUM:
        return True

    return False

def Logic_IsActiveNotAttachSubWeapon(tblidx) -> "RwBool":
    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(tblidx) )
    if pItemTblData == None:
        return False

    #	if(pItemTblData->byItem_Type == ITEM_TYPE_SCROLL)
    #		return TRUE;

    return False


def Logic_IsMoveableSubWeapon(tblidx) -> "RwBool":
    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(tblidx) )
    if pItemTblData == None:
        return False

    byItemType = pItemTblData.byItem_Type

    if byItemType == ITEM_TYPE_GEM or byItemType == ITEM_TYPE_DRUM:
        return True

    return False

def Logic_IsWeaponChangeSubWeapon(tblidx) -> "RwBool":
    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(tblidx) )
    if pItemTblData == None:
        return False

    if pItemTblData.byItem_Type == ITEM_TYPE_CLAW:
        return True

    if pItemTblData.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_MAIN_WEAPON_OFF:
        return True

    return False

def Logic_IsCostumeItem(pItemTblData) -> "RwBool":
    if not pItemTblData:
        return False

    if pItemTblData.byEquip_Type == EQUIP_TYPE_COSTUME:
        return True

    return False

def Logic_IsHideCostumeItem(wHideBigFlags, pData) -> "RwBool":
    if not pData:
        return False

    pPLItem = pData

    if pPLItem == None:
        return False

    eSlotType = pPLItem.GetEquipSlotType()

    if eSlotType == ITEM_EQUIP_HEAD:
        if wHideBigFlags & eCBSTS_HEAD:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_FACE:
        if wHideBigFlags & eCBSTS_FACE:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_JACKET:
        if wHideBigFlags & eCBSTS_JACKET:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_PANTS:
        if wHideBigFlags & eCBSTS_PANTS:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_BOOTS:
        if wHideBigFlags & eCBSTS_BOOTS:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_TWO_HAND:
        if wHideBigFlags & eCBSTS_TWO_HAND:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_R_EYE:
        if wHideBigFlags & eCBSTS_SCOUTER_AT_EYE:
            return True

        return False
    elif eSlotType == ITEM_EQUIP_R_HAND:
        return False
    elif eSlotType == ITEM_EQUIP_L_HAND:
        return False
    elif eSlotType == ITEM_EQUIP_BACK:
        # if (wHideBigFlags & eCBSTS_SUB_WEAPON_BACK)
        # return TRUE;

        return False
    elif eSlotType == ITEM_EQUIP_MASK:
        return False
    elif eSlotType == ITEM_EQUIP_USER_MOVE1:
        return False
    elif eSlotType == ITEM_EQUIP_SCOUTER:
        if wHideBigFlags & eCBSTS_SCOUTER_AT_EYE:
            return True

        return False

    return False

def Logic_IsCanSellItem(pITEM_TBLDAT) -> "RwBool":
    NTL_ASSERT( pITEM_TBLDAT, "Logic_IsCanSellItem, Invalid pointer sITEM_TBLDAT" )

    if pITEM_TBLDAT:
        if pITEM_TBLDAT.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_SELL_FORBIDDEN:
            return False

        if pITEM_TBLDAT.byEquip_Type == EQUIP_TYPE_COSTUME:
            return False

    return True

def Logic_IsCanSellItem(pSobItemAttr) -> "RwBool":
    NTL_ASSERT( pSobItemAttr, "Logic_IsCanSellItem, Invalid pointer CNtlSobItemAttr" )

    if pSobItemAttr:
        if not pSobItemAttr.IsNeedToIdentify():
            if not Logic_IsCanSellItem( pSobItemAttr.GetItemTbl() ):
                return False

            if pSobItemAttr.GetDurationType() != eDURATIONTYPE_NORMAL:
                return False

            if pSobItemAttr.GetGrade() > 0:
                return False

    return True

def Logic_IsCanSellItem(pItemProfile) -> "RwBool":
    NTL_ASSERT( pItemProfile, "Logic_IsCanSellItem, Invalid pointer sITEM_PROFILE" )

    if pItemProfile:
        if not pItemProfile.bNeedToIdentify:
            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemData = sITEM_TBLDAT( pItemTbl.FindData( pItemProfile.tblidx ) )

            if not Logic_IsCanSellItem( pItemData ):
                return False

            if pItemProfile.byDurationType != eDURATIONTYPE_NORMAL:
                return False

    return True

def Logic_IsCanDiscardItem(pITEM_TBLDAT) -> "RwBool":
    NTL_ASSERT(pITEM_TBLDAT, "Logic_IsCanDiscardItem, Invalid pointer sITEM_TBLDAT")

    if pITEM_TBLDAT:
        if pITEM_TBLDAT.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_DELETE_FORBIDDEN:
            return False


    return True

def Logic_IsCanDiscardItem(pSobItemAttr) -> "RwBool":
    NTL_ASSERT(pSobItemAttr, "Logic_IsCanDiscardItem, Invalid pointer CNtlSobItemAttr")

    if pSobItemAttr:
        if not pSobItemAttr.IsNeedToIdentify():
            if not Logic_IsCanDiscardItem(pSobItemAttr.GetItemTbl()):
                return False

    return True

def Logic_IsCanDiscardItem(pItemProfile) -> "RwBool":
    NTL_ASSERT(pItemProfile, "Logic_IsCanDiscardItem, Invalid pointer sITEM_PROFILE")

    if pItemProfile:
        if not pItemProfile.bNeedToIdentify:
            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemData = sITEM_TBLDAT(pItemTbl.FindData(pItemProfile.tblidx))

            if not Logic_IsCanDiscardItem(pItemData):
                return False

    return True

def Logic_IsCanUserTradeItem(pITEM_TBLDAT) -> "RwBool":
    NTL_ASSERT(pITEM_TBLDAT, "Logic_IsCanUserTradeItem, Invalid pointer")

    if pITEM_TBLDAT:
        if pITEM_TBLDAT.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_TRADE_FORBIDDEN:
            return False

    return True

def Logic_IsCanUserTradeItem(pSobItemAttr) -> "RwBool":
    NTL_ASSERT( pSobItemAttr, "Logic_IsCanUserTradeItem, Invalid pointer CNtlSobItemAttr" )

    if pSobItemAttr:
        if not pSobItemAttr.IsNeedToIdentify() and pSobItemAttr.GetRestrictState() != ITEM_RESTRICT_STATE_TYPE_SEAL:
            if not Logic_IsCanUserTradeItem( pSobItemAttr.GetItemTbl() ):
                return False

            if pSobItemAttr.GetDurationType() != eDURATIONTYPE_NORMAL:
                return False

            if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
                return False


    return True

def Logic_IsCanUserTradeItem(pItemProfile) -> "RwBool":
    NTL_ASSERT( pItemProfile, "Logic_IsCanUserTradeItem, Invalid pointer sITEM_PROFILE" )

    if not pItemProfile:
        return False

    if not pItemProfile.bNeedToIdentify:
        pItemTbl = API_GetTableContainer().GetItemTable()
        pItemData = sITEM_TBLDAT( pItemTbl.FindData( pItemProfile.tblidx) )

        if not Logic_IsCanUserTradeItem( pItemData ):
            return False

        if pItemProfile.byDurationType != eDURATIONTYPE_NORMAL:
            return False

    return True

def Logic_IsCanUserAuctionItem(pSobItemAttr) -> "RwBool":
    NTL_ASSERT(pSobItemAttr, "Logic_IsCanUserAuctionItem, Invalid pointer CNtlSobItemAttr")

    if not pSobItemAttr:
        return False

    if pSobItemAttr.IsNeedToIdentify():
        return False

    if not Logic_IsCanUserTradeItem(pSobItemAttr.GetItemTbl()):
        return False

    if pSobItemAttr.GetDurationType() != eDURATIONTYPE_NORMAL:
        return False

    if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        return False


    return True

def Logic_IsCanSaveWarehouse(pITEM_TBLDAT) -> "RwBool":
    NTL_ASSERT( pITEM_TBLDAT, "Logic_IsCanSaveWarehouse, Invalid pointer sITEM_TBLDAT" )

    if pITEM_TBLDAT:
        if pITEM_TBLDAT.wFunction_Bit_Flag & ITEM_FUNC_BIT_FLAG_STORE_FORBIDDEN:
            return False

    return True

def Logic_IsCanSaveWarehouse(pSobItemAttr) -> "RwBool":
    NTL_ASSERT( pSobItemAttr, "Logic_IsCanSaveWarehouse, Invalid pointer CNtlSobItemAttr" )

    if pSobItemAttr:
        if not pSobItemAttr.IsNeedToIdentify():
            if not Logic_IsCanSaveWarehouse( pSobItemAttr.GetItemTbl() ):
                return False

            if pSobItemAttr.GetDurationType() != eDURATIONTYPE_NORMAL:
                return False

    return True

def Logic_IsCanSaveWarehouse(pItemProfile) -> "RwBool":
    NTL_ASSERT( pItemProfile, "Logic_IsCanSaveWarehouse, Invalid pointer sITEM_PROFILE" )

    if pItemProfile:
        if not pItemProfile.bNeedToIdentify:
            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemData = sITEM_TBLDAT( pItemTbl.FindData( pItemProfile.tblidx ) )

            if not Logic_IsCanSaveWarehouse( pItemData ):
                return False

            if pItemProfile.byDurationType != eDURATIONTYPE_NORMAL:
                return False

    return True

def Logic_IsCanSaveCommonWarehouse(pITEM_TBLDAT) -> "RwBool":
    NTL_ASSERT( pITEM_TBLDAT, "Logic_IsCanSaveCommonWarehouse, Invalid pointer sITEM_TBLDAT" )

    if pITEM_TBLDAT:
        if not Logic_IsCanSaveWarehouse( pITEM_TBLDAT ):
            return False

        if pITEM_TBLDAT.byItem_Type == ITEM_TYPE_DRAGONBALL:
            return False


    return True

def Logic_IsCanSaveCommonWarehouse(pSobItemAttr) -> "RwBool":
    NTL_ASSERT( pSobItemAttr, "Logic_IsCanSaveCommonWarehouse, Invalid pointer CNtlSobItemAttr" )

    if pSobItemAttr:
        if not pSobItemAttr.IsNeedToIdentify():
            if not Logic_IsCanSaveCommonWarehouse( pSobItemAttr.GetItemTbl() ):
                return False

            if pSobItemAttr.GetDurationType() != eDURATIONTYPE_NORMAL:
                return False

    return True

def Logic_IsCanSaveCommonWarehouse(pItemProfile) -> "RwBool":
    NTL_ASSERT( pItemProfile, "Logic_IsCanSaveCommonWarehouse, Invalid pointer sITEM_PROFILE" )

    if pItemProfile:
        if not pItemProfile.bNeedToIdentify:
            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemData = sITEM_TBLDAT( pItemTbl.FindData( pItemProfile.tblidx ) )

            if not Logic_IsCanSaveCommonWarehouse( pItemData ):
                return False

            if pItemProfile.byDurationType != eDURATIONTYPE_NORMAL:
                return False

    return True

def Logic_IsTimeLimitItem(pItemAttr) -> "RwBool":
    if pItemAttr:
        if pItemAttr.GetDurationType():
            return True

    return False

def Logic_IsTimeLimitItem(pItemProfile) -> "RwBool":
    if pItemProfile:
        if pItemProfile.byDurationType:
            return True

    return False

def Logic_IsTimeLimitItem(pITEM_TBLDAT) -> "RwBool":
    if pITEM_TBLDAT:
        if pITEM_TBLDAT.byDurationType:
            return True

    return False

def Logic_GetCountEmptySlotofBag() -> "RwInt32":
    iEmptySlot = 0
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hHandle = pInventory.GetBagItem(i)

        if hHandle == INVALID_SERIAL_ID:
            continue

        pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hHandle))
        if not pSobItem:
            DBO_FAIL("Not exist sob item of handle : " << hHandle)
            continue

        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

        for k in range(0, pITEM_TBLDAT.byBag_Size):
            pChildItem = pSobItem.GetChildItem(k)

            if not pChildItem:
                iEmptySlot += 1

    return iEmptySlot

def Logic_GetFirstEmptySlot_of_Bag(uiBagIndex, hBagHandle, uiSlot_of_bag) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pInventory = pAvatar.GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hHandle = pInventory.GetBagItem(i)

        if hHandle == INVALID_SERIAL_ID:
            continue

        pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hHandle))
        if not pSobItem:
            DBO_FAIL("Not exist sob item of handle : " << hHandle)
            continue

        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

        for k in range(0, pITEM_TBLDAT.byBag_Size):
            pChildItem = pSobItem.GetChildItem(k)

            if not pChildItem:
                uiBagIndex = i
                hBagHandle = hHandle
                uiSlot_of_bag = k

                return

    uiBagIndex = INVALID_INDEX
    hBagHandle = INVALID_SERIAL_ID
    uiSlot_of_bag = INVALID_INDEX

def Logic_GetFirstEmptySlot_of_Warehouse(byWarehouseIndex, hWarehouseHandle, bySlot_of_warehouse) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pWarehouse = pAvatar.GetWarehouse()

    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        hHandle = pWarehouse.GetSlotSerailID(i)

        if hHandle == INVALID_SERIAL_ID:
            continue


        pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hHandle))
        if not pSobItem:
            DBO_FAIL("Not exist sob item of handle : " << hHandle)
            continue

        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

        for k in range(0, pITEM_TBLDAT.byBag_Size):
            pChildItem = pSobItem.GetChildItem(k)

            if not pChildItem:
                byWarehouseIndex = i
                hWarehouseHandle = hHandle
                bySlot_of_warehouse = k

                return

    byWarehouseIndex = INVALID_BYTE
    hWarehouseHandle = INVALID_SERIAL_ID
    bySlot_of_warehouse = INVALID_BYTE

def Logic_FindWarehouseItem(hItem, byWarehouseIndex, bySlot_of_warehouse) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pWarehouse = pAvatar.GetWarehouse()

    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        hHandle = pWarehouse.GetSlotSerailID(i)

        if hHandle == INVALID_SERIAL_ID:
            continue


        pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hHandle))
        if not pSobItem:
            DBO_FAIL("Not exist sob item of handle : " << hHandle)
            return False

        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

        for k in range(0, pITEM_TBLDAT.byBag_Size):
            pChildItem = pSobItem.GetChildItem(k)

            if not pChildItem:
                continue

            if pChildItem.GetSerialID() == hItem:
                byWarehouseIndex = i
                bySlot_of_warehouse = k
                return True

    return False

def Logic_GetFirstEmptySlot_of_GuildWarehouse(byGuildWarehouseIndex, bySlot_of_GuildWarehouse) -> None:
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pGuildWarehouse = pAvatar.GetGuildWarehouse()

    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        for k in range(0, NTL_MAX_GUILD_ITEM_SLOT):
            pGuildWarehouseSlot = pGuildWarehouse.GetItem(i, k)

            if not pGuildWarehouseSlot:
                continue

            if pGuildWarehouseSlot.hHandle != INVALID_SERIAL_ID:
                continue

            byGuildWarehouseIndex = i
            bySlot_of_GuildWarehouse = k
            return

    byGuildWarehouseIndex = INVALID_BYTE
    bySlot_of_GuildWarehouse = INVALID_BYTE

def Logic_GetFirstEmptyScouterSlot() -> "RwUInt8":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return INVALID_BYTE

    pInventory = pAvatar.GetInventory()
    hHandle = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER)

    if hHandle == INVALID_SERIAL_ID:
        return INVALID_BYTE

    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hHandle))
    if not pSobItem:
        DBO_FAIL("Not exist sob item of handle : " << hHandle)
        return INVALID_BYTE

    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

    pChildItem: "CNtlSobItem" = None
    for i in range(0, pITEM_TBLDAT.byBag_Size):
        pChildItem = pSobItem.GetChildItem(i)

        if not pChildItem:
            return i

    return INVALID_BYTE

def Logic_FirstItem_in_Bag(index) -> "SERIAL_HANDLE":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return INVALID_SERIAL_ID

    pInventory = pAvatar.GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBagHandle = pInventory.GetBagItem(i)
        if hBagHandle == INVALID_SERIAL_ID:
            continue

        pSobBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagHandle ) )
        if not pSobBagItem:
            DBO_FAIL("Not exist sob item of handle : " << hBagHandle)
            return INVALID_SERIAL_ID

        pSobBagItemAttr = CNtlSobItemAttr( pSobBagItem.GetSobAttr() )
        pBagITEM_TBLDAT = pSobBagItemAttr.GetItemTbl()


        # ���� �ȿ� ���� ��ϵ� ����� ���� ������ ������ �����.
        for k in range(0, pBagITEM_TBLDAT.byBag_Size):
            pSobItem = pSobBagItem.GetChildItem(k)
            if not pSobItem:
                continue

            pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )

            if pSobItemAttr.IsNeedToIdentify():
                continue

            pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

            if pITEM_TBLDAT.tblidx == index:
                return pSobItem.GetSerialID()

    return INVALID_SERIAL_ID

def Logic_ExistScouterEffect(nEffectCode) -> "bool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pInventory = pAvatar.GetInventory()
    hScouterSerial = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER)
    if hScouterSerial == INVALID_SERIAL_ID:
        return False

    pScouterItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hScouterSerial))
    if not pScouterItem:
        return False

    pScouterItemAttr = CNtlSobItemAttr(pScouterItem.GetSobAttr())
    pITEM_TBLDAT = pScouterItemAttr.GetItemTbl()
    if not pITEM_TBLDAT:
        DBO_FAIL("pITEM_TBLDAT is Must be Present" )
        return False

    pOptionTbldat = API_GetTableContainer().GetItemOptionTable().FindData(pITEM_TBLDAT.Item_Option_Tblidx)
    if not pOptionTbldat:
        return False

    for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
        effectcode = API_GetTableContainer().GetSystemEffectTable().GetEffectCodeWithTblidx(pOptionTbldat.system_Effect[i])
        if effectcode == INVALID_SYSTEM_EFFECT_CODE:
            return False

        if effectcode == nEffectCode:
            return True

    return False

def Logic_IsValidScouterEquipped(bShowByDefault) -> "bool":
    bShowName = bShowByDefault

    if bShowName == False:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if pAvatar:
            pInventory = pAvatar.GetInventory()
            hScouterSerial = pInventory.GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER)

            if hScouterSerial != INVALID_SERIAL_ID:
                pItem = Logic_GetItemSobAttrFromSobSerial(hScouterSerial)
                if pItem:
                    return (pItem.GetDur() > 0) ? True : False

        return False

    return bShowName

def Logic_GetItemSystemEffectValue(idxItem, uiSystemEffect) -> "RwReal":
    pITEM_TBLDAT = API_GetTableContainer().GetItemTable().FindData(idxItem)
    if not pITEM_TBLDAT:
        return 0.

    return Logic_GetItemSystemEffectValue(pITEM_TBLDAT, uiSystemEffect)

def Logic_GetItemSystemEffectValue(pITEM_TBLDAT, uiSystemEffect) -> "RwReal":
    if not pITEM_TBLDAT:
        DBO_WARNING_MESSAGE("Logic_GetItemSystemEffectValue, Invalid item table")
        return 0.

    pUSE_ITEM_TBLDAT = API_GetTableContainer().GetUseItemTable().FindData(pITEM_TBLDAT.Use_Item_Tblidx)
    if not pUSE_ITEM_TBLDAT:
        DBO_WARNING_MESSAGE("Logic_GetItemSystemEffectValue, Not exist USE_ITEM_TABLE of index : " << pITEM_TBLDAT.Use_Item_Tblidx)
        return 0.

    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
        pSYSTEM_EFFECT_TBLDAT = API_GetTableContainer().GetSystemEffectTable().FindData(pUSE_ITEM_TBLDAT.aSystem_Effect[i])
        if not pSYSTEM_EFFECT_TBLDAT:
            continue

        # pSYSTEM_EFFECT_TBLDAT->effectCode占쏙옙 占쏙옙占쏙옙 NtlSystemEffect.h占쏙옙 占쏙옙占실되억옙 占쌍댐옙
        if pSYSTEM_EFFECT_TBLDAT.effectCode == uiSystemEffect:
            return pUSE_ITEM_TBLDAT.aSystem_Effect_Value[i]

    return 0.


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# actor math logic
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_InFollowRange(pActor, pTarActor, fFollowRange) -> "RwBool":
    if pActor == None:
        return False

    if pTarActor == None:
        return False

    vPos = pActor.GetPosition()
    vDestPos = pTarActor.GetPosition()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)
    fCurrLen = RwV3dLength(vDir)

    if fCurrLen <= fFollowRange:
        return True

    return False

def Logic_InFollowRange(pActor, v3TargetPos, fFollowRange) -> "RwBool":
    if pActor == None:
        return False

    vPos = pActor.GetPosition()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, v3TargetPos, vPos)
    fCurrLen = RwV3dLength(vDir)

    if fCurrLen <= fFollowRange:
        return True

    return False

def Logic_CanActorCommunity(pActor, pTarActor, fFollowRange) -> "RwBool":
    if pActor == None:
        return False

    if pTarActor == None:
        return False

    #if(Logic_IsVehicleDriver(pActor)) // by daneos: so we can "talk" with objects like area revealer while on vehicle
    #	return FALSE;

    if SLCLASS_VEHICLE == pActor.GetClassID():
        return False

    vPos = pActor.GetPosition()
    vDestPos = pTarActor.GetPosition()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)
    fCurrLen = RwV3dLength(vDir)

    if fCurrLen <= fFollowRange:
        return True

    if fabs( fCurrLen - fFollowRange) < NTL_MAX_MERCHANT_DISTANCE_EXTRA:
        return True

    return False

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# actor world presenation coordinate
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

CHAR_COLLISION_LINE_FRONT_OFFSET = 0.5
CHAR_COLLISION_LINE_HEIGHT_OFFSET = 0.3
CHAR_COLLISION_LINE_LIMIT_HEIGHT = 0.9
CHAR_COLLISION_LINE_COUNT = 4
CHAR_COLLISION_LINE_JUMP_INDEX = 3

VEHICLE_COLLISION_LINE_FRONT_OFFSET = 0.5
VEHICLE_COLLISION_LINE_HEIGHT_OFFSET = 0.3
VEHICLE_COLLISION_LINE_LIMIT_HEIGHT = 0.9
VEHICLE_COLLISION_LINE_COUNT = 4
VEHICLE_COLLISION_LINE_JUMP_INDEX = 3

@dataclass  # was a struct
class _SCharCollisionBrief:
    self.fCharWidth: "RwReal" = None
    self.fCharHeight: "RwReal" = None
    self.fCharDepth: "RwReal" = None
    self.fCharHalfWidth: "RwReal" = None
    self.fCharHalfHeight: "RwReal" = None
    self.fCharHalfDepth: "RwReal" = None
    self.fInterval: "RwReal" = None
    self.vCharCurrPos: "RwV3d" = None
    self.vCharDestPos: "RwV3d" = None
    self.vCharFront: "RwV3d" = None
    self.vCharRight: "RwV3d" = None
    self.fCollDist: "RwReal" = None
    self.vCollPos: "RwV3d" = None
    self.vCollNormal: "RwV3d" = None
    self.vAdjustCollPos: "RwV3d" = None  # char 占싱듸옙 占쏙옙占썩에 占쏙옙占쏙옙 collisin position占쏙옙 占쏙옙占쏙옙占싼댐옙.
    self.bCollRecursive: "RwBool" = None
    self.vNewPos: "RwV3d" = None
    self.bCollMoveImPossible: "RwBool" = None  # �浹�� �ߴµ�, ������� �̵��� �� ���� ���.
    self.bCollJump: "RwBool" = None  # ������ �ؼ� ���� �浹���� ���
    self.pCollPLEntity: "CNtlPLEntity" = None

g_bColliSlantCheck = True
g_SlippingCheck = True

g_sColliBrief: "SCharCollisionBrief" = None

def Logic_GetWorldHeight(pPos, sHStuff, pNormal=None*/) -> "RwBool":
    sHStuff.bWaterAttr = False

    bReady: "RwBool" = None
    bReady = GetSceneManager().GetWorldHeight(pPos, sHStuff.fWorldHeight, pNormal)
    sHStuff.fFinialHeight = sHStuff.fWorldHeight

    if not bReady:
        return False

    sHStuff.fWaterHeight = GetSceneManager().GetWorldWaterHeight(*pPos)
    if sHStuff.fWaterHeight > sHStuff.fWorldHeight:
        sHStuff.bWaterAttr = True
        sHStuff.fFinialHeight = sHStuff.fWaterHeight

    #
    # DWORD dwAttr = GetSceneManager()->GetWorldNormalAttribute(*pPos);
    # if(dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_SWIM)
    # {
    # sHStuff.bWaterAttr = TRUE;
    # sHStuff.fWaterHeight = GetSceneManager()->GetWorldWaterHeight(*pPos);
    # if(sHStuff.fWaterHeight > sHStuff.fWorldHeight)
    # sHStuff.fFinialHeight = sHStuff.fWaterHeight;
    # }

    return True

def Logic_ProcWorldLight(pActor, vPos) -> None:
    if not pActor:
        return

    pSobProxy = pActor.GetSobProxy()

    # vPos占쏙옙 ShadowProperty占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占승댐옙.
    bIsInShadow = GetNtlPLOptionManager().GetTerrainShadow() and (GetSceneManager().GetWorldNormalAttribute(vPos) & DBO_WORLD_ATTR_GROUP_FLAG_WORLD_SHADOW)

    if bIsInShadow and CNtlPLGlobal.m_pWHEntity and CNtlPLGlobal.m_pWHEntity.GetClassType() == PLENTITY_OBJECT:
        # pActor�� Object ���� �ְ� SelfShadow(FALSE)��� Shadow�� �������� �ʴ´�.
        pPLObject = CNtlPLObject(CNtlPLGlobal.m_pWHEntity)
        if not (pPLObject.GetFlags() & NTL_PLEFLAG_SHADOW_PROP):
            if not pPLObject.GetEnableGenShadowMap():
                bIsInShadow = False

    rgba: "RwRGBA" = None
    GetSceneManager().GetWorldLightColor(vPos, rgba, bIsInShadow)
    pSobProxy.EnableWorldLight(True, rgba.red, rgba.green, rgba.blue)

def Logic_GetWorldHeight(pActor, pPos, sHStuff, pNormal=None*/) -> "RwBool":
    if not pActor:
        return False

    sHStuff.bWaterAttr = False

    bReady = GetSceneManager().GetWorldHeight(pPos, sHStuff.fWorldHeight, pNormal)
    sHStuff.fFinialHeight = sHStuff.fWorldHeight

    if not bReady:
        sHStuff.fFinialHeight = pPos.y
        return False

    # An object flying along a terrain curvature.
    if pActor.GetFlags() & SLFLAG_NOT_WORLD_HEIGHT_CHECK:
        sHStuff.fFinialHeight = pPos.y

        Logic_ProcWorldLight(pActor, *pPos)

        return True

    if pActor.GetFlags() & SLFLAG_CAN_SWIMMING:
        sHStuff.fWaterHeight = GetSceneManager().GetWorldWaterHeight(*pPos)

        if sHStuff.fWaterHeight > sHStuff.fWorldHeight:
            sHStuff.bWaterAttr = True
            fOffset = Logic_GetSwimmingOffset(pActor)

            if sHStuff.fWaterHeight > sHStuff.fWorldHeight + fOffset:
                sHStuff.fFinialHeight = sHStuff.fWaterHeight - fOffset

    Logic_ProcWorldLight(pActor, *pPos)

    #
    # DWORD dwAttr = GetSceneManager()->GetWorldNormalAttribute(*pPos);
    #
    # if(dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_SWIM)
    # {
    # sHStuff.bWaterAttr		= TRUE;
    # RwReal fOffset			= Logic_GetSwimmingOffset(pActor);
    # sHStuff.fWaterHeight	= GetSceneManager()->GetWorldWaterHeight(*pPos);
    #
    # if(sHStuff.fWaterHeight > sHStuff.fWorldHeight + fOffset)
    # {
    # sHStuff.fFinialHeight = sHStuff.fWaterHeight - fOffset;
    # }
    # }

    return True


def Logic_GetWorldSlop(pActor, vPos, vDir, fDepth, vCurPos, vCurSlop, fUpThreshold=30.*/, fDownThreshold=30.*/) -> None:
    if not pActor:
        return

    fWorldHeight: "RwReal" = None

    fPLHeight = pActor.GetSobProxy().GetPLEntityHeight()

    vBeginPos = vPos; vBeginPos.y = pActor.GetPosition().y + fPLHeight
    GetSceneManager().GetWorldHeight( vBeginPos, fWorldHeight, None)
    vBeginPos.y = fWorldHeight

    vEndPos = vPos + vDir * fDepth; vEndPos.y = pActor.GetPosition().y + fPLHeight
    GetSceneManager().GetWorldHeight( vEndPos, fWorldHeight, None)
    vEndPos.y = fWorldHeight

    vCurSlop = vEndPos - vBeginPos
    if RwV3dNormalize( vCurSlop, vCurSlop ) < 0.00001:
        vCurPos = vBeginPos
        vCurSlop = vDir

        Logic_ProcWorldLight( pActor, vCurPos )

        return

    fUpThreshodTheta = fUpThreshold * rwPI / 180.
    fDownThreshodTheta = fDownThreshold * rwPI / 180.

    if vCurSlop.y < -0.9999:
        vCurSlop.y = -1.
    if vCurSlop.y > 0.9999:
        vCurSlop.y = 1.

    fCurTheta = RwASin( vCurSlop.y )

    if fCurTheta >= 0.:
        if fCurTheta > fUpThreshodTheta:
            vCurSlop.y = RwSin( fUpThreshodTheta )

            if RwV3dNormalize( vCurSlop, vCurSlop ) < 0.00001:
                vCurPos = vBeginPos
                vCurSlop = vDir

                Logic_ProcWorldLight( pActor, vCurPos )

                return
    else:
        fCurTheta *= -1.

        if fCurTheta > fDownThreshodTheta:
            vCurSlop.y = -RwSin( fDownThreshodTheta )

            if RwV3dNormalize( vCurSlop, vCurSlop ) < 0.00001:
                vCurPos = vBeginPos
                vCurSlop = vDir

                Logic_ProcWorldLight( pActor, vCurPos )

                return

    vCurPos = vBeginPos

    fWeightValue = fabs( vBeginPos.y - vEndPos.y ) / 2.
    fSlopHeight = (vBeginPos.y + vEndPos.y) / 2. + fWeightValue
    fWaterHeight = GetSceneManager().GetWorldWaterHeight( vCurPos )
    if fWaterHeight < fSlopHeight:
        vCurPos.y = fSlopHeight
    else:
        vCurPos.y = fWaterHeight

    Logic_ProcWorldLight( pActor, vCurPos )

def Logic_GetWorldSlopForVehicle(pActor, vPos, vDir, fDepth, vCurPos, vCurSlop, fUpThreshold=30.*/, fDownThreshold=30.*/) -> None:
    if not pActor:
        return

    vBeginPos = vPos
    m_sSrcHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight( vBeginPos, m_sSrcHStuff )
    vBeginPos.y = m_sSrcHStuff.fFinialHeight

    vEndPos = vPos + vDir * fDepth
    m_sDestHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight( vEndPos, m_sDestHStuff )
    vEndPos.y = m_sDestHStuff.fFinialHeight

    vCurSlop = vEndPos - vBeginPos
    if RwV3dNormalize( vCurSlop, vCurSlop ) < 0.00001:
        vCurPos = vPos
        vCurSlop = vDir

        Logic_ProcWorldLight( pActor, vCurPos )

        return

    fUpThreshodTheta = fUpThreshold * rwPI / 180.
    fDownThreshodTheta = fDownThreshold * rwPI / 180.

    if vCurSlop.y < -0.9999:
        vCurSlop.y = -1.
    if vCurSlop.y > 0.9999:
        vCurSlop.y = 1.

    fCurTheta = RwASin( vCurSlop.y )

    if fCurTheta >= 0.:
        if fCurTheta > fUpThreshodTheta:
            vRotSrcDir = vEndPos - vBeginPos
            vRotSrcDir.y = 0.
            if RwV3dNormalize( vRotSrcDir, vRotSrcDir ) < 0.0001:
                vCurPos = vPos
                vCurSlop = vDir

                Logic_ProcWorldLight( pActor, vCurPos )

                return

            vCross: "RwV3d" = None
            RwV3dCrossProduct( vCross, vRotSrcDir, YAxis )
            RwV3dNormalize( vCross, vCross )

            quat: "RtQuat" = None
            RtQuatRotate( quat, vCross, fUpThreshodTheta, rwCOMBINEREPLACE )

            matRot: "RwMatrix" = None
            RtQuatConvertToMatrix( quat, matRot )

            RwV3dTransformPoint( vCurSlop, vRotSrcDir, matRot )
    else:
        fCurTheta *= -1.

        if fCurTheta > fDownThreshodTheta:
            vRotSrcDir = vEndPos - vBeginPos
            vRotSrcDir.y = 0.
            if RwV3dNormalize( vRotSrcDir, vRotSrcDir ) < 0.0001:
                vCurPos = vPos
                vCurSlop = vDir

                Logic_ProcWorldLight( pActor, vCurPos )

                return

            vCross: "RwV3d" = None
            RwV3dCrossProduct( vCross, vRotSrcDir, &-YAxis )
            RwV3dNormalize( vCross, vCross )

            quat: "RtQuat" = None
            RtQuatRotate( quat, vCross, fUpThreshodTheta, rwCOMBINEREPLACE )

            matRot: "RwMatrix" = None
            RtQuatConvertToMatrix( quat, matRot )

            RwV3dTransformPoint( vCurSlop, vRotSrcDir, matRot )

    vCurPos = vBeginPos

    Logic_ProcWorldLight( pActor, vCurPos )

def Logic_GetSwimmingOffset(pActor) -> "RwReal":
    SWIM_OFFSET_ADULT = 1.48
    SWIM_OFFSET_CHILD = 0.69
    SWIM_OFFSET_CHILD_HUMAN_MALE = 0.77
    SWIM_OFFSET_CHILD_HUMAN_FEMALE = 0.82


    if not pActor:
        return 0.

    uiClassID = pActor.GetClassID()
    if not (uiClassID == SLCLASS_AVATAR or uiClassID == SLCLASS_PLAYER):
        return 0.0

    fOffset = 0.0
    pPlayerAttr = CNtlSobPlayerAttr( pActor.GetSobAttr() )
    if pPlayerAttr.IsAdult():
        fOffset = SWIM_OFFSET_ADULT
    else:
        if pPlayerAttr.GetRace() == RACE_HUMAN:
            fOffset = pPlayerAttr.GetGender() == GENDER_MALE ? SWIM_OFFSET_CHILD_HUMAN_MALE : SWIM_OFFSET_CHILD_HUMAN_FEMALE
        elif pPlayerAttr.GetRace() == RACE_MAJIN and Logic_IsTransform(pActor):
            # 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏘른占쏙옙 Offset占쏙옙 占쏙옙占쏙옙占쌔억옙占싼댐옙.
            fOffset = SWIM_OFFSET_ADULT
        else:
            fOffset = SWIM_OFFSET_CHILD

    return fOffset * pActor.GetSobProxy().GetScale()

def Logic_GetSwimmingHeight(pActor, pPos) -> "RwReal":
    if not pActor:
        return 0.

    sHStuff: "SWorldHeightStuff" = None

    bReady = GetSceneManager().GetWorldHeight(pPos, sHStuff.fWorldHeight, None)
    if not bReady:
        return pPos.y

    #	DWORD dwAttr = GetSceneManager()->GetWorldNormalAttribute(*pPos);
    #	if( !(dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_SWIM) )
    #		return sHStuff.fWorldHeight;

    fOffset = Logic_GetSwimmingOffset(pActor)
    sHStuff.fWaterHeight = GetSceneManager().GetWorldWaterHeight(*pPos)

    if sHStuff.fWaterHeight < sHStuff.fWorldHeight:
        return sHStuff.fWorldHeight

    return sHStuff.fWaterHeight - fOffset

def Logic_IsSwimmingActor(pActor, pPos, sHStuff) -> "RwBool":
    if not pActor:
        return False

    sHStuff.bWaterAttr = False

    if not (pActor.GetFlags() & SLFLAG_CAN_SWIMMING):
        return False

    if pActor.GetFlags() & SLFLAG_NOT_WORLD_HEIGHT_CHECK:
        return False

    #	DWORD dwAttr = GetSceneManager()->GetWorldNormalAttribute(*pPos);
    #	if( !(dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_SWIM) )
    #		return FALSE;

    if not GetSceneManager().GetWorld().GetWorldReady():
        return False

    sHStuff.bWaterAttr = True
    GetSceneManager().GetWorldHeight(pPos, sHStuff.fWorldHeight, None)
    sHStuff.fFinialHeight = sHStuff.fWorldHeight

    fOffset = Logic_GetSwimmingOffset(pActor)
    sHStuff.fWaterHeight = GetSceneManager().GetWorldWaterHeight(*pPos)

    if pActor.IsAirMode():
        pass  # TODO(snake): port the rest of this
        # do nothing
    else:
        if sHStuff.fWaterHeight > sHStuff.fWorldHeight + fOffset:
            sHStuff.fFinialHeight = sHStuff.fWaterHeight - fOffset
            return True

    return False

def Logic_IsSwimming(pActor, pPos, fWorldHeight, fWaterHeight) -> "RwBool":
    if not pActor:
        return False

    if not (pActor.GetFlags() & SLFLAG_CAN_SWIMMING):
        return False

    if pActor.GetFlags() & SLFLAG_NOT_WORLD_HEIGHT_CHECK:
        return False

    #	DWORD dwAttr = GetSceneManager()->GetWorldNormalAttribute(*pPos);
    #	if( !(dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_SWIM) )
    #		return FALSE;

    fOffset = Logic_GetSwimmingOffset(pActor)

    if fWaterHeight > fWorldHeight + fOffset:
        return True

    return False

def Logic_GetCameraPos(pCamera) -> "RwV3d":
    if not pCamera:
        return &g_v3Default

    return &RwCameraGetFrame(pCamera).modelling.pos

def Logic_GetCameraAt(pCamera) -> "RwV3d":
    if not pCamera:
        return &g_v3Default

    return &RwCameraGetFrame(pCamera).modelling.at

def Logic_GetCameraUp(pCamera) -> "RwV3d":
    if not pCamera:
        return &g_v3Default

    return &RwCameraGetFrame(pCamera).modelling.up

def Logic_CharacterCollisionBriefAssign(pActor, pDestPos, pCollBrief) -> None:
    if not pActor or not pDestPos or not pCollBrief:
        return

    pSobProxy = pActor.GetSobProxy()

    pCollBrief.fCharWidth = pSobProxy.GetPLEntityWidth() + 0.3
    pCollBrief.fCharHeight = pSobProxy.GetPLEntityHeight()
    pCollBrief.fCharDepth = pSobProxy.GetPLEntityDepth() + 0.3

    pCollBrief.fCharHalfWidth = pCollBrief.fCharWidth/2.0
    pCollBrief.fCharHalfHeight = pCollBrief.fCharHeight/2.0
    pCollBrief.fCharHalfDepth = pCollBrief.fCharDepth/2.0

    pCollBrief.vCharCurrPos = pActor.GetPosition()
    RwV3dAssignMacro(pCollBrief.vCharDestPos, pDestPos)

    pCollBrief.bCollRecursive = False
    pCollBrief.bCollMoveImPossible = False

    pCollBrief.pCollPLEntity = None

def Logic_GetCharacterCollisionAxis(fInterval, pCollBrief) -> None:
    if not pCollBrief:
        return

    RwV3dSubMacro(pCollBrief.vCharFront,pCollBrief.vCharDestPos, pCollBrief.vCharCurrPos)
    pCollBrief.vCharFront.y = 0.0
    pCollBrief.fInterval = pCollBrief.fCharHalfDepth + fInterval
    #pCollBrief->fInterval = RwV3dLength(&pCollBrief->vCharFront) + pCollBrief->fCharHalfDepth + CHAR_COLLISION_LINE_FRONT_OFFSET;

    RwV3dNormalize(pCollBrief.vCharFront, pCollBrief.vCharFront)
    RwV3dCrossProduct(pCollBrief.vCharRight, pCollBrief.vCharFront, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(pCollBrief.vCharRight, pCollBrief.vCharRight)

def Logic_GetCharacterCollisionBBox(pBox, pCollBrief) -> None:
    if not pBox or not pCollBrief:
        return

    vBoxVertex = [None] * 2  # was RwV3d[2]

    pPos = &pCollBrief.vCharCurrPos
    pFront = &pCollBrief.vCharFront
    pRight = &pCollBrief.vCharRight

    # �浹�� �ٿ�� �ڽ��� ���� �ڽ� ������ 0.3~0.8������ üũ�Ѵ� (�Ŵ� ���߶���)
    # by agebreak
    vBoxVertex[0].x = pPos.x + (pRight.x * pCollBrief.fCharHalfWidth)
    vBoxVertex[0].y = pPos.y  # + pCollBrief->fCharHeight * 0.3f;
    vBoxVertex[0].z = pPos.z + (pFront.z * pCollBrief.fCharHalfDepth)
    vBoxVertex[1].x = pPos.x - (pRight.x * pCollBrief.fCharHalfWidth)
    vBoxVertex[1].y = pPos.y + pCollBrief.fCharHeight  # * 0.8f;
    vBoxVertex[1].z = pPos.z - (pFront.z * pCollBrief.fCharHalfDepth)

    RwBBoxCalculate(pBox, vBoxVertex, 2)

def Logic_GetCharacterCollisionLine(pActor, pLine, pCollBrief) -> None:
    # 占쏙옙占쏙옙 : character 占쏙옙치占쏙옙 character 占쏙옙占쏙옙占쏙옙 30% 占쏙옙占쏙옙占쏙옙占쏙옙 占싼댐옙.

    if not pActor or not pLine or not pCollBrief:
        return

    pPos = &pCollBrief.vCharCurrPos
    pFront = &pCollBrief.vCharFront
    pRight = &pCollBrief.vCharRight

    fLineY = pCollBrief.fCharHeight * CHAR_COLLISION_LINE_HEIGHT_OFFSET

    if fLineY < CHAR_COLLISION_LINE_LIMIT_HEIGHT:
        # GreatNamek占쏙옙 占싣댐옙 占쏙옙占쏙옙 Collision height 占쏙옙 Clipping 占싼댐옙
        if None == pActor or not Logic_IsTransformGreatNamek( pActor ):
            fLineY = CHAR_COLLISION_LINE_LIMIT_HEIGHT

    fLineY += pPos.y
    fRightX = pRight.x * pCollBrief.fCharHalfWidth
    fRightZ = pRight.z * pCollBrief.fCharHalfWidth

    # 占쌩억옙
    pLine[0].start.x = pPos.x
    pLine[0].start.y = fLineY
    pLine[0].start.z = pPos.z

    #// 占쏙옙占쏙옙
    pLine[1].start.x = pPos.x - fRightX
    pLine[1].start.y = fLineY
    pLine[1].start.z = pPos.z - fRightZ

    # 占쏙옙占쏙옙占쏙옙
    pLine[2].start.x = pPos.x + fRightX
    pLine[2].start.y = fLineY
    pLine[2].start.z = pPos.z + fRightZ

    # Y占쏙옙 占쏙옙占쏙옙 체크 占쏙옙占쏙옙
    pLine[3].start.x = pPos.x
    pLine[3].start.y = fLineY
    pLine[3].start.z = pPos.z
    pLine[3].end.x = pLine[3].start.x
    pLine[3].end.y = pLine[3].start.y + (pCollBrief.fCharHeight * (1 - CHAR_COLLISION_LINE_HEIGHT_OFFSET))
    pLine[3].end.z = pLine[3].start.z

    for i in range(0, 3):
        pLine[i].end.x = pLine[i].start.x + pFront.x*pCollBrief.fInterval
        pLine[i].end.y = pLine[i].start.y
        pLine[i].end.z = pLine[i].start.z + pFront.z*pCollBrief.fInterval


def Logic_GetCharacterCollisionAtomicNormal(pLine, sCharInfo, pCollBrief, bJump) -> "RwBool":
    if not pLine or not pCollBrief:
        return False

    bCollision = False
    fCollDist = RwRealMAXVAL
    sCharData: "SWorldCharIntersectionData" = None
    pCollBrief.bCollJump = False

    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False

    # 占쏙옙占쏙옙占쏙옙 占싣니몌옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙(y占쏙옙체크)占쏙옙 체크占쏙옙占쏙옙 占십는댐옙.
    nLineCnt = bJump ? CHAR_COLLISION_LINE_COUNT : CHAR_COLLISION_LINE_COUNT - 1

    for iLineIdx in range(0, nLineCnt):
        # Indoor�� ���.
        if bIndoorWorld:
            if Collision_WorldIntersectionWorldSector(pLine[iLineIdx], sCharData):
                bCollision = True

                if sCharData.fMinDist < fCollDist:
                    RwV3dAssignMacro(pCollBrief.vCollPos, sCharData.vCollPos)
                    RwV3dAssignMacro(pCollBrief.vCollNormal, sCharData.vNormal)
                    pCollBrief.fCollDist = sCharData.fMinDist
                    fCollDist = sCharData.fMinDist

                    pCollBrief.pCollPLEntity = None

                    # ������ �浹�Ѱ��� üũ�Ѵ�.
                    if iLineIdx == CHAR_COLLISION_LINE_JUMP_INDEX:
                        pCollBrief.bCollJump = True

        for i in range(0, sCharInfo.byAtomicCount):
            if Collision_WorldIntersectionCharacterData(pLine[iLineIdx], sCharInfo.pAtomic[i], sCharData):
                bCollision = True

                if sCharData.fMinDist < fCollDist:
                    RwV3dAssignMacro(pCollBrief.vCollPos, sCharData.vCollPos)
                    RwV3dAssignMacro(pCollBrief.vCollNormal, sCharData.vNormal)
                    pCollBrief.fCollDist = sCharData.fMinDist
                    fCollDist = sCharData.fMinDist

                    pCollBrief.pCollPLEntity = CNtlPLEntity( RpNtlAtomicGetData(sCharInfo.pAtomic[i]) )

                    # ������ �浹�Ѱ��� üũ�Ѵ�.
                    if iLineIdx == CHAR_COLLISION_LINE_JUMP_INDEX:
                        pCollBrief.bCollJump = True

    return bCollision

def Logic_IsCharacterCollisionMove(pActor, bCollision, pCollBrief, fSpeed, bJump) -> "RwBool":
    if not pActor or not pCollBrief:
        return False

    if not GetSceneManager().GetAvailablePos(pCollBrief.vCharDestPos):
        return False

    if not g_bColliSlantCheck:
        return True

    vCurrPos = pCollBrief.vCharCurrPos
    vDestPos = pCollBrief.vCharDestPos

    if not GetNtlWorldConcept().IsMoveableArea(pActor, vCurrPos, vDestPos):
        return False

    dwAttr = GetSceneManager().GetWorldNormalAttribute(vDestPos)
    if (dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE):
        return False

    if bCollision:
        if pCollBrief.pCollPLEntity == None:
            return True
        if pCollBrief.pCollPLEntity.GetClassType() != PLENTITY_WORLD:
            return True

    sHStuff: "SWorldHeightStuff" = None

    if bJump:
        Logic_GetWorldHeight(vCurrPos, sHStuff)
        vCurrPos.y = sHStuff.fFinialHeight

    vNormal: "RwV3d" = None
    bCollision = Logic_GetWorldHeight(vDestPos, sHStuff, vNormal)
    if not bCollision:
        return True

    if CNtlPLGlobal.m_pWHEntity:
        return True

    if sHStuff.bWaterAttr:
        return True

    vDestPos.y = sHStuff.fWorldHeight
    if vDestPos.y < vCurrPos.y:
        return True

    fLen = CNtlMath.GetLength(vDestPos, vCurrPos)
    if fLen >= fSpeed / 1.5:
        return False

    RwV3d vRight, vUp
    RwV3dCrossProduct(vRight, vNormal, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(vRight, vRight)
    RwV3dCrossProduct(vUp, vNormal, vRight)
    RwV3dNormalize(vUp, vUp)
    RwV3dScale(vUp, vUp, -1.0)

    if vUp.y >= g_fCharColliAngle:
        vStartPos = pCollBrief.vCharCurrPos

        vEndPos = pCollBrief.vCharDestPos
        vEndPos.y = vStartPos.y

        vDist = vEndPos - vStartPos

        fLen = RwV3dLength( vDist )
        if fLen < 0.01:
            return False

        RwV3dNormalize( vDist, vDist )

        # Ray�� ���̸� ���� ��� ����ش�
        vDist *= fLen + 1.5

        vEndPos = vStartPos + vDist

        sPickingInfo: "SWorldPickInfo" = None
        return not GetSceneManager().PickTerrian(vStartPos, vEndPos, sPickingInfo)

    return True

def Logic_CharacterCollisionPositinAdjust(pCollBrief) -> None:
    if not pCollBrief:
        return

    RwV3d vFrom, vAt, vBack

    vFrom.x = pCollBrief.vCharCurrPos.x
    vFrom.y = pCollBrief.vCharCurrPos.y + pCollBrief.fCharHeight*CHAR_COLLISION_LINE_HEIGHT_OFFSET
    vFrom.z = pCollBrief.vCharCurrPos.z

    vAt.x = vFrom.x + pCollBrief.vCharFront.x*100.0
    vAt.y = vFrom.y
    vAt.z = vFrom.z + pCollBrief.vCharFront.z*100.0

    RwV3dScale(vBack, pCollBrief.vCharFront, -1.0)

    plane: "CNtlPlane" = None
    plane.PlaneFromPointNormal(pCollBrief.vCollPos, vBack)

    pCollBrief.vAdjustCollPos = plane.SplitPoint(vFrom, vAt)

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, pCollBrief.vAdjustCollPos, pCollBrief.vCharCurrPos)
    fLen = RwV3dLength(vDelta)
    fDeltaDist = fLen - pCollBrief.fCharHalfDepth - CHAR_COLLISION_LINE_FRONT_OFFSET
    if fDeltaDist > 0:
        pCollBrief.vAdjustCollPos.x = pCollBrief.vCharCurrPos.x + pCollBrief.vCharFront.x*fDeltaDist
        pCollBrief.vAdjustCollPos.z = pCollBrief.vCharCurrPos.z + pCollBrief.vCharFront.z*fDeltaDist
    else:
        pCollBrief.vAdjustCollPos.x = pCollBrief.vCharCurrPos.x
        pCollBrief.vAdjustCollPos.z = pCollBrief.vCharCurrPos.z


def Logic_IsCharacterCollisionNewPosition(pCollBrief) -> "RwBool":
    if not pCollBrief:
        return False

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, pCollBrief.vAdjustCollPos, pCollBrief.vCharCurrPos)
    vDelta.y = 0.0

    fLen = RwV3dLength(vDelta)
    if fLen <= pCollBrief.fCharHalfDepth + CHAR_COLLISION_LINE_FRONT_OFFSET:
        return True

    return False

def Logic_GetCharacterCollisionNewPosition(pCollBrief, fSpeed, fElapsed) -> None:
    vCollNormal = pCollBrief.vCollNormal

    vCollNormal.y = 0.0
    RwV3dNormalize(vCollNormal, vCollNormal)

    RwV3d vCollLeft, vCollRight
    RwV3dCrossProduct(vCollRight, vCollNormal, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(vCollRight, vCollRight)
    RwV3dScale(vCollLeft, vCollRight, -1.0)

    RwV3d v0, v1
    RwV3dAdd(v0, vCollRight, vCollNormal)
    RwV3dAdd(v1, vCollLeft, vCollNormal)

    RwV3dNormalize(v0, v0)
    RwV3dNormalize(v1, v1)

    vBack: "RwV3d" = None
    RwV3dScale(vBack, pCollBrief.vCharFront, -1.0)

    fValue0 = fabs(RwV3dDotProduct(v0, vBack))
    fValue1 = fabs(RwV3dDotProduct(v1, vBack))
    fIncDecSpeed = 1.0 - fabs(RwV3dDotProduct(vCollNormal, vBack)) + 0.2
    if fIncDecSpeed > 1.0:
        fIncDecSpeed = 1.0

    if fElapsed > 1.0:
        fElapsed = 1.0

    fIncDecSpeed = fSpeed*fIncDecSpeed*fElapsed

    if fValue0 < fValue1:
        pCollBrief.vCharDestPos.x = pCollBrief.vCharCurrPos.x + vCollRight.x * fIncDecSpeed
        pCollBrief.vCharDestPos.z = pCollBrief.vCharCurrPos.z + vCollRight.z * fIncDecSpeed
    else:
        pCollBrief.vCharDestPos.x = pCollBrief.vCharCurrPos.x + vCollLeft.x * fIncDecSpeed
        pCollBrief.vCharDestPos.z = pCollBrief.vCharCurrPos.z + vCollLeft.z * fIncDecSpeed


def Logic_CharacterCollisionBegin(pActor, fSpeed, fElapsed, bJump) -> "RwUInt8":
    byColliResult = NTL_CHARACTER_COLLI_NONE

    if not pActor:
        return byColliResult

    Logic_GetCharacterCollisionAxis(fSpeed * fElapsed, g_sColliBrief)

    # �浹�� bounding box ������ ���Ѵ�.
    box: "RwBBox" = None
    Logic_GetCharacterCollisionBBox(box, g_sColliBrief)

    # bounding box �浹�� �Ѵ�.
    bBoxCollision = False, bCollision = False
    sCharInfo: "SWorldCharIntersectionInfo" = None
    bBoxCollision = Collision_WorldIntersectionCharacter(box, sCharInfo)

    # �浹�� ray�� ���Ѵ�.
    Line = [None] * CHAR_COLLISION_LINE_COUNT  # was RwLine[CHAR_COLLISION_LINE_COUNT]
    Logic_GetCharacterCollisionLine(pActor, Line, g_sColliBrief)

    # �浹�� atomic�� ����� polygon�� ã�� normal�� ���Ѵ�.
    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False
    if bBoxCollision or bIndoorWorld:
        bCollision = Logic_GetCharacterCollisionAtomicNormal(Line, sCharInfo, g_sColliBrief, bJump)

    if bCollision:
        byColliResult = g_sColliBrief.bCollJump ? NTL_CHARACTER_COLLI_OBJECT_JUMP : NTL_CHARACTER_COLLI_OBJECT
        if pActor.GetClassID() == SLCLASS_AVATAR and g_sColliBrief.pCollPLEntity:
            uiSerialId = g_sColliBrief.pCollPLEntity.GetSerialID()
            pColliSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
            if pColliSobObj and pColliSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
                CNtlSLEventGenerator.TSColTriggerObject( uiSerialId )

        if Logic_IsCharacterCollisionMove(pActor, True, g_sColliBrief, fSpeed, bJump):
            Logic_CharacterCollisionPositinAdjust(g_sColliBrief)

            if Logic_IsCharacterCollisionNewPosition(g_sColliBrief):
                # �浹�� ���� ���.. �浹 ���⸦ ���Ѵ�.
                # 占쏙옙占싸울옙 占쏙옙치占쏙옙 setting 占싼댐옙.
                if Logic_IsTransformGreatNamek(pActor):
                    g_sColliBrief.vNewPos = g_sColliBrief.vCharCurrPos
                    g_sColliBrief.bCollRecursive = False
                else:
                    Logic_GetCharacterCollisionNewPosition(g_sColliBrief, fSpeed, fElapsed)
                    g_sColliBrief.vNewPos = g_sColliBrief.vCharDestPos
                    g_sColliBrief.bCollRecursive = True
            else:
                RwV3dAssignMacro(g_sColliBrief.vNewPos, g_sColliBrief.vAdjustCollPos)

            g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y
        else:
            RwV3dAssignMacro(g_sColliBrief.vNewPos, g_sColliBrief.vCharCurrPos)
            g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y

            g_sColliBrief.bCollMoveImPossible = True
    else:
        if not Logic_IsCharacterCollisionMove(pActor, False, g_sColliBrief, fSpeed, bJump):
            RwV3dAssignMacro(g_sColliBrief.vNewPos, g_sColliBrief.vCharCurrPos)

            g_sColliBrief.bCollMoveImPossible = True
            bCollision = True

            byColliResult = NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT

    return byColliResult


def Logic_CharacterCollisionRecusive(pActor, fSpeed, fElapsed, bJump) -> "RwBool":
    if not pActor:
        return False

    Logic_GetCharacterCollisionAxis(fSpeed * fElapsed, g_sColliBrief)

    # �浹�� bounding box ������ ���Ѵ�.
    box: "RwBBox" = None
    Logic_GetCharacterCollisionBBox(box, g_sColliBrief)

    # bounding box �浹�� �Ѵ�.
    bCollision: "RwBool" = None
    sCharInfo: "SWorldCharIntersectionInfo" = None
    bCollision = Collision_WorldIntersectionCharacter(box, sCharInfo)

    # �浹�� ray�� ���Ѵ�.
    Line = [None] * CHAR_COLLISION_LINE_COUNT  # was RwLine[CHAR_COLLISION_LINE_COUNT]
    Logic_GetCharacterCollisionLine(pActor, Line, g_sColliBrief)

    # �浹�� atomic�� ����� polygon�� ã�� normal�� ���Ѵ�.
    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False
    if bCollision or bIndoorWorld:
        bCollision = Logic_GetCharacterCollisionAtomicNormal(Line, sCharInfo, g_sColliBrief, bJump)

    if bCollision:
        Logic_CharacterCollisionPositinAdjust(g_sColliBrief)
        if Logic_IsCharacterCollisionNewPosition(g_sColliBrief):
            g_sColliBrief.bCollMoveImPossible = True

        RwV3dAssignMacro(g_sColliBrief.vNewPos, g_sColliBrief.vAdjustCollPos)
        g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y

    return bCollision

def Logic_EnableCharacterCollisionSlant(bSlantCheck) -> None:
    g_bColliSlantCheck = bSlantCheck

def Logic_EnableCharacterSlipping(bSlippingCheck) -> None:
    g_SlippingCheck = bSlippingCheck

def Logic_CharacterCollisionEx(pActor, pDestPos, fSpeed, vNewPos, bCollMoveImPossible, fElapsed, bJump) -> "RwUInt8":
    if not pActor:
        return NTL_CHARACTER_COLLI_NONE

    Logic_CharacterCollisionBriefAssign(pActor, pDestPos, g_sColliBrief)
    byColliResult = Logic_CharacterCollisionBegin(pActor, fSpeed, fElapsed, bJump)

    if byColliResult == NTL_CHARACTER_COLLI_OBJECT and g_sColliBrief.bCollRecursive:
        Logic_CharacterCollisionRecusive(pActor, fSpeed, fElapsed, bJump)
        byColliResult = g_sColliBrief.bCollJump ? NTL_CHARACTER_COLLI_OBJECT_JUMP : NTL_CHARACTER_COLLI_OBJECT

    if byColliResult != NTL_CHARACTER_COLLI_NONE:
        bCollMoveImPossible = g_sColliBrief.bCollMoveImPossible
        RwV3dAssignMacro(vNewPos, g_sColliBrief.vNewPos)

    return byColliResult


def Logic_CharacterSlipping(pActor, vNewPos, fElapsed) -> "RwBool":
    if not pActor:
        return False

    if not g_SlippingCheck:
        return False

    vNormal: "RwV3d" = None
    vPos = pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    bCollision = Logic_GetWorldHeight(pActor, vPos, sHStuff, vNormal)
    if not bCollision:
        return False

    RwV3d vRight, vUp
    RwV3dCrossProduct(vRight, vNormal, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(vRight, vRight)
    RwV3dCrossProduct(vUp, vNormal, vRight)
    RwV3dNormalize(vUp, vUp)
    vUp *= -1.0

    fUpValue = vUp.y
    if fUpValue < g_fCharSlippingAngle:
        return False

    vNormal.y = 0.0
    RwV3dNormalize(vNormal, vNormal)

    if fElapsed >= 0.1:
        fElapsed = 0.1

    fWeightSpeed = fUpValue + 1.0
    fWeightSpeed = fWeightSpeed * fWeightSpeed
    vNewPos = vPos + fElapsed * fWeightSpeed * vNormal
    vNewPos.y = vPos.y

    dwAttr = GetSceneManager().GetWorldNormalAttribute(vNewPos)
    if (dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE):
        return False

    #Logic_GetWorldHeight(pActor, &vNewPos, sHStuff);
    vNewPos.y = sHStuff.fFinialHeight

    return True

def Logic_IsMoveWorldArea(pActor, vCurrPos, vDestPos) -> "RwBool":
    if not pActor:
        return False

    if not GetSceneManager().GetAvailablePos(vDestPos):
        return False

    if not GetNtlWorldConcept().IsMoveableArea(pActor, vCurrPos, vDestPos):
        return False

    dwAttr = GetSceneManager().GetWorldNormalAttribute(vDestPos)
    if (dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE):
        return False

    return True


def Logic_GetPlayer_from_CharID(charID) -> "CNtlSobPlayer":
    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)

    mapPlayer = pSobGroup.GetObjects()
    it: "CNtlSobGroup.MapObject.iterator" = None

    for it in range(mapPlayer.begin(), mapPlayer.end()):
        pPlayer = CNtlSobPlayer( it.second )

        if pPlayer.GetCharID() == charID:
            return pPlayer

    return None

def Logic_I_am_PartyLeader() -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pParty = pAvatar.GetParty()

    if pAvatar.GetSerialID() == pParty.GetLeaderHandle():
        return True

    return False

def Logic_IsMyPartyMember(hSerial) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pParty = pAvatar.GetParty()

    if pParty.IsMember(hSerial):
        return True

    return False

def Logic_IsDBScrambleSafeZone(vPos) -> "RwBool":
    # terrain groups which have DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE set (see CDboNavi::Create)
    dwSafeZoneGroupFlag = (0x00000001 << DBO_WORLD_ATTR_GROUP_TOWN) |
    (0x00000001 << DBO_WORLD_ATTR_GROUP_SWIM) |
    (0x00000001 << DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE) |
    (0x00000001 << DBO_WORLD_ATTR_GROUP_LAVA_SWIM) |
    (0x00000001 << DBO_WORLD_ATTR_GROUP_DRAGONBALL_SCRAMBLE_SAFE_ZONE) |
    (0x00000001 << DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE)

    return (GetSceneManager().GetWorldAttribute(vPos) & dwSafeZoneGroupFlag) ? True : False

def Logic_IsDBScrambleEnemy(pSobObj) -> "RwBool":
    if not pSobObj:
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pAvatarAttr = CNtlSobPlayerAttr( pAvatar.GetSobAttr() )
    if not pAvatarAttr.GetIsInDBSBattle():
        return False

    # a pet is attackable when its owner is
    pTargetPlayer = pSobObj
    if pSobObj.GetClassID() == SLCLASS_PET:
        pTargetPlayer = GetNtlSobManager().GetSobObject( pSobObj.GetOwnerID() )

    if not pTargetPlayer or pTargetPlayer.GetClassID() != SLCLASS_PLAYER:
        return False

    pTargetAttr = CNtlSobPlayerAttr( pTargetPlayer.GetSobAttr() )
    if not pTargetAttr.GetIsInDBSBattle():
        return False

    # party members can not hurt each other
    if Logic_IsMyPartyMember( pTargetPlayer.GetSerialID() ):
        return False

    uiStateId = Logic_GetActorStateId( CNtlSobActor(pTargetPlayer) )
    if uiStateId == NTL_FSMSID_FAINTING or uiStateId == NTL_FSMSID_DIE:
        return False

    # nobody can fight inside towns
    if Logic_IsDBScrambleSafeZone( pAvatar.GetPosition() ) or Logic_IsDBScrambleSafeZone( pSobObj.GetPosition() ):
        return False

    return True

def Logic_CanPartyLeave() -> "RwBool":
    # ���ο���� ������ ���ǵǾ� ���� �ʾ� NULL�� ��ȯ�ȴ�
    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if not pWorldConcept:
        return True

    eWorldConcept = pWorldConcept.GetConceptType()
    match eWorldConcept:
        case WORLD_PLAY_PARTY_DUNGEON:
            case WORLD_PLAY_DOJO_SCRAMBLE:
                return True

    # State�߿��� Exit�� ���� �������̶�� �����Ͽ� �˻��Ѵ�
    if pWorldConcept.GetState() == WORLD_STATE_EXIT or pWorldConcept.GetState() == WORLD_STATE_NONE:
        return True

    return False

def Logic_CanPartyInvite() -> "RwBool":
    # ���ο���� ������ ���ǵǾ� ���� �ʾ� NULL�� ��ȯ�ȴ�
    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if not pWorldConcept:
        return True

    eWorldConcept = pWorldConcept.GetConceptType()
    match eWorldConcept:
        case WORLD_PLAY_PARTY_DUNGEON:
            case WORLD_PLAY_DOJO_SCRAMBLE:
                return True

    # State�߿��� Exit�� ���� �������̶�� �����Ͽ� �˻��Ѵ�
    if pWorldConcept.GetState() == WORLD_STATE_EXIT or pWorldConcept.GetState() == WORLD_STATE_NONE:
        return True

    return False

def Logic_I_am_GuildLeader() -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pGuild = pAvatar.GetGuild()

    if pGuild.IsGuildMaster( pAvatar.GetCharID() ):
        return True

    return False

def Logic_I_am_SecondGuildLeader() -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return False

    pGuild = pAvatar.GetGuild()

    if pGuild.IsSecondGuildMaster( pAvatar.GetCharID() ):
        return True

    return False

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# world information

def Logic_GetActiveWorldRuleType() -> "RwUInt8":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    return pAvatarInfo.sWorldInfo.sRuleInfo.byRuleType

def Logic_GetActiveWorldAllowFlight() -> "bool":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pWorldTable = API_GetTableContainer().GetWorldTable()
    pWorldTblData = sWORLD_TBLDAT(pWorldTable.FindData(pAvatarInfo.sWorldInfo.tblidx))

    return BIT_FLAG_TEST(pWorldTblData.dwProhibition_Bit_Flag, eWORLD_PROPHITED_AIR_FLAG) == False

def Logic_GetActiveWorldInfo() -> "sWORLD_INFO":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    return &pAvatarInfo.sWorldInfo

def Logic_GetCurrentWorldTriggerOffsetHandle() -> "HOBJECT":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    return pAvatarInfo.sWorldInfo.hTriggerObjectOffset

def Logic_GetActiveWorldId() -> "RwUInt32":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    return pAvatarInfo.sWorldInfo.worldID

def Logic_GetActiveWorldTableId() -> "RwUInt32":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    return pAvatarInfo.sWorldInfo.tblidx

def Logic_GetActiveWorldName() -> "RwChar":
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pWorldTable = API_GetTableContainer().GetWorldTable()
    pWorldTblData = sWORLD_TBLDAT( pWorldTable.FindData(pAvatarInfo.sWorldInfo.tblidx) )
    return pWorldTblData.szName

# tw 0x453E5D: the grade colors win, super mobs only outside tmq, party dungeons and tlq,
# everything else is colored by the level gap to the avatar
def Logic_GetMonsterNameColor(pAvatar, pMonsterAttr) -> "COLORREF":
    match pMonsterAttr.GetMobTbl().byGrade:
        case MOB_GRADE_ULTRA:
            return NTL_MONSTER_NAME_COLOR_ULTRA
        case MOB_GRADE_HERO:
            return NTL_MONSTER_NAME_COLOR_HERO
        case MOB_GRADE_BOSS:
            return NTL_MONSTER_NAME_COLOR_BOSS
        case MOB_GRADE_SUPER:
            pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
            eWorldConcept = pWorldConcept ? pWorldConcept.GetConceptType() : WORLD_PLAY_NONE

            if eWorldConcept != WORLD_PLAY_TIME_MACHINE and eWorldConcept != WORLD_PLAY_PARTY_DUNGEON and eWorldConcept != WORLD_PLAY_TLQ:
                return NTL_MONSTER_NAME_COLOR_SUPER
        break

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())
    iAvatarLevel = pAvatarAttr.GetLevel()
    iMonsterLevel = pMonsterAttr.GetLevel()
    iLevelGap = abs(iAvatarLevel - iMonsterLevel)

    if iLevelGap >= 5:
        return iAvatarLevel > iMonsterLevel ? NTL_MONSTER_NAME_COLOR_VERY_WEAKNESS : NTL_MONSTER_NAME_COLOR_VERY_STRONG

    if iLevelGap >= 2:
        return iAvatarLevel > iMonsterLevel ? NTL_MONSTER_NAME_COLOR_WEAKNESS : NTL_MONSTER_NAME_COLOR_STRONG

    return NTL_MONSTER_NAME_COLOR_EVEN

def Logic_SetHeadNameColor(pSob) -> None:
    if not pSob:
        return

    match pSob.GetClassID():
        case SLCLASS_AVATAR:
            pAvatar = CNtlSobAvatar(pSob)
            pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )
            pPlayerProxy = CNtlSobCharProxy( pAvatar.GetSobProxy() )
            pParty = pAvatar.GetParty()
            pGuild = pAvatar.GetGuild()
            avatarNameColor = NTL_PLAYER_NAME_COLOR

            if pParty.IsHaveGroup():
                avatarNameColor = NTL_PARTY_NAME_COLOR

            pPlayerProxy.SetNameColor(pAvatarAttr.GetName(), avatarNameColor, pGuild.GetGuildName(), NTL_GUILD_NAME_COLOR, pAvatarAttr.GetInvisibleTitleNameFlag() == True ? None : pAvatarAttr.GetTitleName(), NTL_TITLE_NAME_COLOR)
        break
        case SLCLASS_PLAYER:
            pPlayer = CNtlSobPlayer(pSob)
            pPlayerAttr = CNtlSobPlayerAttr( pPlayer.GetSobAttr() )
            pPlayerProxy = CNtlSobCharProxy( pPlayer.GetSobProxy() )
            pParty = GetNtlSLGlobal().GetSobAvatar().GetParty()
            playerNameColor = NTL_PLAYER_NAME_COLOR

            # CNtlSobAvatar* pAvatar = GetNtlSLGlobal()->GetSobAvatar();
            # CNtlSobPlayerAttr* pAvatarPlayer = reinterpret_cast<CNtlSobPlayerAttr*>(pAvatar->GetSobAttr());

            if pParty.IsMember(pSob.GetSerialID()):
                playerNameColor = NTL_PARTY_NAME_COLOR
            elif pPlayerAttr.GetIsInFreePvpZone() /* and pAvatarPlayer.GetIsInFreePvpZone()*/:
                playerNameColor = NTL_PVP_NAME_COLOR
            elif pPlayerAttr.GetIsInDBSBattle() and CNtlSobPlayerAttr(GetNtlSLGlobal().GetSobAvatar().GetSobAttr()).GetIsInDBSBattle():
                playerNameColor = NTL_PVP_NAME_COLOR  # dragonball scramble rival

            pPlayerProxy.SetNameColor(pPlayerAttr.GetName(), playerNameColor, pPlayer.GetGuildName(), NTL_GUILD_NAME_COLOR, pPlayerAttr.GetInvisibleTitleNameFlag() == True ? None : pPlayerAttr.GetTitleName(), NTL_TITLE_NAME_COLOR)

        break
        case SLCLASS_NPC:
            pNPC = CNtlSobNpc(pSob)
            pNPCAttr = CNtlSobNpcAttr(pNPC.GetSobAttr())
            pNPCProxy = CNtlSobCharProxy(pNPC.GetSobProxy())

            pNPCProxy.SetNameColor(pNPCAttr.GetName(), NTL_NPC_NAME_COLOR, None, NTL_GUILD_NAME_COLOR, None, NTL_TITLE_NAME_COLOR)
        break
        case SLCLASS_MONSTER:
            pMonster = CNtlSobMonster(pSob)
            pMonsterAttr = CNtlSobMonsterAttr( pMonster.GetSobAttr() )
            pMonsterProxy = CNtlSobCharProxy( pMonster.GetSobProxy() )

            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            if pAvatar:
                monsterNameColor = NTL_MONSTER_NAME_COLOR

                bShowName = Logic_IsValidScouterEquipped(pMonsterAttr.GetMobTbl().bShow_Name)

                if bShowName:
                    monsterNameColor = Logic_GetMonsterNameColor(pAvatar, pMonsterAttr)

                    pMonsterProxy.SetNameColor(pMonsterAttr.GetName(), monsterNameColor, None, NTL_GUILD_NAME_COLOR, None, NTL_TITLE_NAME_COLOR)
                else:
                    pMonsterProxy.SetNameColor(L"???", monsterNameColor, None, NTL_GUILD_NAME_COLOR, None, NTL_TITLE_NAME_COLOR)
        break
        case SLCLASS_PET:
            break
        case SLCLASS_SLOT_ITEM:
            break
        case SLCLASS_SLOT_QUESTITEM:
            break
        case SLCLASS_PROJECTILE:
            break
        case SLCLASS_BUFF:
            break
        case SLCLASS_SKILL:
            break
        case SLCLASS_WORLD_ITEM:
            break
        case SLCLASS_HTBSKILL:
            break
        case SLCLASS_ACTIONSKILL:
            break
        case SLCLASS_TRIGGER_OBJECT:
            pTriggerObject = CNtlSobTriggerObject(pSob)
            pTriggerObjectAttr = CNtlSobTriggerObjectAttr( pTriggerObject.GetSobAttr() )
            pTriggerObjectAttrProxy = CNtlSobTriggerObjectProxy( pTriggerObject.GetSobProxy() )

            # 트占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙 占싱몌옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌍댐옙
            if pTriggerObjectAttr.GetName():
                pTriggerObjectAttrProxy.SetNameColor(pTriggerObjectAttr.GetName(), NTL_OBJ_NAME_COLOR)
            else:
                pTriggerObjectAttrProxy.SetNameColor(L"", NTL_OBJ_NAME_COLOR)
        break
        case SLCLASS_DYNAMIC_OBJECT:
            pDynamicObject = CNtlSobDynamicObject(pSob)
            pDynamicObjectAttr = CNtlSobDynamicObjectAttr( pDynamicObject.GetSobAttr() )
            pDynamicObjectAttrProxy = CNtlSobDynamicObjectProxy( pDynamicObject.GetSobProxy() )

            if pDynamicObjectAttr.GetName():
                pDynamicObjectAttrProxy.SetNameColor(pDynamicObjectAttr.GetName(), NTL_OBJ_NAME_COLOR)
            else:
                pDynamicObjectAttrProxy.SetNameColor(L"", NTL_OBJ_NAME_COLOR)
        break
        case SLCLASS_VEHICLE:
            break

def Logic_SetNickNameColor(pSob) -> None:
    if not pSob:
        return

    match pSob.GetClassID():
        case SLCLASS_AVATAR:
            break
        case SLCLASS_PLAYER:
            break
        case SLCLASS_MONSTER:
            break
        case SLCLASS_NPC:
            pNPC = CNtlSobNpc(pSob)
            pNPCAttr = CNtlSobNpcAttr( pNPC.GetSobAttr() )
            pNPCProxy = CNtlSobCharProxy( pNPC.GetSobProxy() )

            pNPCProxy.SetNickNameColor( pNPCAttr.GetNickName(), pNPCAttr.GetNickNameColor() )

            break
        case SLCLASS_PET:
            break
        case SLCLASS_SLOT_ITEM:
            break
        case SLCLASS_SLOT_QUESTITEM:
            break
        case SLCLASS_PROJECTILE:
            break
        case SLCLASS_BUFF:
            break
        case SLCLASS_SKILL:
            break
        case SLCLASS_WORLD_ITEM:
            break
        case SLCLASS_HTBSKILL:
            break
        case SLCLASS_ACTIONSKILL:
            break
        case SLCLASS_TRIGGER_OBJECT:
            break
        case SLCLASS_DYNAMIC_OBJECT:
            break
        case SLCLASS_VEHICLE:
            break

def Logic_IsCanCreatePrivateShop() -> "RwBool":
    pAvater = GetNtlSLGlobal().GetSobAvatar()
    if not pAvater:
        return False

    RwV2d v2Avater, v2Target, v2Sub
    v2Avater.x = pAvater.GetPosition().x
    v2Avater.y = pAvater.GetPosition().z

    pSobObj: "CNtlSob" = None
    pPlayer: "CNtlSobPlayer" = None

    pSobGroup = GetNtlSobManager().GetSobGroup(SLCLASS_PLAYER)
    if pSobGroup:
        fLimitedDistance = 3.0

        for t in :iterator it = pSobGroup.GetObjects().begin(); it != pSobGroup.GetObjects().end(); it += 1:
            pPlayer = CNtlSobPlayer(it.second)

            v2Target.x = pPlayer.GetPosition().x
            v2Target.y = pPlayer.GetPosition().z

            RwV2dSubMacro(v2Sub, v2Target, v2Avater)

            fLength = RwV2dLength(v2Sub)
            if fLimitedDistance < fLength:
                continue

            if FSMUtil_IsPrivateShopping(pPlayer.GetCurrentState()):
                # 占쌥곤옙 3M 占싱놂옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싹놂옙 占싱삼옙 占쌍쏙옙占싹댐옙
                CNtlSLEventGenerator.SysMsg(pAvater.GetSerialID(), "GAME_PRIVATESHOP_PRIVATESHOP_ANOTHER_PRIVATESHOP")
                return False

    RwReal fPLWidth, fPLDepth, fLimitedDistance = 2.0
    arrClass = [SLCLASS_NPC, SLCLASS_TRIGGER_OBJECT]
    vPos: "RwV3d" = None

    for i in range(0, 2):
        # npc 占싯삼옙.
        pSobGroup = GetNtlSobManager().GetSobGroup(arrClass[i])
        if pSobGroup:
            for t in :iterator it = pSobGroup.GetObjects().begin(); it != pSobGroup.GetObjects().end(); it += 1:
                pSobObj = it.second

                vPos = pSobObj.GetPosition()

                v2Target.x = vPos.x
                v2Target.y = vPos.z

                fPLWidth = pSobObj.GetSobProxy().GetPLEntityWidth()
                fPLDepth = pSobObj.GetSobProxy().GetPLEntityDepth()

                RwV2dSubMacro(v2Sub, v2Target, v2Avater)

                fLength = RwV2dLength(v2Sub)
                if fLength <= fLimitedDistance + (fPLWidth + fPLDepth)/4.0:
                    # 占쌥곤옙 2M 占싱놂옙占쏙옙 NPC占쏙옙 占쏙옙占쏙옙占쌌니댐옙. ( NPC 占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔곤옙 )
                    CNtlSLEventGenerator.SysMsg(pAvater.GetSerialID(), "GAME_PRIVATESHOP_PRIVATESHOP_ANOTHER_NPC")
                    return False

    return True

def Logic_IsTMQBoarding(pActor) -> "RwBool":
    if not pActor:
        return False

    uiClassId = pActor.GetClassID()

    if uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER:
        pState = pActor.GetServerFullState()

        if pState.sCharStateBase.byStateID == CHARSTATE_DIRECT_PLAY:
            match pState.sCharStateDetail.sCharStateDirectPlay.byDirectPlayType:
                case DIRECT_PLAY_TQS_START:
                    case DIRECT_PLAY_TQS_ARRIVE:
                        case DIRECT_PLAY_TQS_LEAVE:
                            return True
                case DIRECT_PLAY_NORMAL:
                    case DIRECT_PLAY_VEHICLE:
                        return False

    return False

def Logic_IsCoolTimeUpdate(pActor) -> "RwBool":
    if not pActor:
        return False

    pStateBase = pActor.GetCurrentState()

    if pStateBase == None:
        return False

    uiCurrStateId = pStateBase.GetStateId()

    if uiCurrStateId == NTL_FSMSID_TELEPORT or uiCurrStateId == NTL_FSMSID_DESPAWN or uiCurrStateId == NTL_FSMSID_SPAWN:
        return False

    return True

# 占쏙옙占쏙옙占쏙옙占쏙옙트占쏙옙 占쌍댐옙占쏙옙 확占쏙옙占싼댐옙.
def Logic_IsBlackList(uiSerialID) -> "RwBool":
    pActor = GetNtlSobManager().GetSobObject(uiSerialID)
    if not pActor:
        return False

    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(Logic_GetName(pActor)):
        return True
    else:
        return False


def Logic_ProcKnockdownMatrixDirection(pSobObj, uiMatrixSerialId, pHitStuff) -> "RwBool":
    if not pSobObj:
        return False

    if GetNtlGameCameraManager().FindController(CAMERA_CONTROL_KNOCKDOWN_MATRIX):
        return False

    byServerState = 255, byClientState = 255
    chState: "char" = None
    CNtlSLEventGenerator.SobGetState(pSobObj.GetSerialID(), byServerState, byClientState, chState)

    if byServerState == 255:
        return False

    #if(byServerState == CHARSTATE_HTB)
    #	return FALSE;

    if pHitStuff.uiAttr.bitLogic == NTL_ATTACK_LOGIC_SKILL:
        pSkillTable = API_GetTableContainer().GetSkillTable()
        pSysEffTable = API_GetTableContainer().GetSystemEffectTable()

        pSkillTblData = sSKILL_TBLDAT( pSkillTable.FindData(pHitStuff.uiAttrLogicTblId) )
        if pSkillTblData:
            for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
                if pSkillTblData.skill_Effect[i] == INVALID_TBLIDX:
                    continue

                pSysEffTblData = sSYSTEM_EFFECT_TBLDAT( pSysEffTable.FindData(pSkillTblData.skill_Effect[i]) )
                if pSysEffTblData.effectCode == PASSIVE_GUARD_COUNTERATTACK:
                    return False

    GetNtlSobElapsedControlManager().CreateController(pSobObj, g_fMatrixTime, g_fMatrixValue, g_fMatrixDelayTime)
    CNtlSLEventGenerator.CameraKnockDownMatrix(uiMatrixSerialId, g_fMatrixCamera)

    return True

def Logic_IsCinematic() -> "RwBool":
    return GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DIRECT)

def Logic_SetClickDisable(pActor, bDisable) -> None:
    pAgent = pActor.GetFSMLayer().GetFSMAgent()
    pAgent.SetClickDisable(bDisable)

def Logic_IsClickDisable() -> "RwBool":
    pAgent = GetNtlSLGlobal().GetSobAvatar().GetFSMLayer().GetFSMAgent()
    return pAgent.IsClickDisable()

def Logic_SetAutoRun(bAutoRun) -> None:
    if Logic_IsVehicleDriver( GetNtlSLGlobal().GetSobAvatar() ):
        pSobVehicle = GetNtlSobManager().GetSobObject( GetNtlSLGlobal().GetSobAvatar().GetVehicleID() )

        if pSobVehicle:
            pAgent = pSobVehicle.GetFSMLayer().GetFSMAgent()
            pAgent.SetAutoRun(bAutoRun)
    else:
        pAgent = GetNtlSLGlobal().GetSobAvatar().GetFSMLayer().GetFSMAgent()
        pAgent.SetAutoRun(bAutoRun)

def Logic_isPartyShareTarget(hSerial) -> "RwInt32":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return -1

    pShareTargetInfos = pSobAvatar.GetParty().GetShareTargetInfos()

    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        if pShareTargetInfos[i].hTarget == hSerial:
            return i

    # 占쏙옙치占싹는곤옙占쏙옙 占쏙옙占쏙옙占쏙옙 -1占쏙옙 占쏙옙환占싼댐옙.
    return -1

def Logic_GetShareTargetSerial(nSlot) -> "RwUInt32":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return INVALID_SERIAL_ID

    pShareTargetInfos = pSobAvatar.GetParty().GetShareTargetInfos()

    return pShareTargetInfos[nSlot].hTarget

def Logic_GetShareTargetBlankSlot() -> "RwInt32":
    nBlankSlot = 0

    nSlot = Logic_isPartyShareTarget(INVALID_SERIAL_ID)
    if nSlot == -1:  # 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
        nSlot = nBlankSlot

        nBlankSlot += 1
        if nBlankSlot >= NTL_MAX_SHARETARGET_COUNT:
            nBlankSlot = 0

    return nSlot

def Logic_GetDojoInfo(hNPC) -> "sDOJO_INFO":
    pNPC_TBLDAT = Logic_GetNPCDataFromSob(hNPC)
    if not pNPC_TBLDAT:
        return None

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return None

    pDojo = pAvatar.GetDojo()
    pDOJO_INFO = pDojo.GetDojoInfo( pNPC_TBLDAT.contentsTblidx )

    return pDOJO_INFO

def Logic_GetScrambleTeam(eTObjectState) -> "eDBO_TEAM":
    if MAX_TOBJECT_STATE_TYPE_C <= eTObjectState:
        return DBO_TEAM_NEUTRAILITY

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return DBO_TEAM_NEUTRAILITY

    pDojo = pAvatar.GetDojo()
    pSCRAMBLE_INFO = pDojo.GetScramble()


    match eTObjectState:
        case TOBJECT_STATE_TYPE_C_ATTACK_TEAM:
            if SCRAMBLE_TEAM_OFFENCE == pSCRAMBLE_INFO.eAvatarTeam:
                return DBO_TEAM_MY_TEAM
            else:
                return DBO_TEAM_ENEMY
        case TOBJECT_STATE_TYPE_C_DEFENCE_TEAM:
            if SCRAMBLE_TEAM_DEFENCE == pSCRAMBLE_INFO.eAvatarTeam:
                return DBO_TEAM_MY_TEAM
            else:
                return DBO_TEAM_ENEMY

    return DBO_TEAM_NEUTRAILITY

def Logic_IsBus(pSobObj) -> "RwBool":
    if not pSobObj or pSobObj.GetClassID() != SLCLASS_NPC:
        return False

    pNPCAttr = CNtlSobNpcAttr( pSobObj.GetSobAttr() )
    pTableData = pNPCAttr.GetNpcTbl()
    if not pTableData:
        return False

    return pTableData.dwFunc_Bit_Flag & NPC_FUNC_FLAG_BUS

def Logic_IsBus(hHandle) -> "RwBool":
    pActor = CNtlSobActor(GetNtlSobManager().GetSobObject(hHandle))

    return Logic_IsBus( pActor )

def Logic_IsVehicleDriver(pSobObj) -> "RwBool":
    if None == pSobObj:
        return False

    if SLCLASS_PLAYER != pSobObj.GetClassID() and SLCLASS_AVATAR != pSobObj.GetClassID():
        return False

    if ASPECTSTATE_VEHICLE != (pSobObj).GetAspectState().sAspectStateBase.byAspectStateId:
        return False

    return True

def Logic_IsVehicleDriver(hHandle) -> "RwBool":
    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( hHandle ) )

    return Logic_IsVehicleDriver( pActor )

def Logic_CanRideOnVehicle(hHandle, pSobItem) -> "RwBool":
    if None == pSobItem:
        return False

    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    if None == pSobItemAttr:
        return False

    pItemTbl = pSobItemAttr.GetItemTbl()
    if None == pItemTbl:
        return False

    pUseItemTbl = API_GetTableContainer().GetUseItemTable()

    if None == pUseItemTbl:
        # 占쌔댐옙 占쏙옙占쏙옙占쏙옙占쏙옙 vehicle 占쏙옙占쏙옙占쏙옙占쏙옙 占싣댐옙 占쏙옙占쏙옙 TRUE
        return True

    pUseItemTblData = sUSE_ITEM_TBLDAT( pUseItemTbl.FindData( pItemTbl.Use_Item_Tblidx ) )

    if None == pUseItemTblData:
        # 占쌔댐옙 占쏙옙占쏙옙占쏙옙占쏙옙 vehicle 占쏙옙占쏙옙占쏙옙占쏙옙 占싣댐옙 占쏙옙占쏙옙 TRUE
        return True

    pSystemEffectTbl = API_GetTableContainer().GetSystemEffectTable()

    if None == pSystemEffectTbl:
        # 占쌔댐옙 占쏙옙占쏙옙占쏙옙占쏙옙 vehicle 占쏙옙占쏙옙占쏙옙占쏙옙 占싣댐옙 占쏙옙占쏙옙 TRUE
        return True

    bVehicleItem = False

    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
        pSystemEffectData = sSYSTEM_EFFECT_TBLDAT( pSystemEffectTbl.FindData( pUseItemTblData.aSystem_Effect[i] ) )

        if pSystemEffectData and pSystemEffectData.effectCode == ACTIVE_VEHICLE:
            bVehicleItem = True
            break

    if not bVehicleItem:
        # 占쌔댐옙 占쏙옙占쏙옙占쏙옙占쏙옙 vehicle 占쏙옙占쏙옙占쏙옙占쏙옙 占싣댐옙 占쏙옙占쏙옙 TRUE
        return True

    # 占쏙옙占쏙옙 占싯삼옙

    pSobObj = GetNtlSobManager().GetSobObject( hHandle )

    if None == pSobObj:
        return False

    pWorldEntity = GetSceneManager().GetWorld()
    if None == pWorldEntity:
        return False

    vCurPos = pSobObj.GetPosition()

    tblAreaInfoIndex = pWorldEntity.GetMapNameCode( vCurPos )

    if 0xffffffff == tblAreaInfoIndex:
        return False

    tblZoneTblIdx = tblAreaInfoIndex / 1000

    pZoneData = API_GetTableContainer().GetWorldZoneTable().FindData( tblZoneTblIdx )

    if None == pZoneData:
        return False

    if pZoneData.bForbidden_Vehicle:
        return False

    return True

def Logic_GetRegisterFuelItemTableIndex() -> "TBLIDX":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return INVALID_SERIAL_ID

    pOtherParam = pAvatar.GetOtherParam()

    return pOtherParam.GetRegisterFuelItemTableIndex()

def Logic_IsAirMode(pSobObj) -> "bool":
    if not pSobObj:
        return False

    return (pSobObj.IsAirMode() == True) ? True : False

def Logic_SetFlags(pcFlags, uiIndex, uiMaxIndex) -> None:
    if uiIndex > uiMaxIndex:
        return

    if not pcFlags:
        return

    uiArrayPos = uiIndex / 8
    byCurBit = (uiIndex % 8)

    pcFlags[uiArrayPos] |= 0x01ui8 << byCurBit

def Logic_UnsetFlags(pcFlags, uiIndex, uiMaxIndex) -> None:
    if uiIndex > uiMaxIndex:
        return

    if not pcFlags:
        return

    uiArrayPos = uiIndex / 8
    byCurBit = (uiIndex % 8)

    pcFlags[uiArrayPos] &= ~(0x01ui8 << byCurBit)

def Logic_IsExistFlag(pcFlags, uiIndex, uiMaxIndex) -> "RwBool":
    if uiIndex > uiMaxIndex:
        return False

    if not pcFlags:
        return False

    uiArrayPos = uiIndex / 8
    byCurBit = (uiIndex % 8)

    if BIT_FLAG_TEST(pcFlags[uiArrayPos], 0x01ui8 << byCurBit):
        return True

    return False

def Logic_IsTransform(pSobActor) -> "RwBool":
    if not pSobActor:
        return False

    if pSobActor.GetClassID() != SLCLASS_AVATAR and pSobActor.GetClassID() != SLCLASS_PLAYER:
        return False

    pProxy = pSobActor.GetSobProxy()
    if not pProxy.GetDecorationProxy():
        return False

    return pProxy.GetDecorationProxy().GetProxyTransform().IsTransform()

def Logic_IsTransformGreatNamek(pSobActor) -> "RwBool":
    if not pSobActor:
        return False

    if Logic_GetPlayerRace(pSobActor) == RACE_NAMEK:
        pPlayer = pSobActor

        return pPlayer.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_GREAT_NAMEK

    return False

def Logic_IsTransformSpinAttack(pSobActor) -> "RwBool":
    if not pSobActor:
        return False

    if Logic_GetPlayerRace(pSobActor) == RACE_MAJIN:
        pPlayer = pSobActor

        return (pPlayer.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_SPINNING_ATTACK)

    return False

def Logic_IsTransformRollingAttack(pSobActor) -> "RwBool":
    if not pSobActor:
        return False

    if Logic_GetPlayerRace(pSobActor) == RACE_MAJIN:
        pPlayer = pSobActor

        return (pPlayer.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_ROLLING_ATTACK)

    return False

# 占쏙옙占신쏙옙킬占쏙옙 占싣니몌옙, 0占쏙옙 占쏙옙환
# 占쏙옙占쏙옙 占쏙옙킬占싱몌옙 占쏘레占쏙옙 占쏙옙占쏙옙 占쏙옙킬占쏙옙占쏙옙 占쏙옙환
def Logic_IsTransformSkill(uiSkillTblId) -> "RwUInt32":
    pData = API_GetTableContainer().GetSkillTable().FindData(uiSkillTblId)
    if not pData:
        return 0

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        pEffectData = API_GetTableContainer().GetSystemEffectTable().FindData(pData.skill_Effect[i])
        if not pEffectData:
            continue

        if pEffectData.effectCode == ACTIVE_TRANSFORM or pEffectData.effectCode == ACTIVE_SUPER_SAIYAN or pEffectData.effectCode == ACTIVE_GREAT_NAMEK or pEffectData.effectCode == ACTIVE_PURE_MAJIN or pEffectData.effectCode == ACTIVE_KAIOKEN:
            return pEffectData.effectCode

    return None

def Logic_CanMouseInput_in_Tutorial(byType) -> "RwBool":
    if not CNtlWorldConcept.GetInstance().HasTutorialWorldConcept():
        return True

    pTutorialController = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if pTutorialController:
        if pTutorialController.CanMouseInput(byType):
            return True
        else:
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "DST_TUTORIAL_CAN_NOT_WORK", False )
            return False

    return True

def Logic_CanKeybaordInput_in_Tutorial(byType) -> "RwBool":
    if not CNtlWorldConcept.GetInstance().HasTutorialWorldConcept():
        return True

    pTutorialController = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if pTutorialController:
        if pTutorialController.CanKeybaordInput(byType):
            return True
        else:
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "DST_TUTORIAL_CAN_NOT_WORK", False )
            return False

    return True

def Logic_CanAttack_in_Tutorial(byType) -> "RwBool":
    if not CNtlWorldConcept.GetInstance().HasTutorialWorldConcept():
        return True

    pTutorialController = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if pTutorialController:
        if pTutorialController.CanAttack(byType):
            return True
        else:
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "DST_TUTORIAL_CAN_NOT_WORK", False )
            return False

    return True

def Logic_SendTutorialCondition(byType, uiParam1=0xffffffff*/) -> "VOID":
    if not CNtlWorldConcept.GetInstance().HasTutorialWorldConcept():
        return

    pTutorialController = CNtlWorldConceptTutorial( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TUTORIAL) )
    if pTutorialController:
        CNtlSLEventGenerator.TLCondition(byType, uiParam1)

def Logic_GetServerState(pActor) -> "BYTE":
    if not pActor:
        return False

    pFSMLayer = pActor.GetFSMLayer()
    if pFSMLayer == None:
        return False

    pAgent = pFSMLayer.GetFSMAgent()

    return pAgent.GetServerState()

def Logic_IsCondition(pActor, uiConditon) -> "RwBool":
    if not pActor:
        return False

    pFSMLayer = pActor.GetFSMLayer()
    if pFSMLayer == None:
        return False

    pAgent = pFSMLayer.GetFSMAgent()

    return (pAgent.GetServerCondition() & uiConditon)

def Logic_IsDirectMode(pActor) -> "RwBool":
    if not pActor:
        return False

    pVehicle = GetNtlSobManager().GetSobObject( pActor.GetVehicleID() )

    pAgent: "CNtlFSMCharActAgent" = None

    if pVehicle:
        pFSMLayer = pVehicle.GetFSMLayer()
        if None == pFSMLayer:
            return False

        pAgent = pFSMLayer.GetFSMAgent()
    else:
        pFSMLayer = pActor.GetFSMLayer()
        if None == pFSMLayer:
            return False

        pAgent = pFSMLayer.GetFSMAgent()

    return pAgent.IsDirectMode()

def Logic_RandomMove(pActor, fDistance) -> "RwBool":
    if not pActor or fDistance == 0.0:
        return False

    vDest = ZeroAxis
    vDest.x = NtlRandomNumber(-1.0, 1.0)
    vDest.z = NtlRandomNumber(-1.0, 1.0)
    RwV3dNormalize(vDest, vDest)
    vDest = pActor.GetPosition() + vDest * fDistance

    API_GetSLPacketGenerator().SendMouseMove(pActor.GetPosition(), vDest, pActor.GetServerSyncAvatarType())
    CNtlSLEventGenerator.SobDestMove(pActor.GetSerialID(), NTL_MOVE_FLAG_RUN, pActor.GetPosition(), vDest, 0)

    return True

def Logic_CanTranslateIdleState(pActor) -> "RwBool":
    if not pActor:
        return False

    nStateId = Logic_GetActorStateId(pActor)

    if nStateId == NTL_FSMSID_ONBUS:  # ������ ��쿡�� �ȵ�
        return False

    if nStateId == NTL_FSMSID_ONVEHICLE:  # Ż���� ��쿡�� �ȵ�
        return False

    if nStateId == NTL_FSMSID_KNOCKDOWN:  # �˴ٿ��� ��쿡�� �ȵ�
        return False

    return True

def Logic_IsBehind(pSob, vTargetPos) -> "RwBool":
    if not pSob:
        return False

    vTargetDir = vTargetPos - pSob.GetPosition()
    RwV3dNormalize(vTargetDir, vTargetDir)

    if RwV3dDotProduct(pSob.GetDirection(), vTargetDir) <= 0.0:
        return True

    return False

def Logic_GetIdleAnimationID(pSobObj) -> "RwUInt32":
    if not pSobObj:
        return NML_IDLE_LOOP

    pAvatar = CNtlSobAvatar(pSobObj)
    #DBO_WARNING_MESSAGE("pAvatar->IsAirMode(): " << pAvatar->IsAirMode());
    if pAvatar.IsAirMode():
        return FLYING_STAND_IDLE

    pItemTblData = Logic_GetEquipedWeaponItemTableData(pSobObj)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        return NML_STAFF_IDLE_LOOP
    else:
        return NML_IDLE_LOOP

def Logic_IsCastingTargetSkill(tblidx) -> "RwBool":
    pSkillData = Logic_GetSkillDataFromTable(tblidx)
    if pSkillData:
        return pSkillData.dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_SPECIAL_TARGET

    return False

def Logic_IsStrongCastSkill(tblidx) -> "RwBool":
    pSkillData = Logic_GetSkillDataFromTable( tblidx )
    if pSkillData:
        return pSkillData.dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_STRONG_CASTING

    return False

def Logic_IsSkillUseAfterAttack(hSkillSerial) -> "RwBool":
    pSobSkill = CNtlSobSkill( GetNtlSobManager().GetSobObject(hSkillSerial) )
    if pSobSkill == None:
        return False

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    if pSobSkillAttr == None:
        return False

    pSkillTblData = pSobSkillAttr.GetSkillTbl()
    if pSkillTblData == None:
        return False

    byActiveEffectType = pSkillTblData.bySkill_Active_Type

    if byActiveEffectType == SKILL_ACTIVE_TYPE_DD or byActiveEffectType == SKILL_ACTIVE_TYPE_DOT or byActiveEffectType == SKILL_ACTIVE_TYPE_DC or byActiveEffectType == SKILL_ACTIVE_TYPE_CB:
        return True

    return False

def Logic_SkillInfoText(wchMsg, uiColor, byMsgType) -> None:
    if wchMsg:
        if wcslen(wchMsg):
            CNtlSLEventGenerator.SobSkillInfoText(wchMsg, uiColor, byMsgType)

def Logic_CanTargetted(pActor) -> "RwBool":
    if not pActor:
        return False

    if Logic_IsCondition(pActor, CHARCOND_FLAG_CANT_BE_TARGETTED):
        return False

    if pActor.GetFlags() & SLFLAG_NOT_TARGETED:
        return False

    return True

def Logic_CanAttacked(pActor) -> "RwBool":
    if not pActor:
        return False

    if Logic_IsCondition(pActor, CHARCOND_FLAG_INVISIBLE):
        return False
    if Logic_IsCondition(pActor, CHARCOND_FLAG_ATTACK_DISALLOW):
        return False
    if Logic_IsCondition(pActor, CHARCOND_FLAG_TRANSPARENT):
        return False
    if Logic_IsCondition(pActor, CHARCOND_FLAG_FAKE_DEATH):
        return False

    return True


def Logic_ShowHTBRPSelectGui(pActor, hTargetSerial) -> None:
    if not pActor:
        return

    if pActor.GetClassID() != SLCLASS_AVATAR:
        return

    pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hTargetSerial) )
    if pTarActor == None:
        return

    if pTarActor.GetClassID() != SLCLASS_PLAYER:
        return

    CNtlSLEventGenerator.HTBRPStock()

def Logic_ShowSandBagRPSelectGUI(pActor) -> None:
    if not pActor:
        return

    if pActor.GetClassID() != SLCLASS_AVATAR:
        return

    CNtlSLEventGenerator.HTBRPStock()

def Logic_SetActorAnimation(uiSerialID, uiAnimID, bLoop) -> None:
    pActor = GetNtlSobManager().GetSobObject(uiSerialID)
    if pActor:
        pActor.GetSobProxy().SetBaseAnimation(uiAnimID, bLoop)

def Logic_IsMovePatternApply(pActor) -> "RwBool":
    if not pActor:
        return False

    if pActor.GetClassID() == SLCLASS_MONSTER:
        return True

    return False

def Logic_GetMovePatternSync(uiSerialID, byPatternId) -> None:
    pActor = GetNtlSobManager().GetSobObject(uiSerialID)
    if pActor == None:
        return

    if pActor.GetClassID() == SLCLASS_MONSTER:
        pSobMobAttr = CNtlSobMonsterAttr( pActor.GetSobAttr() )
        pSobMobAttr.SetMovePatternId(byPatternId)

def Logic_SetNetPy(dwNetPy) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    pAvatarAttr = pSobAvatar.GetSobAttr()
    if not pAvatarAttr:
        return

    pAvatarAttr.m_dwNetPy = dwNetPy

    CNtlSLEventGenerator.SobUpdate(pSobAvatar.GetSerialID(), EVENT_AIUT_NETPY, 0)

def Logic_GetNetPy() -> "DWORD":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return NTL_INVALID_VALUE

    pAvatarAttr = pSobAvatar.GetSobAttr()
    if pAvatarAttr:
        return pAvatarAttr.m_dwNetPy

    return NTL_INVALID_VALUE

def Logic_SetTargetMarkingID(uiSerialId) -> None:
    g_uiTargetMarkingId = uiSerialId

def Logic_GetTargetMarkingID() -> "RwUInt32":
    return g_uiTargetMarkingId

def Logic_GetSkillFinalLocation(pActor, hTargetSerial, bySlotIdx, vFinalLoc, vFinalSubjectLoc) -> None:
    if not pActor:
        return

    pSkillTblData = None

    if pActor.GetClassID() == SLCLASS_PET:
        return
    else:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pSkillContainer = pSobAvatar.GetSkillContainer()
        pSkillTblData = pSkillContainer.GetSkillFromTable(bySlotIdx)

    if not pSkillTblData:
        DBO_FAIL("skill table pointer is null !!!")
        return

    Logic_GetSkillFinalLocation2(hTargetSerial, pSkillTblData, vFinalLoc, vFinalSubjectLoc)

def Logic_GetSkillFinalLocation2(hTargetSerial, pSkillTblData, vFinalLoc, vFinalSubjectLoc) -> None:
    if not pSkillTblData:
        return

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        pEffectData = API_GetTableContainer().GetSystemEffectTable().FindData(pSkillTblData.skill_Effect[i])
        if not pEffectData:
            continue

        if pEffectData.effectCode == ACTIVE_WARP_BACK_ATTACK:
            pTargetActor = GetNtlSobManager().GetSobObject(hTargetSerial)
            if not pTargetActor:
                return

            # Jump to the 1M position behind the opponent (calculate thickness)
            vPos = pTargetActor.GetPosition()
            vPos += pTargetActor.GetDirection() * -(pTargetActor.GetSobProxy().GetPLEntityDepth() + 1.0)

            sHStuff: "SWorldHeightStuff" = None
            Logic_GetWorldHeight(vPos, sHStuff)
            vPos.y = sHStuff.fFinialHeight

            vFinalLoc.x = vPos.x
            vFinalLoc.y = vPos.y
            vFinalLoc.z = vPos.z

            break
        elif pEffectData.effectCode == ACTIVE_WARP_STUN:
            pTargetActor = GetNtlSobManager().GetSobObject(hTargetSerial)
            if not pTargetActor:
                return

            # Move to target
            vPos = pTargetActor.GetPosition()
            vPos += pTargetActor.GetDirection() * (pTargetActor.GetSobProxy().GetPLEntityDepth() + 1.0)

            # Judge whether you can move
            if GetSceneManager().GetWorldAttribute(vPos) & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE:
                # If it can not move, search around the area randomly.
                while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                    vPos.x = NtlRandomNumber(pTargetActor.GetPosition().x - 1.0, pTargetActor.GetPosition().x + 1.0)
                    vPos.z = NtlRandomNumber(pTargetActor.GetPosition().z - 1.0, pTargetActor.GetPosition().z + 1.0)
                    if not (GetSceneManager().GetWorldAttribute(vPos) & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE):
                        break

            sHStuff: "SWorldHeightStuff" = None
            Logic_GetWorldHeight(vPos, sHStuff)
            vPos.y = sHStuff.fFinialHeight

            vFinalLoc.x = vPos.x
            vFinalLoc.y = vPos.y
            vFinalLoc.z = vPos.z

            break
        elif pEffectData.effectCode == ACTIVE_THROUGH_ATTACK:
            pActor = Logic_GetAvatarActor()

            pTargetActor = GetNtlSobManager().GetSobObject(hTargetSerial)
            if not pTargetActor:
                return

            vActorPos = pActor.GetPosition()
            vTargetPos = pTargetActor.GetPosition()
            vActorPos.y = vTargetPos.y = 0.0

            vDir = vTargetPos - vActorPos
            RwV3dNormalize(vDir, vDir)

            vTargetPos = vActorPos
            vTargetPos += vDir * pSkillTblData.fUse_Range_Max

            sHStuff: "SWorldHeightStuff" = None
            Logic_GetWorldHeight( vTargetPos, sHStuff )
            vTargetPos.y = sHStuff.fFinialHeight

            vFinalLoc.x = vTargetPos.x
            vFinalLoc.y = vTargetPos.y
            vFinalLoc.z = vTargetPos.z

            break
        elif pEffectData.effectCode == ACTIVE_SMOKE_MOVE:
            DBO_WARNING_MESSAGE("ACTIVE_SMOKE_MOVE TO DO")
            break
        elif pEffectData.effectCode == ACTIVE_PULL:
            pActor = Logic_GetAvatarActor()

            pTargetActor = GetNtlSobManager().GetSobObject(hTargetSerial)
            if not pTargetActor:
                return

            # Move opponent 1m in front of caster (calculate thickness).
            # The caster turns to the target when the skill starts, so use the direction to the
            # target instead of the current heading or the target lands beside the caster.
            vActorPos = pActor.GetPosition()
            vDir = pTargetActor.GetPosition() - vActorPos
            vDir.y = 0.0

            if RwV3dLength(vDir) < 0.001:
                vDir = pActor.GetDirection()

            RwV3dNormalize(vDir, vDir)

            vPos = vActorPos
            vPos += vDir * (pTargetActor.GetSobProxy().GetPLEntityDepth() + 1.0)

            # stand it on the ground at that spot, the caster's height floats or buries it on slopes
            sHStuff: "SWorldHeightStuff" = None
            Logic_GetWorldHeight(pTargetActor, vPos, sHStuff)
            vPos.y = sHStuff.fFinialHeight

            vFinalSubjectLoc.x = vPos.x
            vFinalSubjectLoc.y = vPos.y
            vFinalSubjectLoc.z = vPos.z


            break

def Logic_GetSobPlayerDogiColor(hSobPlayerHandle) -> "RwUInt8":
    pSob = GetNtlSobManager().GetSobObject(hSobPlayerHandle)
    if not pSob:
        return INVALID_BYTE

    if pSob.GetClassID() != SLCLASS_AVATAR and pSob.GetClassID() != SLCLASS_PLAYER:
        return INVALID_BYTE

    pSobPlayer = CNtlSobPlayer( pSob )

    return pSobPlayer.GetRealDogiColorIndex()

def Logic_GetDogiItemColor(pSobPlayer, bUICharacter=False */) -> "RwUInt8":
    if None == pSobPlayer:
        DBO_FAIL( "Not exist sob player" )
        return INVALID_BYTE

    pCharProxy = CNtlSobCharProxy( pSobPlayer.GetSobProxy() )

    if None == pCharProxy:
        DBO_FAIL( "Not exist player proxy of handle : " << pSobPlayer.GetSerialID() )
        return INVALID_BYTE

    pEquipItem = None

    if bUICharacter:
        pUICharacter = pCharProxy.GetUIDogiCharacter()

        if None == pUICharacter or None == pUICharacter.pUIEquipProxy:
            DBO_FAIL( "Not exist UI Character" )
            return INVALID_BYTE

        pEquipItem = pUICharacter.pUIEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_SET)  # EQUIP_SLOT_TYPE_COSTUME BY DANEOS
    else:
        pEquipItem = pCharProxy.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_SET)  # EQUIP_SLOT_TYPE_COSTUME BY DANEOS

    if None == pEquipItem or None == pEquipItem.pPLItem:
        return INVALID_BYTE

    pRGBA = pEquipItem.pPLItem.GetDogiEditedColor()

    colorREF = RGB( pRGBA.red, pRGBA.green, pRGBA.blue )

    return GetNtlPLPalette().GetIndex( PALETTETYPE_DOGI, colorREF )

def Logic_SetDogiItemColor(pSobPlayer, byColorIndex, bUICharacter=False */, bForce=False */) -> "RwBool":
    if None == pSobPlayer:
        DBO_FAIL( "Not exist sob player" )
        return False

    pCharProxy = CNtlSobCharProxy( pSobPlayer.GetSobProxy() )

    if None == pCharProxy:
        DBO_FAIL( "Not exist player proxy of handle : " << pSobPlayer.GetSerialID() )
        return False

    pEquipItem = None

    if bUICharacter:
        pUICharacter = pCharProxy.GetUIDogiCharacter()

        if None == pUICharacter or None == pUICharacter.pUIEquipProxy:
            DBO_FAIL( "Not exist UI Character" )
            return False

        if not bForce and False == pUICharacter.pUIEquipProxy.IsResourceLoadComplete():
            return False


        pEquipItem = pUICharacter.pUIEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_SET)  # EQUIP_SLOT_TYPE_COSTUME BY DANEOS
    else:
        pCharEquipProxy = pCharProxy.GetEuqipProxy()

        if not bForce and False == pCharEquipProxy.IsResourceLoadComplete():
            return False


        pEquipItem = pCharEquipProxy.GetEquipItem(EQUIP_SLOT_TYPE_COSTUME_SET)  # EQUIP_SLOT_TYPE_COSTUME BY DANEOS


    if None == pEquipItem or None == pEquipItem.pPLItem:
        return False


    colorREF = GetNtlPLPalette().GetColor( PALETTETYPE_DOGI, byColorIndex )
    color: "RwRGBA" = None

    color.red = GetRValue(colorREF)
    color.green = GetGValue(colorREF)
    color.blue = GetBValue(colorREF)
    color.alpha = 255

    pEquipItem.pPLItem.SetDogiEditedColor(color)

    return True

def Logic_GetEmblemFactor(pOutEmblemFactor, pSobActor) -> "RwBool":
    if not pOutEmblemFactor or not pSobActor:
        return False

    pCharProxy = CNtlSobCharProxy( pSobActor.GetSobProxy() )
    if not pCharProxy:
        return False

    pCharDecorationProxy = pCharProxy.GetDecorationProxy()
    if not pCharDecorationProxy:
        return False

    pEmblemFactor = pCharDecorationProxy.GetEmblemFactor()
    if not pEmblemFactor:
        return False

    pOutEmblemFactor.byTypeA = pEmblemFactor.byTypeA
    pOutEmblemFactor.byTypeB = pEmblemFactor.byTypeB
    pOutEmblemFactor.byTypeC = pEmblemFactor.byTypeC
    pOutEmblemFactor.byTypeAColor = pEmblemFactor.byTypeAColor
    pOutEmblemFactor.byTypeBColor = pEmblemFactor.byTypeBColor
    pOutEmblemFactor.byTypeCColor = pEmblemFactor.byTypeCColor

    return True

def Logic_IsSavableIndex(uiIndex, uiMaxIndex) -> "RwBool":
    if uiIndex >= uiMaxIndex:
        return False

    return True

def Logic_IsSavableIndex(uiIndex, uiMaxIndex, uiInvalidIndex) -> "RwBool":
    if uiIndex >= uiMaxIndex:
        if uiIndex != uiInvalidIndex:
            return False

    return True

def Logic_IsUsableIndex(uiIndex, uiMaxIndex) -> "RwBool":
    if uiIndex >= uiMaxIndex:
        return False

    return True

def Logic_IsUsableIndex(uiIndex, uiMaxIndex, uiInvalidIndex) -> "RwBool":
    if uiIndex >= uiMaxIndex:
        return False

    if uiIndex == uiInvalidIndex:
        return False

    return True

def Logic_IsCollisionLine(vStartPos, vEndPos, pColEntity=None*/) -> "RwBool":
    # ������Ʈ�� ���ؼ��� �浹�� �˻��Ѵ�.
    colRay: "RwLine" = None
    colRay.start = vStartPos
    colRay.end = vEndPos

    pickInfo: "SWorldPickInfo" = None
    pickInfo.fMinDist = 25.0

    if not pColEntity:
        return Collision_WorldIntersectionObjectForTarget(colRay, pickInfo)
    else:
        bReturn = Collision_WorldIntersectionObjectForTarget(colRay, pickInfo)
        pColEntity = pickInfo.pPLEntity
        return bReturn

def Logic_VehicleCollisionBriefAssign(pActor, pDestPos, pCollBrief) -> None:
    if not pActor or not pDestPos or not pCollBrief:
        return

    pSobProxy = pActor.GetSobProxy()

    pCollBrief.fCharWidth = pSobProxy.GetPLEntityWidth()
    pCollBrief.fCharHeight = pSobProxy.GetPLEntityHeight()
    pCollBrief.fCharDepth = pSobProxy.GetPLEntityDepth()

    pCollBrief.fCharHalfWidth = pCollBrief.fCharWidth * 0.5
    pCollBrief.fCharHalfHeight = pCollBrief.fCharHeight * 0.5
    pCollBrief.fCharHalfDepth = pCollBrief.fCharDepth * 0.5

    pCollBrief.vCharCurrPos = pActor.GetPosition()
    RwV3dAssignMacro( pCollBrief.vCharDestPos, pDestPos )

    pCollBrief.bCollRecursive = False
    pCollBrief.bCollMoveImPossible = False

    pCollBrief.pCollPLEntity = None

def Logic_GetVehicleCollisionAxis(pCollBrief) -> None:
    if not pCollBrief:
        return

    RwV3dSubMacro( pCollBrief.vCharFront, pCollBrief.vCharDestPos, pCollBrief.vCharCurrPos )
    pCollBrief.vCharFront.y = 0.0
    pCollBrief.fInterval = RwV3dLength( pCollBrief.vCharFront ) + pCollBrief.fCharHalfDepth + VEHICLE_COLLISION_LINE_FRONT_OFFSET

    RwV3dNormalize( pCollBrief.vCharFront, pCollBrief.vCharFront )
    RwV3dCrossProduct( pCollBrief.vCharRight, pCollBrief.vCharFront, CNtlPLGlobal.m_vYAxisV3 )
    RwV3dNormalize( pCollBrief.vCharRight, pCollBrief.vCharRight )

def Logic_GetVehicleCollisionBBox(pBox, pCollBrief) -> None:
    if not pBox or not pCollBrief:
        return

    vBoxVertex = [None] * 2  # was RwV3d[2]

    pPos = &pCollBrief.vCharCurrPos
    pFront = &pCollBrief.vCharFront
    pRight = &pCollBrief.vCharRight

    vBoxVertex[0].x = pPos.x + (pRight.x * pCollBrief.fCharHalfWidth)
    vBoxVertex[0].y = pPos.y
    vBoxVertex[0].z = pPos.z + (pFront.z * pCollBrief.fCharHalfDepth)
    vBoxVertex[1].x = pPos.x - (pRight.x * pCollBrief.fCharHalfWidth)
    vBoxVertex[1].y = pPos.y + pCollBrief.fCharHeight
    vBoxVertex[1].z = pPos.z - (pFront.z * pCollBrief.fCharHalfDepth)

    RwBBoxCalculate( pBox, vBoxVertex, 2 )

def Logic_GetVehicleCollisionLine(pLine, pCollBrief) -> None:
    if not pLine or not pCollBrief:
        return

    pPos = &pCollBrief.vCharCurrPos
    pFront = &pCollBrief.vCharFront
    pRight = &pCollBrief.vCharRight

    fLineY = pCollBrief.fCharHeight * VEHICLE_COLLISION_LINE_HEIGHT_OFFSET
    if fLineY < VEHICLE_COLLISION_LINE_LIMIT_HEIGHT:
        fLineY = VEHICLE_COLLISION_LINE_LIMIT_HEIGHT

    fLineY += pPos.y
    fRightX = pRight.x * pCollBrief.fCharHalfWidth
    fRightZ = pRight.z * pCollBrief.fCharHalfWidth

    # 占쌩억옙
    pLine[0].start.x = pPos.x
    pLine[0].start.y = fLineY
    pLine[0].start.z = pPos.z

    # 占쏙옙占쏙옙
    pLine[1].start.x = pPos.x - fRightX
    pLine[1].start.y = fLineY
    pLine[1].start.z = pPos.z - fRightZ

    # 占쏙옙占쏙옙占쏙옙
    pLine[2].start.x = pPos.x + fRightX
    pLine[2].start.y = fLineY
    pLine[2].start.z = pPos.z + fRightZ

    # Y占쏙옙 占쏙옙占쏙옙 체크 占쏙옙占쏙옙
    pLine[3].start.x = pPos.x
    pLine[3].start.y = fLineY
    pLine[3].start.z = pPos.z
    pLine[3].end.x = pLine[3].start.x
    pLine[3].end.y = pLine[3].start.y + (pCollBrief.fCharHeight * (1 - VEHICLE_COLLISION_LINE_HEIGHT_OFFSET))
    pLine[3].end.z = pLine[3].start.z

    for i in range(0, 3):
        pLine[i].end.x = pLine[i].start.x + pFront.x*pCollBrief.fInterval
        pLine[i].end.y = pLine[i].start.y
        pLine[i].end.z = pLine[i].start.z + pFront.z*pCollBrief.fInterval

def Logic_IsVehicleCollisionMove(pActor, bCollision, pCollBrief, fSpeed, bJump) -> "RwBool":
    if not pActor or not pCollBrief:
        return False

    if not GetSceneManager().GetAvailablePos( pCollBrief.vCharDestPos ):
        return False

    if not g_bColliSlantCheck:
        return True

    vCurrPos = pCollBrief.vCharCurrPos
    vDestPos = pCollBrief.vCharDestPos

    if not GetNtlWorldConcept().IsMoveableArea( pActor, vCurrPos, vDestPos ):
        return False

    dwAttr = GetSceneManager().GetWorldNormalAttribute( vDestPos )
    if (dwAttr & DBO_WORLD_ATTR_GROUP_FLAG_FORBID_ALL_MOVE):
        return False

    if bCollision:
        if pCollBrief.pCollPLEntity == None:
            return True

        if pCollBrief.pCollPLEntity.GetClassType() != PLENTITY_WORLD:
            return True

    sHStuff: "SWorldHeightStuff" = None

    if bJump:
        Logic_GetWorldHeight( vCurrPos, sHStuff )
        vCurrPos.y = sHStuff.fFinialHeight + pActor.GetRideOnHeight() / 100.

    vNormal: "RwV3d" = None
    bCollision = Logic_GetWorldHeight( vDestPos, sHStuff, vNormal )

    if not bCollision:
        return True

    if CNtlPLGlobal.m_pWHEntity:
        return True

    if sHStuff.bWaterAttr:
        return True

    vDestPos.y = sHStuff.fWorldHeight + pActor.GetRideOnHeight() / 100.

    vSub: "RwV3d" = None
    RwV3dSubMacro( vSub, vDestPos, vCurrPos )

    if vDestPos.y < vCurrPos.y:
        return True

    fLen = RwV3dLength( vSub )

    if fLen >= fSpeed / 1.5:
        return False

    RwV3d vRight, vUp
    RwV3dCrossProduct( vRight, vNormal, CNtlPLGlobal.m_vYAxisV3 )
    RwV3dNormalize( vRight, vRight )
    RwV3dCrossProduct( vUp, vNormal, vRight )
    RwV3dNormalize( vUp, vUp )
    RwV3dScale( vUp, vUp, -1.0 )

    if vUp.y >= g_fCharColliAngle:
        vStartPos = pCollBrief.vCharCurrPos

        vEndPos = pCollBrief.vCharDestPos
        vEndPos.y = vStartPos.y

        vDist = vEndPos - vStartPos

        fLen = RwV3dLength( vDist )
        if fLen < 0.01:
            return False

        RwV3dNormalize( vDist, vDist )

        # Ray�� ���̸� ���� ��� ����ش�
        vDist *= fLen + 1.5

        vEndPos = vStartPos + vDist

        sPickingInfo: "SWorldPickInfo" = None

        if not GetSceneManager().PickTerrian( vStartPos, vEndPos, sPickingInfo ):
            return True

        return False

    return True

def Logic_VehicleCollisionPositinAdjust(pCollBrief) -> None:
    if not pCollBrief:
        return

    RwV3d vFrom, vAt, vBack

    vFrom.x = pCollBrief.vCharCurrPos.x
    vFrom.y = pCollBrief.vCharCurrPos.y + pCollBrief.fCharHeight * VEHICLE_COLLISION_LINE_HEIGHT_OFFSET
    vFrom.z = pCollBrief.vCharCurrPos.z

    vAt.x = vFrom.x + pCollBrief.vCharFront.x * 100.0
    vAt.y = vFrom.y
    vAt.z = vFrom.z + pCollBrief.vCharFront.z * 100.0

    RwV3dScale( vBack, pCollBrief.vCharFront, -1.0 )

    plane: "CNtlPlane" = None
    plane.PlaneFromPointNormal( pCollBrief.vCollPos, vBack )

    pCollBrief.vAdjustCollPos = plane.SplitPoint( vFrom, vAt )

    vDelta: "RwV3d" = None
    RwV3dSubMacro( vDelta, pCollBrief.vAdjustCollPos, pCollBrief.vCharCurrPos )
    fLen = RwV3dLength( vDelta )
    fDeltaDist = fLen - pCollBrief.fCharHalfDepth - VEHICLE_COLLISION_LINE_FRONT_OFFSET

    if fDeltaDist > 0:
        pCollBrief.vAdjustCollPos.x = pCollBrief.vCharCurrPos.x + pCollBrief.vCharFront.x * fDeltaDist
        pCollBrief.vAdjustCollPos.z = pCollBrief.vCharCurrPos.z + pCollBrief.vCharFront.z * fDeltaDist
    else:
        pCollBrief.vAdjustCollPos.x = pCollBrief.vCharCurrPos.x
        pCollBrief.vAdjustCollPos.z = pCollBrief.vCharCurrPos.z

def Logic_IsVehicleCollisionNewPosition(pCollBrief) -> "RwBool":
    if not pCollBrief:
        return False

    vDelta: "RwV3d" = None
    RwV3dSubMacro( vDelta, pCollBrief.vAdjustCollPos, pCollBrief.vCharCurrPos )
    vDelta.y = 0.0

    fLen = RwV3dLength( vDelta )

    if fLen <= pCollBrief.fCharHalfDepth + VEHICLE_COLLISION_LINE_FRONT_OFFSET:
        return True

    return False

def Logic_GetVehicleCollisionNewPosition(pCollBrief, fSpeed, fElapsed) -> None:
    if not pCollBrief:
        return

    vCollNormal = pCollBrief.vCollNormal

    vCollNormal.y = 0.0
    RwV3dNormalize( vCollNormal, vCollNormal )

    RwV3d vCollLeft, vCollRight
    RwV3dCrossProduct( vCollRight, vCollNormal, CNtlPLGlobal.m_vYAxisV3 )
    RwV3dNormalize( vCollRight, vCollRight )
    RwV3dScale( vCollLeft, vCollRight, -1.0 )

    RwV3d v0, v1
    RwV3dAdd( v0, vCollRight, vCollNormal )
    RwV3dAdd( v1, vCollLeft, vCollNormal )

    RwV3dNormalize( v0, v0 )
    RwV3dNormalize( v1, v1 )

    vBack: "RwV3d" = None
    RwV3dScale( vBack, pCollBrief.vCharFront, -1.0 )

    fValue0 = fabs( RwV3dDotProduct( v0, vBack ) )
    fValue1 = fabs( RwV3dDotProduct( v1, vBack ) )
    fIncDecSpeed = 1.0 - fabs( RwV3dDotProduct( vCollNormal, vBack ) ) + 0.2
    if fIncDecSpeed > 1.0:
        fIncDecSpeed = 1.0

    if fElapsed > 1.0:
        fElapsed = 1.0

    fIncDecSpeed = fSpeed * fIncDecSpeed * fElapsed

    if fValue0 < fValue1:
        pCollBrief.vCharDestPos.x = pCollBrief.vCharCurrPos.x + vCollRight.x * fIncDecSpeed
        pCollBrief.vCharDestPos.z = pCollBrief.vCharCurrPos.z + vCollRight.z * fIncDecSpeed
    else:
        pCollBrief.vCharDestPos.x = pCollBrief.vCharCurrPos.x + vCollLeft.x * fIncDecSpeed
        pCollBrief.vCharDestPos.z = pCollBrief.vCharCurrPos.z + vCollLeft.z * fIncDecSpeed

def Logic_GetVehicleCollisionAtomicNormal(pLine, sCharInfo, pCollBrief, bJump) -> "RwBool":
    if not pLine or not pCollBrief:
        return False

    bCollision = False
    fCollDist = RwRealMAXVAL
    sCharData: "SWorldCharIntersectionData" = None
    pCollBrief.bCollJump = False

    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False

    # 占쏙옙占쏙옙占쏙옙 占싣니몌옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙(y占쏙옙 체크)占쏙옙 체크占쏙옙占쏙옙 占십는댐옙.
    nLineCnt = bJump ? VEHICLE_COLLISION_LINE_COUNT : VEHICLE_COLLISION_LINE_COUNT - 1

    for iLineIdx in range(0, nLineCnt):
        # Indoor�� ���.
        if bIndoorWorld:
            if Collision_WorldIntersectionWorldSector( pLine[iLineIdx], sCharData ):
                bCollision = True

                if sCharData.fMinDist < fCollDist:
                    RwV3dAssignMacro( pCollBrief.vCollPos, sCharData.vCollPos )
                    RwV3dAssignMacro( pCollBrief.vCollNormal, sCharData.vNormal )
                    pCollBrief.fCollDist = sCharData.fMinDist
                    fCollDist = sCharData.fMinDist

                    pCollBrief.pCollPLEntity = None

                    # ������ �浹�Ѱ��� üũ�Ѵ�.
                    if iLineIdx == VEHICLE_COLLISION_LINE_JUMP_INDEX:
                        pCollBrief.bCollJump = True

        for i in range(0, sCharInfo.byAtomicCount):
            if Collision_WorldIntersectionCharacterData( pLine[iLineIdx], sCharInfo.pAtomic[i], sCharData ):
                bCollision = True

                if sCharData.fMinDist < fCollDist:
                    RwV3dAssignMacro( pCollBrief.vCollPos, sCharData.vCollPos )
                    RwV3dAssignMacro( pCollBrief.vCollNormal, sCharData.vNormal )
                    pCollBrief.fCollDist = sCharData.fMinDist
                    fCollDist = sCharData.fMinDist

                    pCollBrief.pCollPLEntity = CNtlPLEntity( RpNtlAtomicGetData( sCharInfo.pAtomic[i] ) )

                    # ������ �浹�Ѱ��� üũ�Ѵ�.
                    if iLineIdx == CHAR_COLLISION_LINE_JUMP_INDEX:
                        pCollBrief.bCollJump = True

    return bCollision

def Logic_VehicleCollisionBegin(pActor, fSpeed, fElapsed, bJump) -> "RwUInt8":
    if not pActor:
        return False

    Logic_GetVehicleCollisionAxis( g_sColliBrief )

    # �浹�� bounding box ������ ���Ѵ�.
    box: "RwBBox" = None
    Logic_GetVehicleCollisionBBox( box, g_sColliBrief )

    # bounding box �浹�� �Ѵ�.
    byColliResult = NTL_CHARACTER_COLLI_NONE
    bBoxCollision = False, bCollision = False
    sCharInfo: "SWorldCharIntersectionInfo" = None
    bBoxCollision = Collision_WorldIntersectionCharacter( box, sCharInfo )

    # �浹�� ray�� ���Ѵ�.
    Line = [None] * CHAR_COLLISION_LINE_COUNT  # was RwLine[CHAR_COLLISION_LINE_COUNT]
    Logic_GetVehicleCollisionLine( Line, g_sColliBrief )

    # �浹�� atomic�� ����� polygon�� ã�� normal�� ���Ѵ�.
    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False

    if bBoxCollision or bIndoorWorld:
        bCollision = Logic_GetVehicleCollisionAtomicNormal( Line, sCharInfo, g_sColliBrief, bJump )

    if bCollision:
        byColliResult = g_sColliBrief.bCollJump ? NTL_CHARACTER_COLLI_OBJECT_JUMP : NTL_CHARACTER_COLLI_OBJECT
        if pActor.GetOwnerID() == Logic_GetAvatarHandle() and g_sColliBrief.pCollPLEntity:
            uiSerialId = g_sColliBrief.pCollPLEntity.GetSerialID()
            pColliSobObj = GetNtlSobManager().GetSobObject( uiSerialId )
            if pColliSobObj and pColliSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
                CNtlSLEventGenerator.TSColTriggerObject( uiSerialId )

        if Logic_IsVehicleCollisionMove( pActor, True, g_sColliBrief, fSpeed, bJump ):
            Logic_VehicleCollisionPositinAdjust( g_sColliBrief )

            if Logic_IsVehicleCollisionNewPosition( g_sColliBrief ):
                Logic_GetVehicleCollisionNewPosition( g_sColliBrief, fSpeed, fElapsed )
                g_sColliBrief.vNewPos = g_sColliBrief.vCharDestPos
                g_sColliBrief.bCollRecursive = True
            else:
                RwV3dAssignMacro( g_sColliBrief.vNewPos, g_sColliBrief.vAdjustCollPos )

            g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y
        else:
            RwV3dAssignMacro( g_sColliBrief.vNewPos, g_sColliBrief.vCharCurrPos )

            g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y

            g_sColliBrief.bCollMoveImPossible = True
    else:
        if not Logic_IsVehicleCollisionMove( pActor, False, g_sColliBrief, fSpeed, bJump ):
            RwV3dAssignMacro( g_sColliBrief.vNewPos, g_sColliBrief.vCharCurrPos )

            g_sColliBrief.bCollMoveImPossible = True
            bCollision = True

            byColliResult = NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT

    return byColliResult

def Logic_VehicleCollisionRecusive(fSpeed, fElapsed, bJump) -> "RwBool":
    Logic_GetVehicleCollisionAxis( g_sColliBrief )

    # �浹�� bounding box ������ ���Ѵ�.
    box: "RwBBox" = None
    Logic_GetVehicleCollisionBBox( box, g_sColliBrief )

    # bounding box �浹�� �Ѵ�.
    bCollision: "RwBool" = None
    sCharInfo: "SWorldCharIntersectionInfo" = None
    bCollision = Collision_WorldIntersectionCharacter( box, sCharInfo )

    # �浹�� ray�� ���Ѵ�.
    Line = [None] * CHAR_COLLISION_LINE_COUNT  # was RwLine[CHAR_COLLISION_LINE_COUNT]
    Logic_GetVehicleCollisionLine( Line, g_sColliBrief )

    # �浹�� atomic�� ����� polygon�� ã�� normal�� ���Ѵ�.
    bIndoorWorld = GetSceneManager().GetActiveWorldType() == AW_RWWORLD ? True : False
    if bCollision or bIndoorWorld:
        bCollision = Logic_GetVehicleCollisionAtomicNormal( Line, sCharInfo, g_sColliBrief, bJump )

    if bCollision:
        Logic_VehicleCollisionPositinAdjust( g_sColliBrief )

        if Logic_IsVehicleCollisionNewPosition( g_sColliBrief ):
            g_sColliBrief.bCollMoveImPossible = True

        RwV3dAssignMacro( g_sColliBrief.vNewPos, g_sColliBrief.vAdjustCollPos )

        g_sColliBrief.vNewPos.y = g_sColliBrief.vCharDestPos.y

    return bCollision

def Logic_VehicleCollisionEx(pActor, pDestPos, fSpeed, vNewPos, bCollMoveImPossible, fElapsed, bJump=False*/) -> "RwUInt8":
    if not pActor or not pDestPos:
        return 0

    Logic_VehicleCollisionBriefAssign( pActor, pDestPos, g_sColliBrief )

    byColliResult = Logic_VehicleCollisionBegin( pActor, fSpeed, fElapsed, bJump )

    if byColliResult == NTL_CHARACTER_COLLI_OBJECT and g_sColliBrief.bCollRecursive:
        Logic_VehicleCollisionRecusive( fSpeed, fElapsed, bJump )

        byColliResult = g_sColliBrief.bCollJump ? NTL_CHARACTER_COLLI_OBJECT_JUMP : NTL_CHARACTER_COLLI_OBJECT

    if byColliResult != NTL_CHARACTER_COLLI_NONE:
        bCollMoveImPossible = g_sColliBrief.bCollMoveImPossible
        RwV3dAssignMacro( vNewPos, g_sColliBrief.vNewPos )

    return byColliResult

def Logic_isEnemyTargetOcclusion(hTargetSerial) -> "RwBool":
    pActor = GetNtlSobManager().GetSobObject(hTargetSerial)
    if not pActor:
        return False

    vStartPos = GetNtlSLGlobal().GetSobAvatar().GetPosition()
    vStartPos.y += GetNtlSLGlobal().GetSobAvatar().GetSobProxy().GetPLEntityHeight() * 0.9

    vEndPos = pActor.GetPosition()
    vEndPos.y += pActor.GetSobProxy().GetPLEntityHeight() * 0.5

    return Logic_IsCollisionLine(vStartPos, vEndPos)

def Logic_IsNPCCameraMode() -> "RwBool":
    if CNtlGameCameraManager.GetInstance().FindController( CAMERA_CONTROL_NPC ):
        return True

    return False

def Logic_CancelNpcFacing() -> None:
    if Logic_IsNPCCameraMode():
        API_GetSLPacketGenerator().SendCharTargetFacing(GetNtlSLGlobal().GetNpcFacingHandle(), False)  # send packet
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_NPC)

    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_NPC_COMMU)

    GetNtlSLGlobal().SetNpcFacingHandle(INVALID_HOBJECT)

def Logic_PlayGUISound(pcFileName) -> "SOUND_HANDLE":
    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
    tSoundParam.pcFileName = pcFileName

    GetSoundManager().Play(tSoundParam)

    return tSoundParam.hHandle

def Logic_PlayItemPickUpSound(pITEM_TBLDAT) -> None:
    # �ϴ� �Ҹ��� �ϳ��̹Ƿ� null �˻����� �ʰ� �ٷ� ����Ʈ ���� ���
    #switch( pITEM_TBLDAT->byItem_Type )
    #{
    #default: break;
    #}

    Logic_PlayGUISound(GSD_SYSTEM_ICON_SELECT)

def Logic_PlayItemPutDownSound(pITEM_TBLDAT, byDestPlace) -> None:
    if not pITEM_TBLDAT:
        Logic_PlayGUISound(GSD_SYSTEM_ICON_SELECT)
        return

    match byDestPlace:
        case CONTAINER_TYPE_EQUIP:
            # 캐占쏙옙占쏙옙 占쏙옙占쏙옙창
            Logic_PlayGUISound(GSD_SYSTEM_ITEM_EQUIP)
            return
    #
    # // �Ƹ��� �Ҹ��� ������ �ϳ� �� �þ���� �ɵ� ��. �Ϲ� ���濡 ��ϵǴ� �Ҹ���...
    # // 占쏙옙占쏙옙 占쏙옙占쏙옙
    # CONTAINER_TYPE_BAG1
    # CONTAINER_TYPE_BAG2
    # CONTAINER_TYPE_BAG3
    # CONTAINER_TYPE_BAG4
    # CONTAINER_TYPE_BAG5
    # // ������ �ϴ� ���� ����ϴ� ��
    # CONTAINER_TYPE_BAGSLOT
    # Defualt
    Logic_PlayGUISound(GSD_SYSTEM_ICON_SELECT)

def Logic_CanRequestTrade() -> "bool":
    if GetNtlWorldConcept().IsEnableAction(E_ACTION_CAN_COMMUNICATION) == False:
        return False

    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_FREEPVP) == True:
        return False

    return True

def Logic_CanRequestFreeBattle() -> "bool":
    if GetNtlWorldConcept().IsEnableAction(E_ACTION_CAN_COMMUNICATION) == False:
        return False

    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_FREEPVP) == True:
        return False

    return True

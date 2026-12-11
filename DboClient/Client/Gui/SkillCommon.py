# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillCommon.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SkillCommon.cpp` (190 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SkillCommon import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Table
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from ChatCommandTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)


#/ woosungs_test 20090730
class SkillCommonLogic:  # namespace (namespaces are just classes if you squint)

    def IsLearnable(eType, pItemTblData) -> "RwBool":
        if pItemTblData:
            match eType:
                case CSkillGuiItem::
                    SKILL:
                        pass  # TODO(snake): port the rest of this
                if SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER == ExmineRQBySkill( pItemTblData, False ):
                    return True
                break
                case CSkillGuiItem::
                    HTB:
                        pass  # TODO(snake): port the rest of this
                if SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER == ExmineRQByHTB( pItemTblData ):
                    return True
                break
        return False

    def ExmineRQBySkill(pItemTblData, bExceptSelfLearn) -> "RwUInt32":
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )
        pSkillContainer = pAvatar.GetSkillContainer()

        pItemData = sSKILL_TBLDAT( pItemTblData )

        eResult = SRQ_FLAG_INITIAL

        if not ( pAvatarAttr.GetRaceFlag() & pItemData.dwPC_Class_Bit_Flag ):
            return SRQ_FLAG_NOT_LEARN_CLASS

        if True == bExceptSelfLearn and pItemData.bSelfTrain:
            return SRQ_FLAG_CAN_LEARN_BY_SELF

        if pItemData.byPC_Class_Change != INVALID_BYTE:
            if Logic_IsFirstClass( pAvatar ):
                if not pAvatarAttr.m_bCanChangeClass:
                    eResult |= SRQ_FLAG_NOT_LEARN_CHANGECLASSRIGHT
                # else 밑으로 내려가사 사용가능 검사.
            else:
                if pAvatarAttr.GetPcTbl().byClass != pItemData.byPC_Class_Change:
                    return SRQ_FLAG_NOT_LEARN_CLASS
                else:
                    return SRQ_FLAG_LEARNED

        bRequireSkillTest1 = False
        bRequireSkillTest2 = False

        if pItemData.uiRequire_Skill_Tblidx_Min_1 == INVALID_TBLIDX or pItemData.uiRequire_Skill_Tblidx_Max_1 == INVALID_TBLIDX:
            bRequireSkillTest1 = False
        else:
            bRequireSkillTest1 = True

        if pItemData.uiRequire_Skill_Tblidx_Min_2 == INVALID_TBLIDX or pItemData.uiRequire_Skill_Tblidx_Max_2 == INVALID_TBLIDX:
            bRequireSkillTest2 = False
        else:
            bRequireSkillTest2 = True

        if pAvatarAttr.GetLevel() < pItemData.byRequire_Train_Level:
            if bRequireSkillTest1 or bRequireSkillTest2:
                eResult |= SRQ_FLAG_NOT_LEARN_LEVEL
            else:
                return SRQ_FLAG_NOT_LEARN_LEVEL

        bRequreSkillPresent1 = False
        bRequreSkillPresent2 = False

        for i in range(0, NTL_MAX_PC_HAVE_SKILL):
            pSkill = pSkillContainer.GetSkill( i )
            if not pSkill:
                continue

            pSkillAttr = CNtlSobSkillAttr( pSkill.GetSobAttr() )
            pContainerData = pSkillAttr.GetSkillTbl()

            if pContainerData.tblidx / 10 == pItemData.tblidx / 10:
                return SRQ_FLAG_LEARNED
            else:
                if bRequireSkillTest1 and pItemData.uiRequire_Skill_Tblidx_Min_1 <= pContainerData.tblidx and pItemData.uiRequire_Skill_Tblidx_Max_1 >= pContainerData.tblidx:
                    bRequreSkillPresent1 = True

                if bRequireSkillTest2 and pItemData.uiRequire_Skill_Tblidx_Min_2 <= pContainerData.tblidx and pItemData.uiRequire_Skill_Tblidx_Max_2 >= pContainerData.tblidx:
                    bRequreSkillPresent2 = True

        if ( bRequireSkillTest1 and not bRequreSkillPresent1 ) or ( bRequireSkillTest2 and not bRequreSkillPresent2 ):
            eResult |= SRQ_FLAG_NOT_LEARN_SKILL

        if eResult == SRQ_FLAG_INITIAL:
            return SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER
        else:
            return eResult

    def ExmineRQByHTB(pItemTblData) -> "RwUInt32":
        #SRQ_FLAG_NOT_LEARN_LEVEL = 0x02,					// 레벨이 낮아 스킬을 배울 수 없다.
        #SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER = 0x04,			// 스킬마스터에게 스킬을 배울 수 있다.
        #SRQ_FLAG_LEARNED	= 0x0100,						// 이미 배운 스킬이다.

        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )
        pSkillContainer = pAvatar.GetSkillContainer()

        pItemData = sHTB_SET_TBLDAT( pItemTblData )

        if not ( pAvatarAttr.GetRaceFlag() & pItemData.dwPC_Class_Bit_Flag ):
            return SRQ_FLAG_NOT_LEARN_CLASS

        if pAvatarAttr.GetLevel() < pItemData.byRequire_Train_Level:
            return SRQ_FLAG_NOT_LEARN_LEVEL
        else:
            if pSkillContainer.GetHTBSkillFromTableId( pItemData.tblidx ):
                return SRQ_FLAG_LEARNED

        return SRQ_FLAG_CAN_LEARN_BY_SKILLMASTER

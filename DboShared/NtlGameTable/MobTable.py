# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/MobTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/MobTable.cpp` (795 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CMobTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    m_mapMobTableList.clear()

def Init(self) -> None:
    m_mapMobTableList.clear()

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewMob = sMOB_TBLDAT
        if None == pNewMob:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewMob
            return None

        m_dwCodePage = dwCodePage
        return pNewMob

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pMob = pvTable
        if False != IsBadReadPtr(pMob, len(*pMob)):
            return False

        del pMob

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    pTbldat = pvTable
    pExistTbldat = None

    if False == pTbldat.bValidity_Able:
        return False

    #  [9/27/2006 zeroera] : 임시 : 일단 X, Z의 평균값을 계산하여 결정한다. ( 원형 or 박스 확실히 결정하자 )
    pTbldat.fRadius = ( ( pTbldat.fRadius_X + pTbldat.fRadius_Z ) * 0.5 )


    if bReload:
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            CopyMemory( pTbldat, pExistTbldat, pTbldat.GetDataSize() )
            # 데이타의 해제를 위한 false 반환
            return True

    if bUpdate:  #for tables inside localize folder
        pExistTbldat = FindData( pTbldat.tblidx )
        if pExistTbldat:
            m_mapTableList.erase( pTbldat.tblidx )

    if False == m_mapTableList.insert( dict.value_type(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    iter = m_mapMobTableList.find( pTbldat.dwMobGroup )
    if MobEnd() == iter:
        if False == m_mapMobTableList.insert( MOB_TABLEVAL(pTbldat.dwMobGroup, pTbldat.tblidx)).second:
            _ASSERTE( 0 )
            return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pMob = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.bValidity_Able = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            pMob.Name = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Text")):
            READ_STRING( bstrData, pMob.szNameText, _countof(pMob.szNameText) )
            READ_STRINGW( bstrData, pMob.wszNameText, _countof(pMob.wszNameText) )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Model")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRING(bstrData, pMob.szModel, _countof(pMob.szModel))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.byLevel = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Mob_Group")):
            pMob.dwMobGroup = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Mob_Kind")):
            pMob.wMob_Kind = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Exp")):
            pMob.dwExp = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Grade")):
            pMob.byGrade = READ_BYTE( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Battle_Attribute")):
            pMob.byBattle_Attribute = READ_BYTE( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Mob_type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.byMob_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Ai_Bit_Flag")):
            pMob.dwAi_Bit_Flag = READ_BITFLAG( bstrData, 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_LP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.dwBasic_LP = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("LP_Regeneration")):
            pMob.wLP_Regeneration = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_EP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasic_EP = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("EP_Regeneration")):
            pMob.wEP_Regeneration = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.byAttack_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Physical_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasic_Physical_Offence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Energy_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasic_Energy_Offence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Physical_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasic_Physical_Defence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Energy_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasic_Energy_Defence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Str")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicStr = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Con")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicCon = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Foc")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicFoc = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dex")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicDex = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Sol")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicSol = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Eng")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBasicEng = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Scale")):
            pMob.fScale = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Walk_Speed_Origin")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fWalk_Speed_Origin = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Walk_Speed")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fWalk_Speed = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Run_Speed_Origin")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRun_Speed_Origin = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Run_Speed")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRun_Speed = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Radius_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRadius_X = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Radius_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRadius_Z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Speed_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wAttack_Speed_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Cool_Time")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wAttackCoolTime = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fAttack_Range = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Attack_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wAttack_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Dodge_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wDodge_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Block_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBlock_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Curse_Success_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wCurse_Success_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Curse_Tolerance_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wCurse_Tolerance_Rate = READ_WORD( bstrData, pstrDataName.c_str() )

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Stomachache_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wStomachacheDefence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Poison_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wPoisonDefence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bleed_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBleedDefence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Burn_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wBurnDefence = READ_WORD( bstrData, pstrDataName.c_str() )

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Sight_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wSight_Range = READ_BYTE( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Scan_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wScan_Range = READ_BYTE( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Animation_Quantity")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.byAttack_Animation_Quantity = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Use_Skill_Time_"), wcslen(NTL_W("Use_Skill_Time_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
                swprintf( szBuffer, 1024, NTL_W("Use_Skill_Time_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pMob.wUse_Skill_Time[ i ] = READ_WORD( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Use_Skill_Tblidx_"), wcslen(NTL_W("Use_Skill_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
                swprintf( szBuffer, 1024, NTL_W("Use_Skill_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pMob.use_Skill_Tblidx[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Use_Skill_Basis_"), wcslen(NTL_W("Use_Skill_Basis_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
                swprintf( szBuffer, 1024, NTL_W("Use_Skill_Basis_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pMob.byUse_Skill_Basis[ i ] = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Use_Skill_LP_"), wcslen(NTL_W("Use_Skill_LP_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
                swprintf( szBuffer, 1024, NTL_W("Use_Skill_LP_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pMob.wUse_Skill_LP[ i ] = READ_WORD( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        #		else if (0 == wcscmp(pstrDataName->c_str(), L"Drop_Item_Tblidx"))
        #		{
        #			pMob->drop_Item_Tblidx = READ_DWORD( bstrData );
        #		}
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Zenny")):
            pMob.dwDrop_Zenny = READ_DWORD( bstrData, 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Zenny_Rate")):
            pMob.fDrop_Zenny_Rate = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Visible_Sight_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.byVisible_Sight_Range = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Fly_Height")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fFly_Height = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Camera_Bone_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            READ_STRING(bstrData, pMob.szCamera_Bone_Name, _countof(pMob.szCamera_Bone_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ILLust")):
            READ_STRING(bstrData, pMob.szILLust, _countof(pMob.szILLust))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Size")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.bSize = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Animation")):
            pMob.bSpawn_Animation = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dialog_Group")):
            pMob.dwDialogGroup = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("TMQ_Point")):
            pMob.wTMQPoint = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Quest_Tblidx")):
            pMob.dropQuestTblidx = READ_DWORD( bstrData )

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("idxBigBag1")):
            pMob.idxBigBag1 = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byDropRate1")):
            pMob.byDropRate1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byTryCount1")):
            pMob.byTryCount1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("idxBigBag2")):
            pMob.idxBigBag1 = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byDropRate2")):
            pMob.byDropRate1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byTryCount2")):
            pMob.byTryCount1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("idxBigBag3")):
            pMob.idxBigBag1 = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byDropRate3")):
            pMob.byDropRate1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("byTryCount3")):
            pMob.byTryCount1 = READ_BYTE( bstrData, pstrDataName.c_str() )

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Alliance_Idx")):
            pMob.dwAllianceIdx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Aggro_Max_Count")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.wAggroMaxCount = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Show_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            #			pMob->bShow_Name = READ_BOOL( bstrData, pstrDataName->c_str() );
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Property")):
            pass  # TODO(snake): port the rest of this
            #			pMob->byProperty = READ_BYTE( bstrData, pstrDataName->c_str() );
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("HTB_Block_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            #			pMob->byHtbBlockRate = READ_BYTE( bstrData, pstrDataName->c_str() );
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Aggro_Point")):
            pMob.wBasic_Aggro_Point = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Knockdown_Block_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            #			pMob->byKnockDownBlockRate = READ_BYTE( bstrData, pstrDataName->c_str() );
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Sight_Angle")):
            pMob.wSightAngle = READ_WORD( bstrData, pstrDataName.c_str(), 180 )


        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attribute_Bit_Flag")):
            pMob.dwNpcAttributeFlag = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Immunity_Bit_Flag")):
            pMob.dwImmunity_Bit_Flag = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("IsDragonballDrop")):
            pMob.bIsDragonBallDrop = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Class")):
            pMob.wMonsterClass = READ_WORD( bstrData, pstrDataName.c_str(), 180 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("UseRace")):
            pMob.wUseRace = READ_WORD( bstrData, pstrDataName.c_str(), 180 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("RewardExpRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRewardExpRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("RewardZennyRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fRewardZennyRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("FormulaOffset")):
            pMob.dwFormulaOffset = READ_DWORD( bstrData )

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_LP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_LP = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_LPRegen")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_LPRegen = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_PhyOffence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_PhyOffence = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_EngOffence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_EngOffence = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_PhyDefence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_PhyDefence = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_EngDefence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_EngDefence = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_AttackRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_AttackRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_DodgeRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_DodgeRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingPhyOffenceRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingPhyOffenceRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingEngOffenceRate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingEngOffenceRate = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("SettingRate_Defence_Role")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pMob.fSettingRate_Defence_Role = READ_FLOAT( bstrData, pstrDataName.c_str() )


        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)

def FindTblidxByGroup(self, dwMobGroup) -> "TBLIDX":
    if INVALID_TBLIDX == dwMobGroup:
        return INVALID_TBLIDX

    iter: "MOB_TABLEIT" = None
    iter = m_mapMobTableList.find(dwMobGroup)
    if MobEnd() == iter:
        return None

    return (iter.second)

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload and bUpdate == False:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sMOB_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %u wAggroMaxCount %u byVisible_Sight_Range %u dwMobGroup %u exp %u \n", pTableData->tblidx, pTableData->byVisible_Sight_Range, pTableData->dwMobGroup, pTableData->dwExp, pTableData->wTMQPoint);
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    if not (False != bLoop): break  # end of do-while

    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True

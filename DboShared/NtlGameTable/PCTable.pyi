# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/PCTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/PCTable.h` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

DBO_MAX_LENGTH_MODEL_NAME = 32

# 모든 캐릭터들의 공통 속성 데이타
# #pragma pack(push, 4)
@dataclass  # was a struct
class sCHAR_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)
    self.dwBasic_LP: "int" = None
    self.wBasic_EP: "WORD" = None
    self.wBasic_Physical_Defence: "WORD" = None
    self.wBasic_Energy_Defence: "WORD" = None

    self.wBasicStr: "WORD" = None
    self.wBasicCon: "WORD" = None
    self.wBasicFoc: "WORD" = None
    self.wBasicDex: "WORD" = None
    self.wBasicSol: "WORD" = None
    self.wBasicEng: "WORD" = None

    self.fScale: "float" = None
    self.wAttack_Speed_Rate: "WORD" = None  # 맨손 공격시의 애니메이션 속도에 대한 %
    self.byAttack_Type: "BYTE" = None
    self.fAttack_Range: "float" = None
    self.wAttack_Rate: "WORD" = None
    self.wDodge_Rate: "WORD" = None
    self.wBlock_Rate: "WORD" = None
    self.wCurse_Success_Rate: "WORD" = None
    self.wCurse_Tolerance_Rate: "WORD" = None
    self.fRadius: "float" = None
    self.wBasic_Aggro_Point: "WORD" = None
    # #if !defined(_MSC_VER)  (preprocessor? i barely know her)
    # MSVC never reuses a base class's tail padding; the Itanium ABI (Linux) does for non-POD bases
    # (sTBLDAT has a vtable), which would pull the first members of sBOT_TBLDAT/sMOB_TBLDAT/sNPC_TBLDAT
    # 4 bytes back and break the .rdf layout. Fill the padding explicitly (same size as on Windows).
    self.wLinuxTailPadding: "WORD" = None
    # #endif
# #pragma pack(pop)

# PC
# #pragma pack(push, 4)
@dataclass  # was a struct
class sPC_TBLDAT(sCHAR_TBLDAT):
    # public:  (we are all consenting adults here)
    self.byRace: "BYTE" = None
    self.byGender: "BYTE" = None
    self.byClass: "BYTE" = None
    self.prior_Class_Tblidx: "TBLIDX" = None
    self.dwClass_Bit_Flag: "DWORD" = None
    self.szModel_Child = [None] * NTL_MAX_LENGTH_MODEL_NAME + 1  # was char[ NTL_MAX_LENGTH_MODEL_NAME + 1 ]
    self.szModel_Adult = [None] * NTL_MAX_LENGTH_MODEL_NAME + 1  # was char[ NTL_MAX_LENGTH_MODEL_NAME + 1 ]

    self.fChild_Run_Speed_Origin: "float" = None
    self.fChild_Run_Speed: "float" = None
    self.fAdult_Run_Speed_Origin: "float" = None
    self.fAdult_Run_Speed: "float" = None
    self.fChild_Fly_Speed_Origin: "float" = None
    self.fChild_Fly_Speed: "float" = None
    self.fAdult_Fly_Speed_Origin: "float" = None
    self.fAdult_Fly_Speed: "float" = None
    self.fChild_Dash_Speed_Origin: "float" = None
    self.fChild_Dash_Speed: "float" = None
    self.fAdult_Dash_Speed_Origin: "float" = None
    self.fAdult_Dash_Speed: "float" = None
    self.fChild_Accel_Speed_Origin: "float" = None
    self.fChild_Accel_Speed: "float" = None
    self.fAdult_Accel_Speed_Origin: "float" = None
    self.fAdult_Accel_Speed: "float" = None

    self.wBasic_RP: "WORD" = None
    self.wBasic_Physical_Offence: "WORD" = None
    self.wBasic_Energy_Offence: "WORD" = None

    self.dwWeightLimit: "DWORD" = None

    self.byLevel_Up_LP: "BYTE" = None
    self.byLevel_Up_EP: "BYTE" = None
    self.byLevel_Up_RP: "BYTE" = None
    self.byLevel_Up_Physical_Offence: "BYTE" = None
    self.byLevel_Up_Physical_Defence: "BYTE" = None
    self.byLevel_Up_Energy_Offence: "BYTE" = None
    self.byLevel_Up_Energy_Defence: "BYTE" = None

    self.fLevel_Up_Str: "float" = None
    self.fLevel_Up_Con: "float" = None
    self.fLevel_Up_Foc: "float" = None
    self.fLevel_Up_Dex: "float" = None
    self.fLevel_Up_Sol: "float" = None
    self.fLevel_Up_Eng: "float" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CPCTable(CTable):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, dwCodePage) -> "bool": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # public:  (we are all consenting adults here)

    def FindData(self, tblidx) -> "sTBLDAT": ...

    def GetPcTbldat(self, byRace, byClass, byGender) -> "sTBLDAT": ...

    def SetPcTbldat(self, byRace, byClass, byGender, pTbldat) -> "bool": ...



    # protected:  (we are all consenting adults here)

    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CPCTable.m_pwszSheetList[0])

    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...

    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # protected:  (we are all consenting adults here)

    sTBLDAT * m_aPcTbldat[RACE_COUNT][PC_CLASS_COUNT][GENDER_COUNT]


    # private:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

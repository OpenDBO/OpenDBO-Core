# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CommonConfigTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/CommonConfigTable.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#created 5.5.2015
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT = 10
NON_NPC_MERCHANT_IDX_COUNT = 6
NON_NPC_MERCHANT_BUYSELL_COUNT = 6

# #pragma pack(push, 4)

@dataclass  # was a struct
class sNON_NPC_MERCHANT_DATA:
    self.m_aTblIdxMerchant = [None] * NON_NPC_MERCHANT_IDX_COUNT  # was TBLIDX[NON_NPC_MERCHANT_IDX_COUNT]
    self.m_abyBuySellRate = [None] * NON_NPC_MERCHANT_BUYSELL_COUNT  # was BYTE[NON_NPC_MERCHANT_BUYSELL_COUNT]

@dataclass  # was a struct
class sCOMMONCONFIG_VALUE_DATA:
    self.adwValue = [None] * COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT  # was DWORD[COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT]

@dataclass  # was a struct
class sCOMMONCONFIG_TBLDAT(sTBLDAT):

    # public:  (we are all consenting adults here)

    self.wstrName: "NtlWString" = None
    self.wstrValue = [None] * COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT  # was NtlWString[COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT]

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

class CCommonConfigTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwCodePage) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...
    def FindCommonConfig(self, tblidx) -> "sCOMMONCONFIG_VALUE_DATA": ...

    # "OverweightEffect1..N" rows: adwValue[0] = weight rate base in percent, adwValue[1..] = skill tblidx
    def GetOverweightEffectCount(self) -> "BYTE":
        return m_byOverweightEffectCount
    def GetOverweightLevel(self, fWeightRate) -> "BYTE": ...  # 0 = not overweight
    def GetOverweightEffect(self, byLevel) -> "sCOMMONCONFIG_VALUE_DATA": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self) -> "WCHAR":
        return &(CCommonConfigTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    def ReadByte(self, rDest, wstrValue, byMaxValue) -> "bool": ...

    def ReadDWORD(self, rDest, wstrValue, dwMaxValue) -> "bool": ...

    def ReadTBLIDX(self, rDest, wstrValue, dwMaxTblidx) -> "bool": ...

    def ReadFLOAT(self, rDest, wstrValue, fMaxValue) -> "bool": ...

    def ReadSTR(self, pDest, dwDestLength, wstrSrc) -> "bool": ...

    def GetBinaryText(self, wstrValue, serializer) -> "bool": ...
    def PutBinaryText(self, wstrValue, serializer) -> None: ...


    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...



    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    # sNON_NPC_MERCHANT_DATA m_aNonNPCMerchant[3];
    # DWORD	m_dwMaterialDecompositionConstant;
    # BYTE	m_byAdmissionDayMax[2];
    #
    # DWORD	m_dwOverweightEffectCount;
    # DWORD	m_adwOverweightEffectRangeBase[10];
    # TBLIDX	m_aOverweightEffectSkillTblidx[10][8];
    #
    # TBLIDX	m_aRevivalAftereffectSkillTblidx[5];
    # TBLIDX	m_aRevivalAftereffectSkillTblidx_PCBang[5];
    # DWORD	m_dwRevivalAftereffectValue[4];
    # DWORD	m_dwRevivalAftereffectValue_PCBang[4];
    #
    # BYTE	m_aClassRoleplay[21][3];
    # BYTE	m_aDungeonTypeMaxRole[4][3];

    dict m_mapCommonConfigValueList

    self.m_byOverweightEffectCount: "BYTE" = None
    self.m_aOverweightEffectTblidx = [None] * COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT  # was TBLIDX[COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT]

# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CommonConfigTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/CommonConfigTable.cpp` (554 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)


# DWORD
COMMONCONFIG_TBLDAT_SET_DWORD = lambda  table_loc, valuename, maxvalue: None
if False == ReadDWORD( valuename, pTbldat.wstrValue[table_loc], maxvalue):
    \
{ \
CTable.CallErrorCallbackFunction( \ NTL_W("[File] : %s\n[Error] : Invalid Value. (Field Name = %s, Value = %s)"), \ m_wszXmlFileName, pTbldat.wstrName.c_str(), pTbldat.wstrValue[table_loc].c_str() ); \
return False
\

const WCHAR* CCommonConfigTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_mapCommonConfigValueList.clear()

    m_byOverweightEffectCount = 0
    for i in range(0, COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT):
        m_aOverweightEffectTblidx[i] = INVALID_TBLIDX

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewHelp = sCOMMONCONFIG_TBLDAT
        if None == pNewHelp:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewHelp
            return None

        m_dwCodePage = dwCodePage
        return pNewHelp

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable
        if False != IsBadReadPtr(pHelp, len(*pHelp)):
            return False

        del pHelp

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable


    #map
    data = sCOMMONCONFIG_VALUE_DATA
    def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
        def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
            def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                    def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                        def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                            def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                                def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                                    def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                                        def COMMONCONFIG_TBLDAT_SET_DWORD(INVALID_DWORD):
                                            m_mapCommonConfigValueList[pTbldat.tblidx] = data

    # remember the overweight rows by name, their tblidx isn't fixed
    s_wszOverweightEffect = NTL_W("OverweightEffect")
    s_nOverweightEffectLength = _countof(s_wszOverweightEffect) - 1

    if pTbldat.wstrName == NTL_W("OverweightEffectCount"):
        dwCount = data.adwValue[0]
        if dwCount > COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT:
            dwCount = COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT

        m_byOverweightEffectCount = dwCount
    elif 0 == pTbldat.wstrName.compare(0, s_nOverweightEffectLength, s_wszOverweightEffect):
        nLevel = _wtoi(pTbldat.wstrName.c_str() + s_nOverweightEffectLength)
        if nLevel >= 1 and nLevel <= COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT:
            m_aOverweightEffectTblidx[nLevel - 1] = pTbldat.tblidx

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pHelp.tblidx = READ_DWORD( bstrData )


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

def FindCommonConfig(self, tblidx) -> "sCOMMONCONFIG_VALUE_DATA":
    if 0 == tblidx:
        return None

    dict.iterator iter

    iter = m_mapCommonConfigValueList.find(tblidx)
    if m_mapCommonConfigValueList.end() == iter:
        return None

    return (iter.second)

def GetOverweightLevel(self, fWeightRate) -> "BYTE":
    byLevel = 0

    for i in range(1, m_byOverweightEffectCount + 1):
        pData = GetOverweightEffect(i)
        if pData == None or pData.adwValue[0] == INVALID_DWORD:
            continue

        if fWeightRate >= pData.adwValue[0]:
            byLevel = i

    return byLevel

def GetOverweightEffect(self, byLevel) -> "sCOMMONCONFIG_VALUE_DATA":
    if byLevel == 0 or byLevel > m_byOverweightEffectCount:
        return None

    if m_aOverweightEffectTblidx[byLevel - 1] == INVALID_TBLIDX:
        return None

    return FindCommonConfig(m_aOverweightEffectTblidx[byLevel - 1])

import iostream  # surely this is on PyPI
def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    while 0 < serializer.GetDataSize():
        pTableData = sCOMMONCONFIG_TBLDAT
        if None == pTableData:
            Destroy()
            return False

        # tblidx
        if serializer.GetDataSize() < len(pTableData.tblidx):
            del pTableData
            Destroy()
            return False

        serializer >> pTableData.tblidx

        # name
        if False == GetBinaryText( pTableData.wstrName, serializer):
            del pTableData
            Destroy()
            return False


        # value
        if False == GetBinaryText( pTableData.wstrValue[0], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[1], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[2], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[3], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[4], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[5], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[6], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[7], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[8], serializer):
            del pTableData
            Destroy()
            return False

        if False == GetBinaryText( pTableData.wstrValue[9], serializer):
            del pTableData
            Destroy()
            return False


        # printf("pTableData->tblidx %d \n", pTableData->tblidx);
        # std::wcout << pTableData->wstrName << "\n\n";
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData


    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    # the rows hold std::wstring members, so they are written field by field in the layout LoadFromBinary
    # reads (tblidx, then each text as a WORD length and its characters), never as raw memory
    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        serializer << pTableData.tblidx
        PutBinaryText(pTableData.wstrName, serializer)

        for i in range(0, COMMONCONFIG_MAX_TBLDAT_VALUE_COUNT):
            PutBinaryText(pTableData.wstrValue[i], serializer)

    return True

def PutBinaryText(self, wstrValue, serializer) -> None:
    serializer << wstrValue.size()
    serializer.In(wstrValue.c_str(), (wstrValue.size() * len(WCHAR)))

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadByte(self, rDest, wstrValue, byMaxValue) -> "bool":
    nTemp = INVALID_BYTE

    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if 0 > nTemp or byMaxValue < nTemp:
        rDest = INVALID_BYTE
        return False

    rDest = nTemp
    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadDWORD(self, rDest, wstrValue, dwMaxValue) -> "bool":
    nTemp = INVALID_DWORD
    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if dwMaxValue < nTemp:
        rDest = INVALID_DWORD
        return False

    rDest = nTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadTBLIDX(self, rDest, wstrValue, dwMaxTblidx) -> "bool":
    nTemp = INVALID_TBLIDX
    if 0 != wstrValue.size():
        nTemp = _wtoi64(wstrValue.c_str())

    if dwMaxTblidx < nTemp:
        rDest = INVALID_TBLIDX

        return False

    rDest = nTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadFLOAT(self, rDest, wstrValue, fMaxValue) -> "bool":
    fTemp = INVALID_FLOAT

    if 0 != wstrValue.size():
        fTemp = _wtof(wstrValue.c_str())

    if fMaxValue < fTemp:
        rDest = INVALID_FLOAT
        return False

    rDest = fTemp

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReadSTR(self, pDest, dwDestLength, wstrSrc) -> "bool":
    # #ifdef _DEVEL  (preprocessor? i barely know her)
    if False != IsBadWritePtr( pDest, len(WCHAR) * dwDestLength):
        # #else
        if None == pDest:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            #- yoshiki : To log system!
            return False

    if wstrSrc.c_str()[0] != NTL_W('@'):
        if dwDestLength < (wstrSrc.length() + 1):
            if None != m_pfnErrorCallback:
                CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"), m_wszXmlFileName, wstrSrc.c_str(), wstrSrc.length(), dwDestLength - 1)

            return False
        else:
            wcscpy_s( pDest, dwDestLength, wstrSrc.c_str())
    else:
        pDest[0] = NTL_W('\0')

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetBinaryText(self, wstrValue, serializer) -> "bool":
    # text length
    wTextLength = 0
    if serializer.GetDataSize() < len(wTextLength):
        return False

    serializer >> wTextLength


    # value
    if serializer.GetDataSize() < (wTextLength * len(WCHAR)):
        return False

    pwszText = WCHAR[wTextLength + 1]
    if None == pwszText:
        return False

    serializer.Out(pwszText, wTextLength * len(WCHAR))
    pwszText[wTextLength] = NTL_W('\0')

    wstrValue = pwszText

    del pwszText

    return True

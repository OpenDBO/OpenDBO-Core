# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TextAllTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/TextAllTable.cpp` (833 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)

const WCHAR* CTextTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self, arg1):
    Init()

def __del__(self, arg1):
    Destroy()

def Create(self, dwCodePage, nField, nType) -> "BOOL":
    m_nField = nField
    m_nType = nType

    if False == CTable.Create(dwCodePage):
        return False

    return True

def AllocNewTable(self, pwszSheetName, dwCodePage) -> "VOID":
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pNewText = sTEXT_TBLDAT
        if None == pNewText:
            return None

        cpInfo: "CPINFO" = None
        if not GetCPInfo( dwCodePage, cpInfo ):
            del pNewText
            return None

        m_dwCodePage = dwCodePage
        return pNewText

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pText = pvTable
        if IsBadReadPtr( pText, len( *pText ) ):
            return False

        del pText

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if not m_mapTableList.insert( std.pair<TBLIDX,sTBLDAT*>( pTbldat.tblidx, pTbldat ) ).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, eType, bstrData) -> "bool":
    if 0 == wcscmp( pwszSheetName, NTL_W("Table_Data_KOR") ):
        pChatCommand = pvTable

        if eType == INDEX:
            pChatCommand.tblidx = READ_DWORD( bstrData )
        elif eType == TEXT:
            if False == READ_STR( pChatCommand.wstrText, bstrData):
                return False
        else:
            _ASSERT( 0 )
            return False
    else:
        _ASSERT(0)
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    pvTable
    pwszSheetName
    pstrDataName
    bstrData

    return True

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload and bUpdate == False:
        Reset()

    byMargin = 1
    serializer >> byMargin

    while 0 < serializer.GetDataSize():
        pTableData = sTEXT_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        wTextLength = 0
        if serializer.GetDataSize() < len(pTableData.tblidx) + len(wTextLength):
            #- yoshiki : To log system!

            del pTableData
            Destroy()
            return False
        serializer >> pTableData.tblidx
        serializer >> wTextLength

        if serializer.GetDataSize() < (wTextLength * len(WCHAR)):
            #- yoshiki : To log system!
            del pTableData

            Destroy()
            return False

        pwszText = WCHAR[wTextLength + 1]
        if None == pwszText:
            #- yoshiki : To log system!
            del pTableData

            Destroy()
            return False
        serializer.Out(pwszText, wTextLength * len(WCHAR))
        pwszText[wTextLength] = NTL_W('\0')

        pTableData.wstrText = pwszText

        del pwszText

        #  [4/26/2008 zeroera] : 설명 : 실패하더라도 Load의 종료여부는 File Loading에서 결정한다
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData


    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        serializer << pTableData.tblidx
        serializer << ((pTableData.wstrText).size())
        serializer.In((pTableData.wstrText).c_str(), ((pTableData.wstrText).size() * len(WCHAR)))

    return True

def InitializeFromXmlDoc(self, pXmlDoc, pwszFileName, bReload, bUpdate) -> "bool":
    if None == pXmlDoc:
        return False

    rowXPathFormat: "BSTR" = None
    rowXPathFormat = .SysAllocString( NTL_W("/dataroot/%s/F%d") )
    wszXPath = [None] * CNtlXMLDoc.MAX_UNICODE_XPATH_LENGTH+1  # was WCHAR[CNtlXMLDoc::MAX_UNICODE_XPATH_LENGTH+1]

    dwSheetIndex = 0
    ppwszSheetList = GetSheetListInWChar()

    bstr = None

    while ppwszSheetList[dwSheetIndex]:
        swprintf_s<_countof(wszXPath)>( wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], m_nField )

        pIndexNodeList = None
        pIndexNodeList = pXmlDoc.SelectNodeList( wszXPath )
        if not pIndexNodeList:
            .SysFreeString( rowXPathFormat )

            return False

        nIndexLength = 0
        if FAILED( pIndexNodeList.get_length( nIndexLength ) ):
            pIndexNodeList.Release()
            .SysFreeString( rowXPathFormat )

            return False

        swprintf_s<_countof(wszXPath)>( wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], m_nField + 1 )

        pTextNodeList = None
        pTextNodeList = pXmlDoc.SelectNodeList( wszXPath )
        if not pTextNodeList:
            pIndexNodeList.Release()
            .SysFreeString( rowXPathFormat )

            return False

        nTextLength = 0
        if FAILED( pTextNodeList.get_length( nTextLength ) ):
            pIndexNodeList.Release()
            pTextNodeList.Release()
            .SysFreeString( rowXPathFormat )

            return False

        if nTextLength != nIndexLength:
            pIndexNodeList.Release()
            pTextNodeList.Release()
            .SysFreeString( rowXPathFormat )

            return False

        # 제목은 버린다.
        for j in range(0, nIndexLength):
            pvTable = AllocNewTable( ppwszSheetList[dwSheetIndex], m_dwCodePage )
            if not pvTable:
                pIndexNodeList.Release()
                pTextNodeList.Release()
                .SysFreeString( rowXPathFormat )

                return False

            pCellNode = None
            pDataNode = None

            if FAILED( pIndexNodeList.get_item( j, pCellNode ) ):
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString(rowXPathFormat)

                return False

            if not pCellNode:
                #DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] );
                #break;
                bstr = NTL_W("")
                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], INDEX, bstr)

                continue

            if FAILED( pCellNode.get_firstChild( pDataNode ) ):
                pCellNode.Release()
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString( rowXPathFormat )

                return False

            if not pDataNode:
                #pCellNode->Release();
                #DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] );
                #break;
                bstr = NTL_W("")
                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], INDEX, bstr)

                continue

            if FAILED( pDataNode.get_text( bstr ) ):
                .SysFreeString(bstr)
                pDataNode.Release()
                pCellNode.Release()
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString( rowXPathFormat )

                return False

            SetTableData( pvTable, ppwszSheetList[dwSheetIndex], INDEX, bstr )

            .SysFreeString(bstr)
            pCellNode.Release()
            pDataNode.Release()

            pCellNode = None
            pDataNode = None

            if FAILED( pTextNodeList.get_item( j, pCellNode ) ):
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString(rowXPathFormat)

                return False

            if not pCellNode:
                #DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] );
                #break;

                bstr = NTL_W("")
                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], INDEX, bstr)

                continue

            if FAILED( pCellNode.get_firstChild( pDataNode ) ):
                #- yoshiki : TODO!(Get the field name)
                CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, j - 1, NTL_W("FIELD_NAME!"))

                pCellNode.Release()
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString( rowXPathFormat )

                return False

            if not pDataNode:
                # #if 0  (preprocessor? i barely know her)
                #- yoshiki : TODO!(Get the field name)
                CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, j - 1, NTL_W("FIELD_NAME!"))

                pCellNode.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                _ASSERT( 0 )  # Index는 있고 Data는 공란인경우.
                break
                # #endif

                bstr = NTL_W("")
                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], INDEX, bstr)

                continue

            if FAILED( pDataNode.get_text( bstr ) ):
                .SysFreeString(bstr)
                pDataNode.Release()
                pCellNode.Release()
                pIndexNodeList.Release()
                pTextNodeList.Release()
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )
                .SysFreeString( rowXPathFormat )

                return False

            SetTableData( pvTable, ppwszSheetList[dwSheetIndex], TEXT, bstr )

            .SysFreeString(bstr)
            pCellNode.Release()
            pDataNode.Release()

            if not AddTable( pvTable, bReload, bUpdate ):
                DeallocNewTable( pvTable, ppwszSheetList[dwSheetIndex] )

        pIndexNodeList.Release()
        pTextNodeList.Release()
        dwSheetIndex += 1

    .SysFreeString( rowXPathFormat )

    return True

def Destroy(self, arg1) -> "VOID":
    m_nField = -1
    m_nType = -1

def Init(self, arg1) -> "VOID":
    m_nField = -1
    m_nType = -1

def FindData(self, tblidx) -> "sTBLDAT":
    if not tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find( tblidx )
    if End() == iter:
        return None

    return ( iter.second )

def GetText(self, tblidx) -> "NtlWString":
    wstrBuf: "NtlWString" = None

    GetText( tblidx, wstrBuf )

    return wstrBuf

def GetText(self, tblidx, pwstr) -> "BOOL":
    pData = sTEXT_TBLDAT( FindData( tblidx ) )

    # WCHAR buf[256];

    if not pData:
        #  swprintf_s( buf, 256, L"%d Tbl %u Index is Invalid", m_nType, tblidx );
        #  *pwstr = buf;
        *pwstr = NTL_W(" ")

        return False
    elif not wcscmp( pData.wstrText.c_str(), NTL_W("") ):
        #  swprintf_s( buf, 256, L"%d Tbl %u Index is Invalid", m_nType, tblidx );
        #  *pwstr = buf;
        *pwstr = NTL_W(" ")

        return False

    *pwstr = pData.wstrText

    return True

def GetZoneName(self, tblidx, pwstr) -> "BOOL":
    GetText( tblidx, pwstr )
    pos: "NtlWString.size_type" = None

    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        GetErrorText( tblidx, pwstr )
        return False
    pwstr.erase( pos )

    return True

def GetZoneName(self, tblidx) -> "NtlWString":
    wstrText: "NtlWString" = None

    GetZoneName( tblidx, wstrText )

    return wstrText

def GetSectorName(self, tblidx, pwstr) -> "BOOL":
    GetText( tblidx, pwstr )

    pos: "NtlWString.size_type" = None
    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        GetErrorText( tblidx, pwstr )
        return False
    pwstr.erase( 0, pos + 1 )

    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        GetErrorText( tblidx, pwstr )
        return False
    pwstr.erase( pos )

    return True

def GetSectorName(self, tblidx) -> "NtlWString":
    wstrText: "NtlWString" = None

    GetSectorName( tblidx, wstrText )

    return wstrText

def GetAreaName(self, tblidx, pwstr) -> "BOOL":
    GetText( tblidx, pwstr )
    pos: "NtlWString.size_type" = None

    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        GetErrorText( tblidx, pwstr )
        return False
    pwstr.erase( 0, pos + 1 )

    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        GetErrorText( tblidx, pwstr )
        return False
    pwstr.erase( 0, pos + 1 )

    pos = pwstr.find( NTL_W(";") )
    if pos == NtlWString.npos:
        *pwstr = NTL_W("Last Semicolon")
        return False
    pwstr.erase( pos )

    return True

def GetAreaName(self, tblidx) -> "NtlWString":
    wstrText: "NtlWString" = None

    GetAreaName( tblidx, wstrText )

    return wstrText

def GetErrorText(self, tblidx, pwString) -> "VOID":
    buf = [None] * 256  # was WCHAR[256]
    swprintf_s( buf, 256, NTL_W("TextTable::MapName Error : %u Index is Wrong"), tblidx )
    (*pwString) = buf

def __init__(self, arg1):
    ZeroMemory( m_pTextTable, len( m_pTextTable ) )

    m_dwCodePage = 0

def __del__(self, arg1):
    Destroy()

def Create(self, dwCodePage) -> "BOOL":
    m_dwCodePage = dwCodePage

    return True

def Destroy(self, arg1) -> "VOID":
    Reset()

    m_eTableLoadType = TABLE_LOAD_TYPE_NORMAL

    m_dwCodePage = 0

def TypeToField(self, eType) -> "INT":
    return 2 * eType + 1

def Reset(self) -> None:
    for nTableType in range(0, TABLE_COUNT):
        if None != m_pTextTable[nTableType]:
            del m_pTextTable[nTableType]
            m_pTextTable[nTableType] = None

def LoadFromXml(self, pszFileName) -> "bool":
    pwszFileName = Ntl_MB2WC(pszFileName)
    if None == pwszFileName:
        return False

    bResult = LoadFromXml(pwszFileName)

    Ntl_CleanUpHeapStringW(pwszFileName)

    return bResult

def LoadFromXml(self, pwszFileName) -> "bool":
    Reset()

    for nTableType in range(0, TABLE_COUNT):
        pTable = CTextTable
        if None == pTable:
            #- yoshiki : To log system!

            Destroy()
            return False

        if False == pTable.Create(m_dwCodePage, TypeToField(nTableType), nTableType):
            #- yoshiki : To log system!

            del pTable

            Destroy()
            return False

        if False == pTable.LoadFromXml( pwszFileName, False, False ):
            #- yoshiki : To log system!

            del pTable

            Destroy()
            return False

        m_pTextTable[nTableType] = pTable

    return True

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload and bUpdate == False:
        Reset()

    #printf("serializer.GetDataSize() %u \n", serializer.GetDataSize());
    while 0 < serializer.GetDataSize():
        nTableType = 0
        nPayloadLength = 0
        if serializer.GetDataSize() < len(nTableType) + len(nPayloadLength):
            #- yoshiki : To log system!
            Destroy()
            return False
        serializer >> nTableType
        serializer >> nPayloadLength

        if TABLE_COUNT <= nTableType:
            #- yoshiki : To log system!
            Destroy()
            return False

        pTable = None
        if GetTableLoadType() == TABLE_LOAD_TYPE_OVERRIDING:
            pTable = GetTextTbl((CTextAllTable.TABLETYPE)nTableType)
            if not pTable:
                Destroy()
                return False

            SetTableLoadType(TABLE_LOAD_TYPE_OVERRIDING)
        else:
            pTable = CTextTable
            if None == pTable:
                #- yoshiki : To log system!
                Destroy()
                return False

            if False == pTable.Create(m_dwCodePage, TypeToField(nTableType), nTableType):
                #- yoshiki : To log system!
                del pTable

                Destroy()
                return False

        partialSerializer: "CNtlSerializer" = None
        serializer.Out(partialSerializer, nPayloadLength)

        if False == pTable.LoadFromBinary(partialSerializer, bReload, bUpdate ):
            #- yoshiki : To log system!
            print("if ( false == pTable->LoadFromBinary(partialSerializer, false, false ) ) \n")

            del pTable

            Destroy()
            return False

        m_pTextTable[nTableType] = pTable


    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    partialSerializer: "CNtlSerializer" = None

    for nIndex in range(0, TABLE_COUNT):
        if None != m_pTextTable[nIndex]:
            nTableType = nIndex

            m_pTextTable[nIndex].SaveToBinary(partialSerializer)

            serializer << nTableType
            serializer << partialSerializer.GetDataSize()

            serializer.In(partialSerializer.GetData(), partialSerializer.GetDataSize())

    return True

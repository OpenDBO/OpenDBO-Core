# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/Table.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/Table.cpp` (798 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	Table.cpp
#
#	Begin		:	2006-03-09
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from Table import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)

Dbo_TableErrorCallback CTable.m_pfnErrorCallback = None
void* CTable.m_pvErrorCallbackArg = None

def __init__(self):
    Init()

def __del__(self):
    # Check destruction guard
    if m_bIsBeingDestroyed:
        return

    m_bIsBeingDestroyed = True
    Destroy()

def Create(self, dwCodePage) -> "bool":
    m_dwCodePage = dwCodePage

    return True

def Destroy(self) -> None:
    Reset()

def Init(self) -> None:
    m_mapTableList.clear()

    .ZeroMemory(m_wszXmlFileName, len(m_wszXmlFileName))

def Reset(self) -> None:
    # Check destruction guard
    if m_bIsBeingDestroyed:
        return

    # Check if the map is initialized
    if m_mapTableList.empty():
        return

    while True:  # was: for(TABLEIT it = m_mapTableList.begin(); it != m_mapTableList.end();)  TODO(snake): figure out what this loop does
        pTable = it.second

        # Ensure pTable is valid before deletion
        if pTable:
            del pTable  # Free the memory
            pTable = None  # Clear the pointer after deletion

        it = m_mapTableList.erase(it)  # Erase returns the next iterator

    # Clear the map after all elements have been deleted
    m_mapTableList.clear()

    # Clear the XML file name
    .ZeroMemory(m_wszXmlFileName, len(m_wszXmlFileName))

def LoadFromXml(self, pszFileName, bReload, bUpdate) -> "bool":
    pwszFileName = Ntl_MB2WC(pszFileName)
    if None == pwszFileName:
        return False

    bResult = LoadFromXml(pwszFileName, bReload, bUpdate)

    Ntl_CleanUpHeapStringW(pwszFileName)

    return bResult

def LoadFromXml(self, pwszFileName, bReload, bUpdate) -> "bool":
    if None == pwszFileName:
        return False

    doc: "CNtlXMLDoc" = None
    doc.Create()

    bstrErrorReasonString: "BSTR" = None
    lLineNumber = 0

    if False == doc.Load(pwszFileName, lLineNumber, bstrErrorReasonString):
        doc.Destroy()
        CTable.CallErrorCallbackFunction("[File] : %S REASON[%S] LineNumber[%u])", pwszFileName, bstrErrorReasonString, lLineNumber )
        .SysFreeString(bstrErrorReasonString)
        _ASSERTE( not "Table data Load Fail")
        return False

    return InitializeFromXmlDoc(doc, pwszFileName, bReload, bUpdate)

def HexToDec(self, pwszHexString) -> "DWORD":
    if None == pwszHexString:
        return 0

    dwValue = 0

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if NTL_W('0') <= *pwszHexString and NTL_W('9') >= *pwszHexString:
            dwValue = dwValue * 16
            dwValue = dwValue + (*pwszHexString - NTL_W('0'))
        elif NTL_W('a') <= *pwszHexString and NTL_W('f') >= *pwszHexString:
            dwValue = dwValue * 16
            dwValue = dwValue + 10 + (*pwszHexString - NTL_W('a'))
        elif NTL_W('A') <= *pwszHexString and NTL_W('F') >= *pwszHexString:
            dwValue = dwValue * 16
            dwValue = dwValue + 10 + (*pwszHexString - NTL_W('A'))
        else:
            break

        pwszHexString += 1
    if not (bLoop != False): break  # end of do-while

    return dwValue

def InitializeFromXmlDoc(self, pXmlDoc, pwszFileName, bReload, bUpdate) -> "bool":
    if None == pXmlDoc:
        return False

    if False == bReload:
        Reset()

    # Stores the XML file name.
    if True:  # scoped block (python does not have those, so here is an if)
        wcsncpy_s<_countof(m_wszXmlFileName)>(m_wszXmlFileName, pwszFileName, _countof(m_wszXmlFileName) - 1)
        m_wszXmlFileName[_countof(m_wszXmlFileName) - 1] = NTL_W('\0')

    rowXPathFormat: "BSTR" = None
    rowXPathFormat = .SysAllocString(NTL_W("/dataroot/%s[%d]"))
    wszXPath = [None] * CNtlXMLDoc.MAX_UNICODE_XPATH_LENGTH + 1  # was WCHAR[CNtlXMLDoc::MAX_UNICODE_XPATH_LENGTH + 1]

    dwSheetIndex = 0
    ppwszSheetList = GetSheetListInWChar()

    while None != ppwszSheetList[dwSheetIndex]:
        swprintf_s<_countof(wszXPath)>(wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], 0)

        pAttributeNameNode = None
        pAttributeNameNode = pXmlDoc.SelectSingleNode(wszXPath)
        if None == pAttributeNameNode:
            .SysFreeString(rowXPathFormat)

            return False
        pAttributeNameNodeList = None
        hResult = pAttributeNameNode.get_childNodes(pAttributeNameNodeList)
        if S_OK != hResult:
            pAttributeNameNode.Release()
            .SysFreeString(rowXPathFormat)

            return False

        length = 0
        if FAILED(pAttributeNameNodeList.get_length(length)):
            pAttributeNameNodeList.Release()
            pAttributeNameNode.Release()
            .SysFreeString(rowXPathFormat)

            return False

        bstr = None
        dict mapAttributeMapping

        # Retrieves field names.
        for i in range(0, length):
            pCellNode = None
            pDataNode = None
            if FAILED(pAttributeNameNodeList.get_item(i, pCellNode)):
                pAttributeNameNode.Release()
                pAttributeNameNodeList.Release()
                .SysFreeString(rowXPathFormat)

                return False
            if None == pCellNode:
                break

            if FAILED(pCellNode.get_firstChild(pDataNode)):
                pCellNode.Release()
                pAttributeNameNode.Release()
                pAttributeNameNodeList.Release()
                .SysFreeString(rowXPathFormat)

                return False
            if None == pDataNode:
                CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : A field name may be null.(Index : %d)", pwszFileName, i)

                pCellNode.Release()
                break

            if FAILED(pDataNode.get_text(bstr)):
                .SysFreeString(bstr)
                pDataNode.Release()
                pCellNode.Release()
                pAttributeNameNode.Release()
                pAttributeNameNodeList.Release()
                .SysFreeString(rowXPathFormat)

                return False

            mapAttributeMapping.insert(std.pair<long, NtlWString>(i, NtlWString(bstr)))

            .SysFreeString(bstr)
            pDataNode.Release()
            pCellNode.Release()
        pAttributeNameNode.Release()
        pAttributeNameNodeList.Release()

        iRowIndex = 1

        # Retrieves data.
        bLoop = True
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pRoot = None
            pRow = None
            swprintf_s<_countof(wszXPath)>(wszXPath, rowXPathFormat, ppwszSheetList[dwSheetIndex], iRowIndex)

            pRoot = pXmlDoc.SelectSingleNode(wszXPath)
            if None == pRoot:
                break

            hResult = pRoot.get_childNodes(pRow)
            if S_OK != hResult:
                pRoot.Release()
                .SysFreeString(rowXPathFormat)

                return False

            pvTable = AllocNewTable(ppwszSheetList[dwSheetIndex], m_dwCodePage)
            if None == pvTable:
                pRow.Release()
                .SysFreeString(rowXPathFormat)

                return False

            bIsEndOfSheet = False

            for i in range(0, length):
                pCellNode = None
                pDataNode = None

                dict.iterator mapIt
                mapIt = mapAttributeMapping.find(i)
                if mapAttributeMapping.end() == mapIt:
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pCellNode.Release()
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)

                    return False

                if FAILED(pRow.get_item(i, pCellNode)):
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)

                    return False

                if None == pCellNode:
                    if 0 == i:
                        bIsEndOfSheet = True
                        break
                    else:
                        bstr = NTL_W("")
                        SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt.second), bstr)

                        continue


                if FAILED(pCellNode.get_firstChild(pDataNode)):
                    CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt.second).c_str())

                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pCellNode.Release()
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)

                    return False

                if None == pDataNode:
                    CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt.second).c_str())

                    pCellNode.Release()

                    if 0 == i:
                        DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                        bIsEndOfSheet = True
                        break
                    else:
                        bstr = NTL_W("")
                        SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt.second), bstr)

                        continue

                if FAILED(pDataNode.get_text(bstr)):
                    pDataNode.Release()
                    pCellNode.Release()
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)

                    return False

                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt.second), bstr)

                .SysFreeString(bstr)
                pDataNode.Release()
                pCellNode.Release()

            pRow.Release()

            if False == bIsEndOfSheet:
                if False == AddTable( pvTable, bReload, bUpdate ):
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])

                iRowIndex += 1
            else:
                bLoop = False
        if not (False != bLoop): break  # end of do-while

        dwSheetIndex += 1

    .SysFreeString(rowXPathFormat)

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_CHAR(self, bstr, pwszFieldName, chInvalidValue) -> "char":
    if CheckInvalidValue( bstr ):
        return chInvalidValue

    nTemp = _wtoi64(bstr)
    if nTemp < -128 or nTemp > 127:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = char, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return chInvalidValue

    return nTemp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_BYTE(self, bstr, pwszFieldName, byInvalidValue) -> "BYTE":
    if CheckInvalidValue( bstr ):
        return byInvalidValue

    dwTemp = _wtoi64(bstr)
    if dwTemp >= INVALID_BYTE:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = BYTE, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return byInvalidValue

    return dwTemp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_WORD(self, bstr, pwszFieldName, wInvalidValue) -> "WORD":
    if CheckInvalidValue( bstr ):
        return wInvalidValue

    dwTemp = _wtoi64(bstr)
    if dwTemp >= INVALID_WORD:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = WORD, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return wInvalidValue

    return dwTemp


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_FLOAT(self, bstr, pwszFieldName, fInvalidValue) -> "float":
    if CheckInvalidValue( bstr ):
        return fInvalidValue

    fTemp = _wtof(bstr)
    if fTemp >= INVALID_FLOAT:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = float, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return fInvalidValue

    return fTemp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_DOUBLE(self, bstr, pwszFieldName, dInvalidValue) -> "DOUBLE":
    if CheckInvalidValue( bstr ):
        return dInvalidValue

    dTemp = _wtof(bstr)
    if dTemp >= INVALID_DOUBLE:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = double, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return dInvalidValue

    return dTemp

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_BOOL(self, bstr, pwszFieldName, bInvalidlValue) -> "bool":
    if CheckInvalidValue( bstr ):
        return bInvalidlValue

    dwTemp = _wtoi64(bstr)
    if dwTemp > True:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The value exceeds the max. value of the field!(Field Name = %s, Field Type = bool, Value = %s)"), m_wszXmlFileName, pwszFieldName, bstr)
        return bInvalidlValue


    return ( wcscmp( NTL_W("0"), bstr ) ? True : False )


#-----------------------------------------------------------------------------------
#		Purpose	: string 읽기
#		Return	: 성공 - true, 실패 - false
#-----------------------------------------------------------------------------------
def READ_STR(self, rDest, bstr, lpszInvalidValue=""*/) -> "bool":
    if True == CheckInvalidValue(bstr):
        rDest = lpszInvalidValue
        return True

    nStrLen = WideCharToMultiByte( GetACP(), 0, bstr, -1, None, 0, None, None )
    pBuffer = char[ nStrLen ]
    if pBuffer:
        WideCharToMultiByte( GetACP(), 0, bstr, -1, pBuffer, nStrLen, None, None )
        rDest = pBuffer
        del pBuffer
    else:
        _ASSERT( 0 )  # 메모리 할당 실패

        return False

    return True


#-----------------------------------------------------------------------------------
#		Purpose	: string 읽기
#		Return	: 성공 - true, 실패 - false
#-----------------------------------------------------------------------------------
def READ_STR(self, rDest, bstr, lpwszInvalidValue=""*/) -> "bool":
    if True == CheckInvalidValue(bstr):
        rDest = lpwszInvalidValue
        return False

    rDest = bstr

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_STRING(self, bstr, pszBuffer, dwBufferLength, pszInvalidValue) -> "bool":
    # #ifdef _DEVEL  (preprocessor? i barely know her)
    if False != IsBadWritePtr(pszBuffer, len(char) * dwBufferLength) or None == pszInvalidValue:
        # #else
        if None == pszBuffer or None == pszInvalidValue:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            #- yoshiki : To log system!
            return False

    if False == CheckInvalidValue(bstr):
        nRequiredBytes = .WideCharToMultiByte(m_dwCodePage, 0, bstr, -1, None, 0, None, None)
        if dwBufferLength < nRequiredBytes:
            if None != m_pfnErrorCallback:
                CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"), m_wszXmlFileName, bstr, nRequiredBytes, dwBufferLength - 1)

            return False
        else:
            .WideCharToMultiByte(m_dwCodePage, 0, bstr, -1, pszBuffer, dwBufferLength, None, None)
    else:
        strcpy_s(pszBuffer, dwBufferLength, pszInvalidValue)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def READ_STRINGW(self, bstr, pwszBuffer, dwBufferLength, pwszInvalidValue) -> "bool":
    # #ifdef _DEVEL
    if False != IsBadWritePtr(pwszBuffer, len(WCHAR) * dwBufferLength) or None == pwszInvalidValue:
        # #else
        if None == pwszBuffer or None == pwszInvalidValue:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            #- yoshiki : To log system!
            return False

    if False == CheckInvalidValue(bstr):
        if dwBufferLength < (wcslen(bstr) + 1):
            if None != m_pfnErrorCallback:
                CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : The string[%s]'s length[%u] is bigger than the max. length[%u]"), m_wszXmlFileName, bstr, wcslen(bstr), dwBufferLength - 1)

            return False
        else:
            wcscpy_s(pwszBuffer, dwBufferLength, bstr)
    else:
        wcscpy_s(pwszBuffer, dwBufferLength, pwszInvalidValue)

    return True

#-----------------------------------------------------------------------------------
#		Purpose	: @를 넣으면 안되는 곳에 넣으면 Assert
#		Return	:
#-----------------------------------------------------------------------------------
# void CTable::CheckNegativeInvalid(char* pszFormatString, BSTR bstr)
# {
# if( CheckInvalidValue( bstr ) )
# {
# char szErrorMessage[1024 + 1];
#
# va_list args;
# va_start(args, pszFormatString);
# vsprintf_s<_countof(szErrorMessage)>(szErrorMessage, pszFormatString, args);
# va_end(args);
# _ASSERTE( pszFormatString );
# _ASSERTE( !"@를 넣을 수 없는 필드입니다.");
# }
# }
#-----------------------------------------------------------------------------------
#		Purpose	: @를 넣으면 안되는 곳에 넣으면 Assert
#		Return	:
#-----------------------------------------------------------------------------------
def CheckNegativeInvalid(self, pwszFormatString, bstr) -> None:
    if CheckInvalidValue( bstr ):
        pwszFormatString
        # WCHAR wszErrorMessage[1024 + 1];
        # char szErrorMessage[1024 + 1];
        #
        # va_list args;
        # va_start(args, pwszFormatString);
        # vswprintf_s<_countof(wszErrorMessage)>(wszErrorMessage, pwszFormatString, args);
        # va_end(args);
        #
        # ::WideCharToMultiByte(::GetACP(), 0, pwszFormatString, -1, szErrorMessage, _countof(szErrorMessage), NULL, NULL);
        # _ASSERTE( szErrorMessage );
        _ASSERTE( not "@를 넣을 수 없는 필드입니다.")

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetErrorCallbackFunction(self, pfnErrorCallback, pvErrorCallbackArg) -> None:
    m_pfnErrorCallback = pfnErrorCallback
    m_pvErrorCallbackArg = pvErrorCallbackArg


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CallErrorCallbackFunction(self, pszFormatString, *args) -> None:
    if None != m_pfnErrorCallback:
        szErrorMessage = [None] * 1024 + 1  # was char[1024 + 1]

        args: "va_list" = None
        va_start(args, pszFormatString)
        vsprintf_s<_countof(szErrorMessage)>(szErrorMessage, pszFormatString, args)
        va_end(args)

        m_pfnErrorCallback(szErrorMessage, m_pvErrorCallbackArg)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CallErrorCallbackFunction(self, pwszFormatString, *args) -> None:
    if None != m_pfnErrorCallback:
        wszErrorMessage = [None] * 1024 + 1  # was WCHAR[1024 + 1]
        szErrorMessage = [None] * 1024 + 1  # was char[1024 + 1]

        args: "va_list" = None
        va_start(args, pwszFormatString)
        vswprintf_s<_countof(wszErrorMessage)>(wszErrorMessage, pwszFormatString, args)
        va_end(args)

        .WideCharToMultiByte(.GetACP(), 0, wszErrorMessage, -1, szErrorMessage, _countof(szErrorMessage), None, None)
        m_pfnErrorCallback(szErrorMessage, m_pvErrorCallbackArg)

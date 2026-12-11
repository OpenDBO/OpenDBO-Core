# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/CheckTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/CheckTable.cpp` (349 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	CheckTable.cpp
#
#	Begin		:	2006-08-03
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Desc		:
#
#************************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from CheckTable import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, pwszFileName, dwCodePage) -> "bool":
    if None == pwszFileName:
        Destroy()
        return False

    doc: "CNtlXMLDoc" = None
    doc.Create()

    if False == doc.Load(pwszFileName):
        doc.Destroy()
        Destroy()
        return False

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
        pAttributeNameNode = doc.SelectSingleNode(wszXPath)
        if None == pAttributeNameNode:
            .SysFreeString(rowXPathFormat)
            doc.Destroy()
            Destroy()
            return False
        pAttributeNameNodeList = None
        hResult = pAttributeNameNode.get_childNodes(pAttributeNameNodeList)
        if S_OK != hResult:
            pAttributeNameNode.Release()
            .SysFreeString(rowXPathFormat)
            doc.Destroy()
            Destroy()
            return False

        length = 0
        if FAILED(pAttributeNameNodeList.get_length(length)):
            pAttributeNameNodeList.Release()
            pAttributeNameNode.Release()
            .SysFreeString(rowXPathFormat)
            doc.Destroy()
            Destroy()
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
                doc.Destroy()
                Destroy()
                return False
            if None == pCellNode:
                break

            if FAILED(pCellNode.get_firstChild(pDataNode)):
                pCellNode.Release()
                pAttributeNameNode.Release()
                pAttributeNameNodeList.Release()
                .SysFreeString(rowXPathFormat)
                doc.Destroy()
                Destroy()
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
                doc.Destroy()
                Destroy()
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

            pRoot = doc.SelectSingleNode(wszXPath)
            if None == pRoot:
                .SysFreeString(rowXPathFormat)
                break

            hResult = pRoot.get_childNodes(pRow)
            if S_OK != hResult:
                pRoot.Release()
                .SysFreeString(rowXPathFormat)
                doc.Destroy()
                Destroy()
                return False

            pvTable = AllocNewTable(ppwszSheetList[dwSheetIndex], dwCodePage)
            if None == pvTable:
                pRow.Release()
                .SysFreeString(rowXPathFormat)
                doc.Destroy()
                Destroy()

                return False

            bIsEndOfSheet = False

            for i in range(0, length):
                pCellNode = None
                pDataNode = None

                if FAILED(pRow.get_item(i, pCellNode)):
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)
                    doc.Destroy()
                    Destroy()

                    return False

                if None == pCellNode:
                    if 0 == i:
                        bIsEndOfSheet = True
                        break
                    else:
                        continue

                dict.iterator mapIt
                mapIt = mapAttributeMapping.find(i)
                if mapAttributeMapping.end() == mapIt:
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pCellNode.Release()
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)
                    doc.Destroy()
                    Destroy()

                    return False

                if FAILED(pCellNode.get_firstChild(pDataNode)):
                    CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt.second).c_str())

                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pCellNode.Release()
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)
                    doc.Destroy()
                    Destroy()

                    return False

                if None == pDataNode:
                    CTable.CallErrorCallbackFunction("[File] : %S\n[Error] : Table data is null.(Row Index : %d, Field Name = %S)", pwszFileName, iRowIndex - 1, (mapIt.second).c_str())

                    pCellNode.Release()

                    if 0 == i:
                        DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                        bIsEndOfSheet = True
                        break
                    else:
                        continue

                if FAILED(pDataNode.get_text(bstr)):
                    pDataNode.Release()
                    pCellNode.Release()
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])
                    pRow.Release()
                    .SysFreeString(rowXPathFormat)
                    doc.Destroy()
                    Destroy()

                    return False

                SetTableData(pvTable, ppwszSheetList[dwSheetIndex], &(mapIt.second), bstr)

                .SysFreeString(bstr)
                pDataNode.Release()
                pCellNode.Release()
            pRow.Release()

            if False == bIsEndOfSheet:
                if False == AddTable(pvTable, ppwszSheetList[dwSheetIndex]):
                    DeallocNewTable(pvTable, ppwszSheetList[dwSheetIndex])

                iRowIndex += 1
            else:
                bLoop = False
        if not (False != bLoop): break  # end of do-while

        dwSheetIndex += 1

    .SysFreeString(rowXPathFormat)

    doc.Destroy()

    return True

def Create(self, pszFileName, dwCodePage) -> "bool":
    if None == pszFileName:
        return False

    wszUnicodeFileName = [None] * CNtlXMLDoc.MAX_UNICODE_FILE_NAME_LENGTH + 1  # was WCHAR[CNtlXMLDoc::MAX_UNICODE_FILE_NAME_LENGTH + 1]
    ZeroMemory(wszUnicodeFileName, len(wszUnicodeFileName))

    iWrittenChars = .MultiByteToWideChar(.GetACP(), 0, pszFileName, -1, wszUnicodeFileName, CNtlXMLDoc.MAX_UNICODE_FILE_NAME_LENGTH)
    wszUnicodeFileName[CNtlXMLDoc.MAX_UNICODE_FILE_NAME_LENGTH] = NTL_W('\0')

    if 0 == iWrittenChars:
        return False

    return Create(wszUnicodeFileName, dwCodePage)

def Destroy(self) -> None:
    for it in range(m_mapTableList.begin(), m_mapTableList.end()):
        del it.second

    m_mapTableList.clear()

    .ZeroMemory(m_wszXmlFileName, len(m_wszXmlFileName))

def Init(self) -> None:
    m_mapTableList.clear()

    .ZeroMemory(m_wszXmlFileName, len(m_wszXmlFileName))

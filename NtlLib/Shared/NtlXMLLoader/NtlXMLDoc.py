# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/NtlXMLDoc.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/NtlXMLDoc.cpp` (524 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
# #if defined(_WIN32)	// Linux: NtlXMLDocLinux.cpp (pugixml)  (preprocessor? i barely know her)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
import comdef  # surely this is on PyPI
import atlbase  # surely this is on PyPI
from NtlXMLDoc import *  # noqa: F403 (it is fine)
##include "NtlAssert.h"


class CCoInit:
    # public:  (we are all consenting adults here)
    def __init__(self):
        .CoInitialize( None )

    def __del__(self):
        .CoUninitialize()

g_CoInit: "CCoInit" = None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self) -> "bool":
    if None != m_pXMLDocument:
        return False

    hResult: "HRESULT" = None

    hResult = .CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&m_pXMLDocument)
    if FAILED(hResult):
        .CoInitialize( None )
        hResult = .CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&m_pXMLDocument)
        if FAILED(hResult):
            Destroy()
            return False

    if None == m_pXMLDocument:
        Destroy()
        return False

    hResult = m_pXMLDocument.put_async(VARIANT_FALSE)
    if FAILED(hResult):
        Destroy()
        return False

    hResult = m_pXMLDocument.put_validateOnParse(VARIANT_FALSE)
    if FAILED(hResult):
        Destroy()
        return False

    hResult = m_pXMLDocument.put_resolveExternals(VARIANT_FALSE)
    if FAILED(hResult):
        Destroy()
        return False

    return True

def Destroy(self) -> "bool":
    if None != m_pXMLDocument:
        m_pXMLDocument.Release()
        m_pXMLDocument = None

    m_bIsFileLoaded = False

    return True

def Init(self) -> None:
    m_pXMLDocument = None
    m_bIsFileLoaded = False
def Load(self, pwszFileName, lLineNumber, bstrErrorReasonString) -> "bool":
    if False != m_bIsFileLoaded:
        return False

    status = VARIANT_FALSE
    hResult = m_pXMLDocument.load(pwszFileName, status)
    if FAILED(hResult):
        return False

    if VARIANT_FALSE == status:
        pXMLError = None
        m_pXMLDocument.get_parseError(pXMLError)

        #BSTR bstrErrorReasonString;
        #LONG lLineNumber = 0;
        bstrSrcText: "BSTR" = None
        lLinePosition = 0

        pXMLError.get_srcText(bstrSrcText)
        pXMLError.get_reason(bstrErrorReasonString)
        pXMLError.get_line(lLineNumber)
        pXMLError.get_linepos(lLinePosition)

        #::SysFreeString(*bstrErrorReasonString);

        pXMLError.Release()

        return False

    m_bIsFileLoaded = True

    return True

def Load(self, pwszFileName) -> "bool":
    if False != m_bIsFileLoaded:
        return False

    status = VARIANT_FALSE
    hResult = m_pXMLDocument.load(pwszFileName, status)
    if FAILED(hResult):
        return False

    if VARIANT_FALSE == status:
        pXMLError = None
        m_pXMLDocument.get_parseError(pXMLError)

        bstrErrorReasonString: "BSTR" = None
        lLineNumber = 0
        bstrSrcText: "BSTR" = None
        lLinePosition = 0

        pXMLError.get_srcText(bstrSrcText)
        pXMLError.get_reason(bstrErrorReasonString)
        pXMLError.get_line(lLineNumber)
        pXMLError.get_linepos(lLinePosition)

        .SysFreeString(bstrErrorReasonString)

        pXMLError.Release()

        return False

    m_bIsFileLoaded = True

    return True

def Load(self, pszFileName) -> "bool":
    if False != m_bIsFileLoaded:
        return False

    wszUnicodeFileName = [None] * MAX_UNICODE_FILE_NAME_LENGTH + 1  # was WCHAR[MAX_UNICODE_FILE_NAME_LENGTH + 1]
    ZeroMemory(wszUnicodeFileName, len(WCHAR) * (MAX_UNICODE_FILE_NAME_LENGTH + 1))

    iWrittenChars = .MultiByteToWideChar(GetACP(), 0, pszFileName, -1, wszUnicodeFileName, MAX_UNICODE_FILE_NAME_LENGTH)
    wszUnicodeFileName[MAX_UNICODE_FILE_NAME_LENGTH] = NTL_W('\0')

    if 0 == iWrittenChars:
        return False

    return Load(wszUnicodeFileName)

def LoadXML(self, szXMLBuffer) -> "bool":
    USES_CONVERSION

    if False != m_bIsFileLoaded:
        return False

    return LoadXML(A2W(szXMLBuffer))

def LoadXML(self, wszXMLBuffer) -> "bool":
    if False != m_bIsFileLoaded:
        return False

    status: "VARIANT_BOOL" = None
    hResult = m_pXMLDocument.loadXML(wszXMLBuffer, status)

    if FAILED(hResult):
        return False

    if VARIANT_FALSE == status:
        pXMLError = None
        m_pXMLDocument.get_parseError(pXMLError)

        bstrErrorReasonString: "BSTR" = None
        pXMLError.get_reason(bstrErrorReasonString)
        .SysFreeString(bstrErrorReasonString)

        pXMLError.Release()

        return False

    m_bIsFileLoaded = True

    return True


def SelectSingleNode(self, pwszXPath) -> "IXMLDOMNode":
    if False == m_bIsFileLoaded:
        return None
    if None == pwszXPath:
        return None

    pXMLNode = None

    bstrXPath = .SysAllocString(pwszXPath)
    hResult = m_pXMLDocument.selectSingleNode(bstrXPath, pXMLNode)
    if FAILED(hResult):
        .SysFreeString(bstrXPath)
        return None

    .SysFreeString(bstrXPath)
    return pXMLNode

def SelectSingleNode(self, pszXPath) -> "IXMLDOMNode":
    if False == m_bIsFileLoaded:
        return None

    wszUnicodeXPath = [None] * MAX_UNICODE_XPATH_LENGTH + 1  # was WCHAR[MAX_UNICODE_XPATH_LENGTH + 1]
    ZeroMemory(wszUnicodeXPath, len(WCHAR) * (MAX_UNICODE_XPATH_LENGTH + 1))

    iWrittenChars = .MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, MAX_UNICODE_XPATH_LENGTH)
    wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH] = NTL_W('\0')

    if 0 == iWrittenChars:
        return None

    return SelectSingleNode(wszUnicodeXPath)

def SelectNodeList(self, pwszXPath) -> "IXMLDOMNodeList":
    if False == m_bIsFileLoaded:
        return None
    if None == pwszXPath:
        return None

    pXMLNodeList = None

    bstrXPath = .SysAllocString(pwszXPath)
    hResult = m_pXMLDocument.selectNodes(bstrXPath, pXMLNodeList)
    if FAILED(hResult):
        .SysFreeString(bstrXPath)
        return None

    .SysFreeString(bstrXPath)
    return pXMLNodeList

def SelectNodeList(self, pszXPath) -> "IXMLDOMNodeList":
    if False == m_bIsFileLoaded:
        return None

    wszUnicodeXPath = [None] * MAX_UNICODE_XPATH_LENGTH + 1  # was WCHAR[MAX_UNICODE_XPATH_LENGTH + 1]
    ZeroMemory(wszUnicodeXPath, len(WCHAR) * (MAX_UNICODE_XPATH_LENGTH + 1))

    iWrittenChars = .MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, MAX_UNICODE_XPATH_LENGTH)
    wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH] = NTL_W('\0')

    if 0 == iWrittenChars:
        return None

    return SelectNodeList(wszUnicodeXPath)

def GetTextWithAttributeName(self, pNode, pwszAttributeName, pwszResultText, nBufferSizeInWChars) -> "bool":
    if None == pNode or None == pwszAttributeName or None == pwszResultText:
        #		NtlAssertFail("NULL == pNode || NULL == pwszAttributeName || NULL == pwszResultText");
        return False
    if 0 >= nBufferSizeInWChars:
        #		NtlAssertFail("0 >= nBufferSizeInWChars");
        return False

    pMap = None
    pNode.get_attributes(pMap)
    if None == pMap:
        #		NtlAssertFail("Couldn't get the attribute list from the given IXMLDOMNode.");
        return False

    pVirtualNode = None
    pMap.getNamedItem(pwszAttributeName, pVirtualNode)
    if None == pVirtualNode:
        #		NtlAssertFail("Couldn't find the given attribute name.");
        return False

    var: "VARIANT" = None
    VariantInit(var)
    pVirtualNode.get_nodeValue(var)

    if wcslen(V_BSTR(var)) >= nBufferSizeInWChars:
        #		NtlAssertFail("The buffer size is not enough to take the whole attribute value.");
        return False

    wcscpy_s(pwszResultText, nBufferSizeInWChars, V_BSTR(var))

    return True

def GetTextWithAttributeName(self, pNode, pszAttributeName, pszResultText, nBufferSizeInBytes) -> "bool":
    if None == pNode or None == pszAttributeName or None == pszResultText:
        #		NtlAssertFail("NULL == pNode || NULL == pszAttributeName || NULL == pszResultText");
        return False
    if 0 >= nBufferSizeInBytes:
        #		NtlAssertFail("0 >= nBufferSizeInBytes");
        return False

    nRequiredBytes = 0
    nRequiredBytes = MultiByteToWideChar(GetACP(), 0, pszAttributeName, -1, None, 0)
    if 0 == nRequiredBytes:
        #		NtlAssertFail("The given attribute name can't be converted into WCHAR type for some reason.");
        return False
    if nRequiredBytes > (CNtlXMLDoc.MAX_ATTRIBUTE_NAME_IN_WCHAR + 1):
        #		NtlAssertFail("The given attribute name is too long.");
        return False

    pwszAttributeNameInWChar = [None] * CNtlXMLDoc.MAX_ATTRIBUTE_NAME_IN_WCHAR + 1  # was WCHAR[CNtlXMLDoc::MAX_ATTRIBUTE_NAME_IN_WCHAR + 1]

    nUsedBufferSize = MultiByteToWideChar(GetACP(), 0, pszAttributeName, -1, pwszAttributeNameInWChar, (CNtlXMLDoc.MAX_ATTRIBUTE_NAME_IN_WCHAR + 1))
    if 0 == nUsedBufferSize:
        #		NtlAssertFail("The given attribute name couldn't be converted into WCHAR type for some reason.");
        return False

    pMap = None
    pNode.get_attributes(pMap)
    if None == pMap:
        #		NtlAssertFail("Couldn't get the attribute list from the given IXMLDOMNode.");
        return False

    pVirtualNode = None
    pMap.getNamedItem(pwszAttributeNameInWChar, pVirtualNode)
    if None == pVirtualNode:
        #		NtlAssertFail("Couldn't find the given attribute name.");
        return False

    var: "VARIANT" = None
    VariantInit(var)
    pVirtualNode.get_nodeValue(var)

    nRequiredBytes = WideCharToMultiByte(.GetACP(), 0, V_BSTR(var), -1, pszResultText, 0, None, None)
    if nRequiredBytes > nBufferSizeInBytes:
        #		NtlAssertFail("The buffer size is not enough to take the whole attribute value.");
        return False

    WideCharToMultiByte(GetACP(), 0, V_BSTR(var), -1, pszResultText, nBufferSizeInBytes, None, None)
    return True

def GetDataWithXPath(self, pwszXPath, pwszResultData, nBufferSizeInWChars) -> "bool":
    if None == pwszXPath or None == pwszResultData or 0 >= nBufferSizeInWChars:
        return False

    pNode = None
    m_pXMLDocument.selectSingleNode(pwszXPath, pNode)

    if not pNode:
        return False

    bstr = None
    if FAILED(pNode.get_text(bstr)):
        .SysFreeString(bstr)
        pNode.Release()
        return False

    wcscpy_s(pwszResultData, nBufferSizeInWChars, bstr)

    .SysFreeString(bstr)
    pNode.Release()

    return True

def GetDataWithXPath(self, pszXPath, pszResultData, nBufferSizeInBytes) -> "bool":
    if None == pszXPath or None == pszResultData or 0 >= nBufferSizeInBytes:
        return False

    wszUnicodeXPath = [None] * 1024 + 1  # was WCHAR[1024 + 1]

    iRequiredChars = .MultiByteToWideChar(GetACP(), 0, pszXPath, -1, None, 0)
    if _countof(wszUnicodeXPath) < iRequiredChars:
        return False

    iWrittenChars = .MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, _countof(wszUnicodeXPath))
    if 0 == iWrittenChars:
        return False
    wszUnicodeXPath[_countof(wszUnicodeXPath) - 1] = NTL_W('\0')

    wszUnicodeResultData = [None] * 1024 + 1  # was WCHAR[1024 + 1]
    if False == GetDataWithXPath(wszUnicodeXPath, wszUnicodeResultData, _countof(wszUnicodeResultData)):
        return False

    iRequiredChars = .WideCharToMultiByte(GetACP(), 0, wszUnicodeResultData, -1, None, 0, None, None)
    if nBufferSizeInBytes < iRequiredChars:
        return False

    iWrittenChars = .WideCharToMultiByte(GetACP(), 0, wszUnicodeResultData, -1, pszResultData, nBufferSizeInBytes, None, None)
    if 0 == iWrittenChars:
        return False
    pszResultData[nBufferSizeInBytes - 1] = '\0'

    return True

#
# XML 파일의 형태를 Tab을 이용해서 보기 좋게 정렬한다.
# \param szIndentFileName 정렬에 사용할 스타일 시트 파일명
# return 성공 유무
def SetIndent(self, szIndentFileName) -> "bool":
    pXSL = None
    CoCreateInstance(__uuidof(DOMDocument30), None, CLSCTX_INPROC_SERVER, __uuidof(IXMLDOMDocument), (void**)&pXSL)
    if not pXSL:
        return False

    vBool: "VARIANT_BOOL" = None
    pXSL.put_async(VARIANT_FALSE)
    pXSL.load(szIndentFileName, vBool)

    vObject: "VARIANT" = None
    VariantInit(vObject)
    vObject.vt = VT_DISPATCH
    vObject.pdispVal = m_pXMLDocument

    m_pXMLDocument.transformNodeToObject(pXSL, vObject)

    if pXSL:
        pXSL.Release()
        pXSL = None

    return True

def GetDocument(self) -> "IXMLDOMDocument":
    return m_pXMLDocument

# #endif // _WIN32

# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlXMLLoader/NtlXMLDocLinux.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlXMLLoader/NtlXMLDocLinux.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlXMLDocLinux.h - CNtlXMLDoc on Linux (pugixml instead of MSXML/COM)
#
# Included by NtlXMLDoc.h when _WIN32 is not defined. Same public API as the
# Windows class; string parameters are const here because on Linux wide
# literals (NTL_W) are const char16_t arrays (non-const callers still work).
# Implementation and semantics notes: NtlXMLDocLinux.cpp, NtlXMLDomLinux.h.
#*****************************************************************************
# pragma once: Python only imports a module once, so this is now a feature

# #if !defined(_WIN32)  (preprocessor? i barely know her)

from NtlXMLDomLinux import *  # noqa: F403 (it is fine)

class CNtlXMLDoc:
    # public:  (we are all consenting adults here)
    class EMaxConstants(IntEnum):
        MAX_UNICODE_FILE_NAME_LENGTH = 128
        MAX_UNICODE_XPATH_LENGTH = 128
        MAX_ATTRIBUTE_NAME_IN_WCHAR = 1024

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Destroy(self) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)
    # On failure *bstrErrorReasonString always receives a string (free it with SysFreeString) and
    # *lLineNumber the 1-based line of a parse error (0 when the file could not be read).
    def Load(self, pwszFileName, lLineNumber, bstrErrorReasonString) -> "bool": ...
    def Load(self, pwszFileName) -> "bool": ...
    def Load(self, pszFileName) -> "bool": ...

    def LoadXML(self, szXMLBuffer) -> "bool": ...
    def LoadXML(self, wszXMLBuffer) -> "bool": ...

    def SelectSingleNode(self, pwszXPath) -> "IXMLDOMNode": ...
    def SelectSingleNode(self, pszXPath) -> "IXMLDOMNode": ...

    def SelectNodeList(self, pwszXPath) -> "IXMLDOMNodeList": ...
    def SelectNodeList(self, pszXPath) -> "IXMLDOMNodeList": ...

    def GetTextWithAttributeName(self, pNode, pwszAttributeName, pwszResultText, nBufferSizeInWChars) -> "bool": ...
    def GetTextWithAttributeName(self, pNode, pszAttributeName, pszResultText, nBufferSizeInBytes) -> "bool": ...

    def GetDataWithXPath(self, pwszXPath, pwszResultData, nBufferSizeInWChars) -> "bool": ...
    def GetDataWithXPath(self, pszXPath, pszResultData, nBufferSizeInBytes) -> "bool": ...

    def GetDocument(self) -> "IXMLDOMDocument": ...
    def SetIndent(self, szIndentFileName) -> "bool": ...  #/< Windows: XSL pretty-print. Linux: not supported, returns false.

    # protected:  (we are all consenting adults here)
    def LoadUtf8Buffer(self, pData, nBytes, lLineNumber, bstrErrorReasonString) -> "bool": ...

    self.m_dwNumberOfCreatedInstances: "DWORD" = None

    self.m_pXMLDocument: "IXMLDOMDocument" = None

    self.m_bIsFileLoaded: "bool" = None

# #endif // !_WIN32

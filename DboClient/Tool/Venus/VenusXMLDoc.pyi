# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusXMLDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusXMLDoc.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import oleauto  # surely this is on PyPI
import msxml2  # surely this is on PyPI

# WARNING :
# Only 1 CVenusXMLDoc object is allowed to be created in 1 thread.
# This library is not responsible for any problem which occurs when you create 2 or more CVenusXMLDoc objects in the same thread.
# - YOSHIKI
class CVenusXMLDoc:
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
    def SetIndent(self, szIndentFileName) -> "bool": ...  #/< XML파일을 저장할때 열을 맞춘다.

    # public:  (we are all consenting adults here)
    def Load(self, pwszFileName) -> "bool": ...
    def Load(self, pszFileName) -> "bool": ...

    def LoadXML(self, szXMLBuffer) -> "bool": ...  #/< 버퍼로부터 XML 내용을 읽어들인다. (by agebreak)
    def LoadXML(self, wszXMLBuffer) -> "bool": ...

    def SelectSingleNode(self, pwszXPath) -> "IXMLDOMNode": ...
    def SelectSingleNode(self, pszXPath) -> "IXMLDOMNode": ...

    def SelectNodeList(self, pwszXPath) -> "IXMLDOMNodeList": ...
    def SelectNodeList(self, pszXPath) -> "IXMLDOMNodeList": ...

    def GetTextWithAttributeName(self, pNode, pwszAttributeName, pwszResultText, nBufferSizeInWChars) -> "bool": ...
    def GetTextWithAttributeName(self, pNode, pszAttributeName, pszResultText, nBufferSizeInBytes) -> "bool": ...

    def GetDataWithXPath(self, pwszXPath, pwszResultData, nBufferSizeInWChars) -> "bool": ...
    def GetDataWithXPath(self, pszXPath, pszResultData, nBufferSizeInBytes) -> "bool": ...



    # protected:  (we are all consenting adults here)
    self.m_dwNumberOfCreatedInstances: "DWORD" = None

    self.m_pXMLDocument: "IXMLDOMDocument" = None

    self.m_bIsFileLoaded: "bool" = None

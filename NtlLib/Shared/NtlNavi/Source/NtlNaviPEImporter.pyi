# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPEImporter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPEImporter.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_PE_IMPORTER_H_  (preprocessor? i barely know her)
_NTL_NAVI_PE_IMPORTER_H_ = True


from NtlNaviLoadingQueue import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPE_ODProp
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPE_ODProp(CNtlNaviLoadingEntity):
    # public:  (we are all consenting adults here)
    self.m_csPropInfo: "CNtlNaviCS" = None

    # Input
    self.m_uiFieldID: "int" = None
    self.m_pNaviDataMng: "CNtlNaviDataMng" = None
    self.m_strPath: "str" = None

    # Output
    self.m_pPropInfo: "CNtlNaviPropOutDoorInfo" = None

    # public:  (we are all consenting adults here)
    def __init__(self, uiFieldID, pNaviDataMng, strPath):
        m_uiFieldID = uiFieldID
        m_pNaviDataMng = pNaviDataMng
        m_strPath = strPath
        m_pPropInfo = None
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def RunMultiThread(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPE_IDProp
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPE_IDProp(CNtlNaviLoadingEntity):
    # public:  (we are all consenting adults here)
    self.m_csPropInfo: "CNtlNaviCS" = None

    # Input
    self.m_uiBlockID: "int" = None
    self.m_pNaviDataMng: "CNtlNaviDataMng" = None
    self.m_strPath: "str" = None

    # Output
    self.m_pPropInfo: "CNtlNaviPropInDoorInfo" = None

    # public:  (we are all consenting adults here)
    def __init__(self, uiBlockID, pNaviDataMng, strPath):
        m_uiBlockID = uiBlockID
        m_pNaviDataMng = pNaviDataMng
        m_strPath = strPath
        m_pPropInfo = None
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def RunMultiThread(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPE_ODGroup
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPE_ODGroup(CNtlNaviLoadingEntity):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAGENT_DATA:
        self.fRadius: "float" = None
        self.pShape: "iShape" = None

    # public:  (we are all consenting adults here)
    self.m_csODGroup: "CNtlNaviCS" = None

    # Input
    self.m_uiGroupID: "int" = None
    self.m_strImportPath: "str" = None
    list m_defAgentList

    # Output
    self.m_pMesh: "iMesh" = None

    # public:  (we are all consenting adults here)
    def __init__(self, uiGroupID, strImportPath):
        m_uiGroupID = uiGroupID
        m_strImportPath = strImportPath
        m_pMesh = None
    def __del__(self):
        return

    def AttachAgent(self, fRadius, pShape) -> None: ...

    # public:  (we are all consenting adults here)
    def RunMultiThread(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CNtlNaviPE_IDGroup
#
#////////////////////////////////////////////////////////////////////////


class CNtlNaviPE_IDGroup(CNtlNaviLoadingEntity):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAGENT_DATA:
        self.fRadius: "float" = None
        self.pShape: "iShape" = None

    # public:  (we are all consenting adults here)
    self.m_csIDGroup: "CNtlNaviCS" = None

    # Input
    self.m_uiGroupID: "int" = None
    self.m_strImportPath: "str" = None
    list m_defAgentList

    # Output
    self.m_pMesh: "iMesh" = None

    # public:  (we are all consenting adults here)
    def __init__(self, uiGroupID, strImportPath):
        m_uiGroupID = uiGroupID
        m_strImportPath = strImportPath
        m_pMesh = None
    def __del__(self):
        return

    def AttachAgent(self, fRadius, pShape) -> None: ...

    # public:  (we are all consenting adults here)
    def RunMultiThread(self) -> None: ...


# #endif

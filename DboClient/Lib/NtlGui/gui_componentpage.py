# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentpage.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentpage.cpp` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_componentmanager_generic import *  # noqa: F403 (it is fine)
from gui_guifilepaser import *  # noqa: F403 (it is fine)
from gui_componentmanager import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)


START_GUI

def __init__(self, strFileName):
    super().__init__()  # was a C++ initializer list: m_pPaser(NULL),
    m_strFileName(strFileName),
m_pParent(None),
m_pSurfaceManager(None),
m_bCreate(False)
    Parse()

def __del__(self):
    NTL_DELETE( m_pPaser )

def Parse(self) -> "VOID":
    m_pPaser = NTL_NEW CGUIFileParser(m_strFileName)

    strError: "str" = None
    m_pPaser.ReadError(strError)
    if not strError.empty():
        DBO_WARNING_MESSAGE(strError.c_str())
        assert(0)

def IsCreate(self, arg1) -> "bool":
    return m_bCreate

def CreateComponents(self, pParent, pSurfaceManager) -> "bool":
    if m_bCreate:
        return False

    m_pParent = pParent
    m_pSurfaceManager = pSurfaceManager
    m_bCreate = True

    CreateComponents(m_pPaser.GetSortedComponents())
    #: 복사를 한다...
    #	m_stlComponentMap.swap(m_pPaser->GetComponents());
    return True

def DestroyComponents(self, arg1) -> "VOID":
    if not m_bCreate:
        return

    DestroyComponets(m_pPaser.GetSortedComponents())

    m_bCreate = False
    m_pParent = None
    m_pSurfaceManager = None

def GetComponent(self, strComponentID) -> "CComponent":
    if not m_bCreate:
        return None

    stlComponentMap = m_pPaser.GetComponents()
    it = stlComponentMap.find(strComponentID)

    if it == stlComponentMap.end():
        return None

    return (*it).second.pComponent


#///////////////////////////////////////////////////////////////////////////
# CComponentManager_Generic attributes:

def CreateComponents(self, stlSortMap) -> "VOID":
    # stlCOMPONENT_SORT_MAP

    it: "CGUIFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second

        # component가 생성되지 않았으면...
        if pInfo.pComponent == None:
            pInfo.pComponent = CComponentManager.CreateComponent(pInfo.type,m_pParent,m_pSurfaceManager)
            pInfo.pComponent.SetPage(m_strFileName)
            pInfo.pComponent.SetID(pInfo.name)
            pInfo.pComponent.SigSetOptions()(pInfo.Options)

        if not pInfo.m_stlChildren.empty():
            list.const_iterator c_it
            for c_it in range(pInfo.m_stlChildren.begin(), pInfo.m_stlChildren.end()):
                child_info = *c_it
                if child_info.pComponent == None:
                    child_info.pComponent = CComponentManager.CreateComponent( child_info.type, pInfo.pComponent, m_pSurfaceManager)

                    child_info.pComponent.SetPage(m_strFileName)
                    child_info.pComponent.SetID(child_info.name)
                    child_info.pComponent.SigSetOptions()(child_info.Options)

                pInfo.pComponent.AddChild(child_info.pComponent)
            #pInfo->m_stlChildren.clear();

def DestroyComponets(self, stlSortMap) -> "VOID":
    list stlCompList

    it: "CGUIFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second

        NTL_DELETE( pInfo.pComponent )

        if not pInfo.m_stlChildren.empty():
            list.const_iterator c_it
            for c_it in range(pInfo.m_stlChildren.begin(), pInfo.m_stlChildren.end()):
                child_info = *c_it
                child_info.pComponent = None


END_GUI

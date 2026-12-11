# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componentmanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componentmanager.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_componentmanager import *  # noqa: F403 (it is fine)
from gui_componentmanager_generic import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self):
    m_pImpl = NTL_NEW CComponentManager_Generic()

def __del__(self):
    if m_pImpl:
        m_pImpl.ReleaseRef()


dict CComponentManager.m_stlCompType

#
# bool CComponentManager::AddPage(const std::string& str)
# {
# return m_pImpl->AddPage(str);
# }


def AddPage(self, str) -> "COMPPAGE_HANDLE":
    return m_pImpl.AddPage(str)


#
# VOID CComponentManager::RemovePage(const std::string& str)
# {
# m_pImpl->RemovePage(str);
# }


def RemovePage(self, h) -> "VOID":
    m_pImpl.RemovePage(h)


#
# bool CComponentManager::CreateComponents(const std::string& strPage,CComponent *pParent,CSurfaceManager *pSurfaceManager)
# {
# return m_pImpl->CreateComponents(strPage,pParent,pSurfaceManager);
# }



def CreateComponents(self, h, pParent, pSurfaceManager) -> "bool":
    return m_pImpl.CreateComponents(h,pParent,pSurfaceManager)


#
# VOID CComponentManager::DestroyComponents(const std::string& strPage)
# {
# m_pImpl->DestroyComponents(strPage);
# }



def DestroyComponents(self, h) -> "VOID":
    if h == None:
        return
    m_pImpl.DestroyComponents(h)



#
# CComponent* CComponentManager::GetComponent(const std::string& strPage,const std::string &name) const
# {
# CComponentPage *pPage = m_pImpl->GetPage(strPage);
# if(pPage == NULL)
# return NULL;
#
# return pPage->GetComponent(name);
# }


def GetComponent(self, h, name) -> "CComponent":
    pPage = m_pImpl.GetPage(h)
    if pPage == None:
        return None

    return pPage.GetComponent(name)




END_GUI

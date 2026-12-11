# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcemanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcemanager.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_resourcemanager import *  # noqa: F403 (it is fine)
from gui_resourcemanager_generic import *  # noqa: F403 (it is fine)
from gui_componenttype import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)

START_GUI

CHyperTextBuilder CResourceManager.m_HypertextBuilder

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pImpl(NULL)
    m_pImpl = NTL_NEW CResourceManager_Generic()
    m_pImpl.AddRef()


def __del__(self):
    if m_pImpl:
        m_pImpl.ReleaseRef()


#: resource page add
def AddPage(self, str) -> "bool":
    return m_pImpl.AddPage(str)


#: resource page remove
def RemovePage(self, str) -> "VOID":
    m_pImpl.RemovePage(str)

def CreateTexture(self, strName) -> "VOID":
    pPage = m_pImpl.GetPage(strName)
    if pPage == None:
        return
    pPage.CreateTexture()

def DeleteTexture(self, strName) -> "VOID":
    pPage = m_pImpl.GetPage(strName)
    if pPage == None:
        return
    pPage.DeleteTexture()

def CreatureTexture(self, strTex) -> "CTexture":
    return g_TextureMgr.CreateTexture(strTex.c_str())

def GetTextureHandle(self, strPage, strName) -> "CTexture":
    pPage = m_pImpl.GetPage(strPage)
    if pPage == None:
        return None

    return pPage.GetTextureHandle(strName)

def CreateHyperText(self, strName) -> "bool":
    return m_HypertextBuilder.Build(strName.c_str())

def GetHyperText(self, strKey) -> "CTextNode":
    pHyperText = m_HypertextBuilder.GetHyperText()
    return pHyperText.GetText(strKey)

def GetResourcePage(self, strFilename) -> "CResourcePage":
    return m_pImpl.GetPage( strFilename )

END_GUI

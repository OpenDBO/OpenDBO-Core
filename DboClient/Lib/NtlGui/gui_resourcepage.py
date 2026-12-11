# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcepage.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcepage.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_resourcepage import *  # noqa: F403 (it is fine)
from gui_resourcefilepaser import *  # noqa: F403 (it is fine)
from gui_resourcemanager import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)

START_GUI


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPaser(NULL),m_strFileName(""),m_nRefCount(0),m_bCreate(FALSE)

def __init__(self, strFileName):
    super().__init__()  # was a C++ initializer list: m_pPaser(NULL),m_strFileName(strFileName),m_nRefCount(0)
    Parse()

def __del__(self):
    NTL_DELETE( m_pPaser )

    DeleteTexture()

def Parse(self) -> "VOID":
    m_pPaser = NTL_NEW CResourceFileParser(m_strFileName)

    strError: "str" = None
    m_pPaser.ReadError(strError)
    if not strError.empty():
        assert(0)

    #: resource create
    CreateTexture()


def CreateTexture(self, arg1) -> "VOID":
    pTexture: "CTexture" = None

    pInfo: "CResourceFileParser.ComponentInfo" = None
    stlSortMap = m_pPaser.GetSortedComponents( )
    it: "CResourceFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    strFilePath = ".\\texture\\gui\\"

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second
        if pInfo.type != "resource":
            continue

        strFullPath: "str" = None
        strFullPath = strFilePath + pInfo.Options.GetValue( "file" )

        pTexture = g_TextureMgr.CreateTexture(pInfo.Options.GetValue("file").c_str())
        m_stlTextureMap.insert(stlTEXTURE_MAP.value_type(pInfo.name,pTexture))

    m_bCreate = True

def DeleteTexture(self, arg1) -> "VOID":
    it: "stlTEXTURE_MAP.iterator" = None

    for it in range(m_stlTextureMap.begin(), m_stlTextureMap.end()):
        g_TextureMgr.DeleteTexture((*it).second)

    m_bCreate = False

def GetOptions(self, strName) -> "CComponentOptions":
    stlSortMap = m_pPaser.GetSortedComponents( )
    it: "CResourceFileParser.stlCOMPONENT_SORT_MAP.const_iterator" = None

    for it in range(stlSortMap.begin(), stlSortMap.end()):
        pInfo = (*it).second
        if pInfo.name == strName:
            return &pInfo.Options

    return None

def GetTextureMap(self, arg1) -> "dict":
    return &m_stlTextureMap

def GetTextureHandle(self, str) -> "CTexture":
    the: "stlTEXTURE_MAP.iterator" = None
    the = m_stlTextureMap.find(str)
    if the == m_stlTextureMap.end():
        return None
    return (*the).second

END_GUI

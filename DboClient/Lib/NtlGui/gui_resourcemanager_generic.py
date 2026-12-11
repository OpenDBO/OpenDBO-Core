# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_resourcemanager_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_resourcemanager_generic.cpp` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_resourcemanager_generic import *  # noqa: F403 (it is fine)
from gui_resourcefilepaser import *  # noqa: F403 (it is fine)
from gui_resourcemanager import *  # noqa: F403 (it is fine)
from Commdlg import *  # noqa: F403 (it is fine)


START_GUI

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_nRefCount(0)


def __del__(self):
    pPage: "CResourcePage" = None
    dict.iterator the
    for the in range(m_stlPage.begin(), m_stlPage.end()):
        pPage = (*the).second
        NTL_DELETE( pPage )
    m_stlPage.clear()

    # 이 아래에서 남아있는 녀석은 없애야할 녀석 -_- : peessi
    g_TextureMgr.Terminate()


def AddPage(self, str) -> "bool":
    pPage: "CResourcePage" = None
    dict.iterator it

    it = m_stlPage.find(str)
    if it != m_stlPage.end():
        pPage = (*it).second
        pPage.AddRef()
        return True

    pPage = NTL_NEW CResourcePage(str)
    pPage.AddRef()

    m_stlPage.insert(dict.value_type(str,pPage))

    key = str
    nIndex = str.find("\\")
    if nIndex != -1:
        temp = str.data()
        nLen = str.size()
        nLen -= 1
        while 1:
            if temp[nLen] == '\\':
                break
            nLen -= 1
        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
        buffer = [None] * 256  # was char[256]
        strcpy_s(buffer, 256, temp[nLen+1])
        # #else
        buffer = [None] * 256  # was char[256]
        strcpy(buffer, temp[nLen+1])
        # #endif
        key = buffer

    m_stlPageKey.insert(dict.value_type(key,pPage))

    return True

def RemovePage(self, str) -> "VOID":
    dict.iterator it
    it = m_stlPage.find(str)
    if it == m_stlPage.end():
        return

    pPage = (*it).second
    if pPage.ReleaseRef() > 0:
        return

    NTL_DELETE( pPage )

    m_stlPage.erase(it)

    key = str
    nIndex = str.find("\\")
    if nIndex != -1:
        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        buffer = [None] * 256  # was char[256]
        strcpy_s(buffer, 256, str.data() + nIndex+1)
        # #else
        buffer = [None] * 256  # was char[256]
        strcpy(buffer, str.data() + nIndex+1)
        # #endif
        key = buffer

    it = m_stlPageKey.find(key)
    if it == m_stlPageKey.end():
        return

    m_stlPageKey.erase(it)

def GetPage(self, str) -> "CResourcePage":
    key = str
    nIndex = str.find("\\")
    #
    # if(nIndex != -1)
    # {
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    # char buffer [256];
    # strcpy_s(buffer, 256, str.data() + nIndex+1);
    # #else
    # char buffer [256];
    # strcpy(buffer, str.data() + nIndex+1);
    # #endif
    # key = buffer;
    # }
    if nIndex != -1:
        temp = str.data()
        nLen = str.size()
        nLen -= 1
        while 1:
            if temp[nLen] == '\\':
                break
            nLen -= 1
        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        buffer = [None] * 256  # was char[256]
        strcpy_s(buffer, 256, temp[nLen+1])
        # #else
        buffer = [None] * 256  # was char[256]
        strcpy(buffer, temp[nLen+1])
        # #endif
        key = buffer

    dict.iterator it
    it = m_stlPageKey.find(key)
    if it == m_stlPageKey.end():
        return None

    return (*it).second

END_GUI

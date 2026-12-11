# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_texturemanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_texturemanager.cpp` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from NtlLoadingController import *  # noqa: F403 (it is fine)
from gui_define import *  # noqa: F403 (it is fine)

GUI_TEXTURE_PATH = ".\\texture\\gui\\"

g_TextureMgr: "gui.CTextureManager" = None

START_GUI

def __init__(self):
    m_nImtexNum = 0

def __del__(self):
    Terminate()

def GetSortSize(self, nSize) -> "int":
    assert( nSize > 0 and "[CTextureManager::GetSortSize] nSize is 0" )

    nSize -= 1
    nNum = 0
    while nSize:
        nSize = nSize >> 1
        nNum += 1

    return (1 << nNum)

def Initialize(self, arg1) -> "bool":
    return True

def Terminate(self, arg1) -> "VOID":
    # every wrapper releases its one RW reference once, other RW owners keep theirs
    dict.iterator it
    for it in range(m_mapOwner.begin(), m_mapOwner.end()):
        pTexture = (*it).first

        pTexture.Unload()
        NTL_DELETE( pTexture )

    m_mapOwner.clear()
    m_mapTexture.clear()


def CreateTexture(self, pFileName) -> "CTexture":
    #
    # 2007. 2. 15 by avooo'comment
    #
    # Renderware recognizes filenames as separate files in case-sensitive manner.
    # The texture manager's key values are all lowercase and in the actual loading section
    # The input value is used as it is.

    acBuffer = [None] * 256  # was char[256]

    if not pFileName:
        return None

    iLength = strlen(pFileName)
    if iLength == 0:
        return None

    strcpy(acBuffer, pFileName)

    # All key values in lower case
    strlwr(acBuffer)

    RwImageSetPath(GUI_TEXTURE_PATH)

    # the full lowercase name is the key (cut to the RW name length two files could share a wrapper)
    strKey = acBuffer

    dict.iterator itTexture = m_mapTexture.find(strKey)
    if itTexture != m_mapTexture.end():
        # cache hit: one more gui owner of the same wrapper, no second RW load
        pTexture = (*itTexture).second
        m_mapOwner[pTexture].nRefCount += 1
        return pTexture

    pTexture = NTL_NEW CTexture
    if not pTexture.Load(pFileName):
        NTL_DELETE( pTexture )
        return None

    m_mapTexture[strKey] = pTexture

    sOwner = m_mapOwner[pTexture]
    sOwner.strKey = strKey
    sOwner.nRefCount = 1

    return pTexture

def CreateTexture(self, nWidth, nHeight) -> "CTexture":
    nWidth = GetSortSize(nWidth)
    nHeight = GetSortSize(nHeight)

    CNtlLoadingController.GetInstance().Lock()

    # #ifdef FONT_USE_32BIT  (preprocessor? i barely know her)
    pRaster = RwRasterCreate(nWidth, nHeight, 16, rwRASTERTYPETEXTURE | rwRASTERFORMAT8888)
    # #else
    pRaster = RwRasterCreate(nWidth, nHeight, 16, rwRASTERTYPETEXTURE | rwRASTERFORMAT4444)
    # #endif
    if pRaster == None:
        CNtlLoadingController.GetInstance().Unlock()
        return None

    pRwTexture = RwTextureCreate(pRaster)
    if pRwTexture == None:
        RwRasterDestroy(pRaster)
        CNtlLoadingController.GetInstance().Unlock()
        return None

    CNtlLoadingController.GetInstance().Unlock()

    chBuff = [None] * rwTEXTUREBASENAMELENGTH  # was char[rwTEXTUREBASENAMELENGTH]
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s(chBuff, rwTEXTUREBASENAMELENGTH, "%d", m_nImtexNum += 1)
    # #else
    sprintf(chBuff, "%d", m_nImtexNum += 1)
    # #endif
    strName = "imtex"
    strName += chBuff

    RwTextureSetName(pRwTexture, strName.c_str())

    pTexture = NTL_NEW CTexture
    if not pTexture.Load(pRwTexture):
        NTL_DELETE( pTexture )

        RwTextureDestroy(pRwTexture)
        return None

    m_mapTexture[strName] = pTexture

    sOwner = m_mapOwner[pTexture]
    sOwner.strKey = strName
    sOwner.nRefCount = 1

    return pTexture

def DeleteTexture(self, pTexture) -> "VOID":
    if not pTexture:
        return

    dict.iterator itOwner = m_mapOwner.find(pTexture)
    if itOwner == m_mapOwner.end():
        # not a wrapper of this manager (or already freed), releasing it again would corrupt the heap
        DBO_WARNING_MESSAGE("CTextureManager::DeleteTexture - unknown texture " << pTexture)
        return

    sOwner = (*itOwner).second
    if sOwner -= 1.nRefCount > 0:
        return

    # last gui owner: the wrapper's one RW reference goes, the entry is removed by wrapper identity
    dict.iterator itTexture = m_mapTexture.find(sOwner.strKey)
    if itTexture != m_mapTexture.end() and (*itTexture).second == pTexture:
        m_mapTexture.erase(itTexture)

    m_mapOwner.erase(itOwner)

    pTexture.Unload()
    NTL_DELETE( pTexture )

END_GUI

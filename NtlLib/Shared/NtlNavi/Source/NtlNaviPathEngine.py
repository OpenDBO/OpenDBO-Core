# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviPathEngine.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviPathEngine.cpp` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviPathEngine import *  # noqa: F403 (it is fine)
from NtlNaviLog import *  # noqa: F403 (it is fine)


class CPEErrorHandler(iErrorHandler):
    # public:  (we are all consenting adults here)
    def handle(self, type, description, attributes) -> "eAction":
        str displayString(description)
        if attributes and *attributes:
            displayString += "\nAttributes:\n"
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                displayString += "attribute "
                displayString += *attributes
                displayString += "="
                attributes += 1
                displayString += *attributes
                displayString += "\n"
                attributes += 1
            while *attributes:
                pass  # TODO(snake): port the rest of this

            title = [None] * 1000  # was char[1000]
        sprintf_s(title, 1000, "Error, type: %s", type)

        CNtlNaviLog.GetInstance().Log( title )
        CNtlNaviLog.GetInstance().Log( displayString.c_str() )

        return iErrorHandler.CONTINUE

g_clErrorHandler: "CPEErrorHandler" = None


def __init__(self, pFileName):
    fopen_s( m_pFile, pFileName, "wb" )

def __del__(self):
    if m_pFile:
        fclose( m_pFile )
        m_pFile = None

def put(self, data, dataSize) -> None:
    if m_pFile:
        fwrite( data, dataSize, 1, m_pFile )



def GetInstance(self) -> "CNtlNaviPathEngine":
    g_clPathEngine: "CNtlNaviPathEngine" = None
    return &g_clPathEngine

def __init__(self):
    m_hInstance = None
    m_pPathEngine = None

def __del__(self):
    Delete()

def GetPathEngine(self) -> "iPathEngine":
    return m_pPathEngine

def Create(self, pPathDllName) -> "bool":
    if None == pPathDllName:
        return True

    m_hInstance = LoadLibrary( pPathDllName )

    if None == m_hInstance:
        return False

    procAddr: "FARPROC" = None
    procAddr = GetProcAddress( m_hInstance, (LPCSTR)1 )

    if None == procAddr:
        m_hInstance = None
        return False

    getInterfaceFunction = procAddr

    m_pPathEngine = getInterfaceFunction( self )

    if None == m_pPathEngine:
        m_hInstance = None
        return False

    m_pPathEngine.setErrorHandler( g_clErrorHandler )

    return True

def Delete(self) -> None:
    if m_pPathEngine:
        m_pPathEngine.deleteAllObjects()
        FreeLibrary( m_hInstance )

        m_hInstance = None
        m_pPathEngine = None

def handle(self, type, description, attributes) -> "iErrorHandler.eAction":
    str displayString(description)
    if attributes and *attributes:
        displayString += "\nAttributes:\n"
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            displayString += "attribute "
            displayString += *attributes
            displayString += "="
            attributes += 1
            displayString += *attributes
            displayString += "\n"
            attributes += 1
        while *attributes:
            pass  # TODO(snake): port the rest of this

        title = [None] * 1000  # was char[1000]
    sprintf_s(title, 1000, "Error, type: %s", type)

    CNtlNaviLog.GetInstance().Log( title )
    CNtlNaviLog.GetInstance().Log( displayString.c_str() )
    return CONTINUE

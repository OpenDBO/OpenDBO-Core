# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/NtlScriptEncrypter.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/NtlScriptEncrypter.cpp` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlScriptEncrypter import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

DEFAULT_LOCALIZE_FOLDER = "english"

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# Loads ConfigOptions.xml like the client does: op is required, BUGTRAP and localize are optional.
# \param pConfigData the loaded data
# \param szFileName the file to load
def LoadConfigOption(self, pConfigData, szFileName) -> "BOOL":
    if not pConfigData or not szFileName:
        return False

    doc: "CNtlXMLDoc" = None
    doc.Create()

    if doc.Load( szFileName ) == False:
        return False

    chBuffer = [None] * 1024  # was char[1024]

    # op: the auth server
    pNode = doc.SelectSingleNode((char*)"/config_options/op")
    if not pNode:
        return False

    if not doc.GetTextWithAttributeName(pNode, "ip", chBuffer, 1024):
        pNode.Release()
        return False

    pConfigData.strAddr = chBuffer

    if not doc.GetTextWithAttributeName(pNode, "port", chBuffer, 1024):
        pNode.Release()
        return False

    pConfigData.dwPort = atoi(chBuffer)

    pNode.Release()

    # BUGTRAP
    pConfigData.strBugTrapServerIP = L""
    pConfigData.dwBugTrapServerPort = 0
    pConfigData.strBugTrapFolder = L""

    pNode = doc.SelectSingleNode((char*)"/config_options/BUGTRAP")
    if pNode:
        if doc.GetTextWithAttributeName(pNode, "ip", chBuffer, 1024):
            pConfigData.strBugTrapServerIP = chBuffer

        if doc.GetTextWithAttributeName(pNode, "port", chBuffer, 1024):
            pConfigData.dwBugTrapServerPort = atoi(chBuffer)

        if doc.GetTextWithAttributeName(pNode, "folder", chBuffer, 1024):
            pConfigData.strBugTrapFolder = chBuffer

        pNode.Release()

    # localize
    pConfigData.strLocalize = DEFAULT_LOCALIZE_FOLDER

    pNode = doc.SelectSingleNode((char*)"/config_options/localize")
    if pNode:
        if doc.GetTextWithAttributeName(pNode, "folder", chBuffer, 1024):
            pConfigData.strLocalize = chBuffer

        pNode.Release()

    return True

def SaveConfigOption(self, pConfigData, szFileName) -> "BOOL":
    if not pConfigData or not szFileName:
        return False

    doc: "CNtlXMLDoc" = None
    doc.Create()

    pPI = None

    doc.GetDocument().createProcessingInstruction(L"xml", L"version=\"1.0\" encoding = \"UTF-8\"", pPI)
    if not pPI:
        return False
    doc.GetDocument().appendChild(pPI, None)

    pElemRoot = None  #/< Root Element
    pElemOp = None
    pElemBUGTrap = None
    pElemLocalize = None

    doc.GetDocument().createElement(L"config_options", pElemRoot)
    doc.GetDocument().appendChild(pElemRoot, None)

    wbuf = [0,]

    doc.GetDocument().createElement(L"op", pElemOp)
    pElemOp.setAttribute(L"ver", L"0.1")
    pElemOp.setAttribute(L"ip", pConfigData.strAddr)
    swprintf_s(wbuf, L"%u", pConfigData.dwPort)
    pElemOp.setAttribute(L"port", wbuf)

    doc.GetDocument().createElement(L"BUGTRAP", pElemBUGTrap)
    pElemBUGTrap.setAttribute(L"ip", pConfigData.strBugTrapServerIP)
    swprintf_s(wbuf, L"%u", pConfigData.dwBugTrapServerPort)
    pElemBUGTrap.setAttribute(L"port", wbuf)
    pElemBUGTrap.setAttribute(L"folder", pConfigData.strBugTrapFolder)

    doc.GetDocument().createElement(L"localize", pElemLocalize)
    pElemLocalize.setAttribute(L"folder", pConfigData.strLocalize)

    pElemRoot.appendChild(pElemOp, None)
    pElemRoot.appendChild(pElemBUGTrap, None)
    pElemRoot.appendChild(pElemLocalize, None)

    doc.SetIndent(L"indent.xsl")
    hr = doc.GetDocument().save(szFileName)
    if hr != S_OK:
        return False

    return True

# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlLauncherConfig.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/NtlLauncherConfig.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from DataType import *  # noqa: F403 (it is fine)
from NtlLauncherConfig import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)

CNtlLauncherConfig *CNtlLauncherConfig.s_pInstance = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetCaptionName(self) -> "char":
    return m_strCaptionName

def GetPatchServerName(self) -> "char":
    return m_strPatchServerName

def GetPatchServerFilePath(self) -> "char":
    return m_strPatchServerFilePath

def GetHtmlInfoFullPathFileName(self) -> "char":
    return m_strHtmlInfoFullPathFileName


def Create(self, pszFileName) -> "BOOL":
    doc: "CNtlXMLDoc" = None
    doc.Create()

    if doc.Load( char(pszFileName) ) == False:
        return False

    strBuffer = [None] * 1024  # was TCHAR[1024]

    pNode = doc.SelectSingleNode(LAUNCHER_NAME_XML_NODE)
    if not doc.GetTextWithAttributeName(pNode, LAUNCHER_CAPTION_NAME_ATTRIBUTE, strBuffer, 1024):
        return False

    m_strCaptionName = strBuffer

    if pNode:
        pNode.Release()
        pNode = None



    pNode = doc.SelectSingleNode(LAUNCHER_PATCH_SERVER_XML_NODE)
    if not doc.GetTextWithAttributeName(pNode, LAUNCHER_SERVER_NAME_ATTRIBUTE, strBuffer, 1024):
        return False

    m_strPatchServerName = strBuffer

    if not doc.GetTextWithAttributeName(pNode, LAUNCHER_SERVER_FILE_PATH_ATTRIBUTE, strBuffer, 1024):
        return False

    m_strPatchServerFilePath = strBuffer

    if pNode:
        pNode.Release()
        pNode = None


    pNode = doc.SelectSingleNode(LAUNCHER_HTML_INFO_XML_NODE)
    if not doc.GetTextWithAttributeName(pNode, LAUNCHER_HTML_FULLPATH_FILE_NAME_ATTRIBUTE, strBuffer, 1024):
        return False
    m_strHtmlInfoFullPathFileName = strBuffer

    if pNode:
        pNode.Release()
        pNode = None

    return True

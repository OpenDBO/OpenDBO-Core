# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeNPCPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeNPCPane.cpp` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TreeNPCPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from TreeNPCPane import *  # noqa: F403 (it is fine)


CTreeNPCPane* CTreeNPCPane.m_pInstance = None

# CTreeNPCPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_pInstance = self

        m_pImageList = None
        m_pCharacter = None

        m_strRootName = "NPC"

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SETFOCUS():
        def END_MESSAGE_MAP():


            # CTreeNPCPane diagnostics

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CTreePCPane.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CTreePCPane.Dump(dc)


# #endif
# #endif //_DEBUG


# CTreeNPCPane message handlers

def InitClass(self) -> None:
    USES_CONVERSION

    sWorkFolder = (CModelToolApplication.GetInstance().GetWorkDir())
    m_sSaveFolderName = sWorkFolder
    m_sSaveFolderName += MT_PATH_CHARACTER

    m_strTreeFileName = sWorkFolder
    m_strTreeFileName += "\\Tool\\ModelTool\\TreeNPC.xml"

    m_strPropertyListFileName = m_sSaveFolderName
    m_strPropertyListFileName += "NPCPropertyList.xml"

def OnSetFocus(self, pOldWnd) -> None:
    CTreePCPane.OnSetFocus(pOldWnd)

    CModelToolApplication.GetInstance().SetAppMode(MT_MODE_NPC)

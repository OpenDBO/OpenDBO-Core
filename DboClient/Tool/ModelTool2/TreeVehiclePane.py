# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeVehiclePane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeVehiclePane.cpp` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from TreeVehiclePane import *  # noqa: F403 (it is fine)


CTreeVehiclePane* CTreeVehiclePane.m_pInstance = None

# CTreeVehiclePane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        m_pInstance = self
        m_pImageList = None
        m_pCharacter = None

        m_strRootName = "VEHICLE"

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SETFOCUS():
        def END_MESSAGE_MAP():


            # CTreeVehiclePane 진단입니다.

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CTreePCPane.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CTreePCPane.Dump(dc)
# #endif
# #endif //_DEBUG

def InitClass(self) -> None:
    USES_CONVERSION

    sWorkFolder = (CModelToolApplication.GetInstance().GetWorkDir())
    m_sSaveFolderName = sWorkFolder
    m_sSaveFolderName += MT_PATH_CHARACTER

    m_strTreeFileName = sWorkFolder
    m_strTreeFileName += "\\Tool\\ModelTool\\TreeVehicle.xml"

    m_strPropertyListFileName = m_sSaveFolderName
    m_strPropertyListFileName += "VehiclePropertyList.xml"



# CTreeVehiclePane 메시지 처리기입니다.

def OnSetFocus(self, pOldWnd) -> None:
    CTreePCPane.OnSetFocus(pOldWnd)

    CModelToolApplication.GetInstance().SetAppMode(MT_MODE_VEHICLE)

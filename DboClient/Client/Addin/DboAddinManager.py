# -*- coding: utf-8 -*-
"""
DboClient/Client/Addin/DboAddinManager.py

Python module, lovingly hand-ported from `DboClient/Client/Addin/DboAddinManager.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboAddinManager import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# #ifndef _WIN64  (preprocessor? i barely know her)
# Devil
from il import *  # noqa: F403 (it is fine)
# #endif

CDBOAddinManager* CDBOAddinManager.m_pInstance = None

def __init__(self):
    LinkMsg(g_EventScreenShot)

def __del__(self):
    UnLinkMsg(g_EventScreenShot)

def Init(self) -> None:
    if not m_pInstance:
        m_pInstance = NTL_NEW CDBOAddinManager()
        # #ifndef _WIN64
        ilInit()
        # #endif

def ShutDown(self) -> None:
    if m_pInstance:
        # #ifndef _WIN64
        ilShutDown()
        # #endif
        NTL_DELETE(m_pInstance)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventScreenShot:
        # 스크린샷을 찍은후에 날라오는 이벤트
        OnEventScreenShot(pMsg)

def OnEventScreenShot(self, pMsg) -> None:
    # png로 저장된 파일을 jpg로 변환한다.
    pData = pMsg.pData
    str strOrgfileName, strDestFileName
    strOrgfileName = pData.strFileName
    strOrgfileName.erase(strOrgfileName.end() - 4, strOrgfileName.end())
    strDestFileName = strOrgfileName
    strOrgfileName += ".bmp"
    strDestFileName += ".jpg"

    # #ifndef _WIN64
    ilLoadImage(strOrgfileName.c_str())
    ilSaveImage(strDestFileName.c_str())
    # #endif

    DeleteFile(strOrgfileName.c_str())

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlDeviceRestoreHandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlDeviceRestoreHandler.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CNtlDeviceRestoreHandler":
    Instance: "CNtlDeviceRestoreHandler" = None
    return &Instance

def UnLinkDeviceRelease(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkDeviceRelease")

    pWidget = CNtlCallbackParam0(handle)

    it: "ListCallBack.iterator" = None
    for it in range(m_listDeviceRelease.begin(), m_listDeviceRelease.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listDeviceRelease.erase(it)
            break

    NTL_RETURNVOID()


def UnLinkDeviceRestore(self, handle) -> None:
    NTL_FUNCTION("CInputHandler::UnLinkDeviceRestore")

    pWidget = CNtlCallbackParam0(handle)

    it: "ListCallBack.iterator" = None
    for it in range(m_listDeviceRestore.begin(), m_listDeviceRestore.end()):
        pCurrWidget = *it

        if pCurrWidget == pWidget:
            NTL_DELETE(pCurrWidget)
            m_listDeviceRestore.erase(it)
            break

    NTL_RETURNVOID()


def ReleaseHandler(self) -> None:
    NTL_FUNCTION("CNtlDeviceRestoreHandler::ReleaseHandler")

    it: "ListCallBack.iterator" = None
    for it in range(m_listDeviceRelease.begin(), m_listDeviceRelease.end()):
        (*it).Call()

    NTL_RETURNVOID()

def RestoreHandler(self) -> None:
    NTL_FUNCTION("CNtlDeviceRestoreHandler::DeviceRestoreHandler")

    it: "ListCallBack.iterator" = None
    for it in range(m_listDeviceRestore.begin(), m_listDeviceRestore.end()):
        (*it).Call()

    NTL_RETURNVOID()

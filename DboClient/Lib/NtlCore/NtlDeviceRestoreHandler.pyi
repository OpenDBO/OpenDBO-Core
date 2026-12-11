# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlDeviceRestoreHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlDeviceRestoreHandler.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: .h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 26
# Abstract		: Input handler
#
# Desc         : Device Restore CallBack Handler
#

# #ifndef __NTL_DEVICE_HANDLER_H__  (preprocessor? i barely know her)
__NTL_DEVICE_HANDLER_H__ = True

from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

DEVICE_RESTORE_HANDLE = void

class CNtlDeviceRestoreHandler:
    # private:  (we are all consenting adults here)

    ListCallBack = list

    self.m_listDeviceRelease: "ListCallBack" = None
    self.m_listDeviceRestore: "ListCallBack" = None


    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self): ...

    def GetInstance(self) -> "CNtlDeviceRestoreHandler": ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkDeviceRelease(self, cbclass, void) -> "DEVICE_RESTORE_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)
        m_listDeviceRelease.push_back(pWidget)
        return pWidget

    def UnLinkDeviceRelease(self, handle) -> None: ...


    # template <class Callbackclass>  (duck typing has entered the chat)
    def LinkDeviceRestore(self, cbclass, void) -> "DEVICE_RESTORE_HANDLE":
        pWidget = NTL_NEW CNtlCallbackWidget0<Callbackclass> (cbclass,callback)
        m_listDeviceRestore.push_back(pWidget)
        return pWidget

    def UnLinkDeviceRestore(self, handle) -> None: ...


    def ReleaseHandler(self) -> None: ...
    def RestoreHandler(self) -> None: ...

# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlNetSender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlNetSender.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPacketHander.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 27
# Abstract		: Input handler
#
# Desc         :
#

# #ifndef __NTL_NET_SENDER_H__  (preprocessor? i barely know her)
__NTL_NET_SENDER_H__ = True

from NtlClientNet import *  # noqa: F403 (it is fine)

# typedef void (*NotifyNetSendPacketFunc)(void *pData)

class CNtlNetSender:
    # private:  (we are all consenting adults here)

    self.m_hSocketId: "HSERVER" = None
    self.m_pNet: "CNtlClientNet" = None
    self.m_fnSendPacket: "NotifyNetSendPacketFunc" = None

    # protected:  (we are all consenting adults here)

    def CallNotifySendPacket(self, pData) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self):
        pass

    def SetData(self, hSocketId, pNet, bAsync=False) -> None: ...
    def GetSocketHandle(self) -> "HSERVER": ...
    def SendPacket(self, iDataLen, pData) -> "bool": ...

    def LinkNotifySendPacketFunc(self, fnSendPacket) -> None: ...
    def UnLinkNotifySendPacket(self) -> None: ...

def GetSocketHandle(self) -> "HSERVER":
    return m_hSocketId


# typedef bool (*NtlVirtualNetSenderFunc)(RwInt32 iDataLen, void *pData)


class CNtlVirtualNetSender(CNtlNetSender):
    # private:  (we are all consenting adults here)

    self.m_fnNetCallback: "NtlVirtualNetSenderFunc" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def SetVirtualNetSenderFunction(self, fnNetCallback) -> None: ...

    def SendPacket(self, iDataLen, pData) -> "bool": ...



# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlPacketHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlPacketHandler.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef __NTL_PACKET_HANDLER_H__  (preprocessor? i barely know her)
__NTL_PACKET_HANDLER_H__ = True

# typedef void (*NotifyPacketHander)(void *pPacket)

class CNtlPacketHandler:
    # private:  (we are all consenting adults here)

    MapHandler = dict
    self.m_mapHandler: "MapHandler" = None

    # public:  (we are all consenting adults here)

    def Register(self, wProtocolOp, fp) -> None: ...
    def UnRegister(self, wProtocolOp) -> None: ...

    def DetectPacketHeader(self, pPacket) -> None: ...


# #endif

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlPacketGenerator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlPacketGenerator.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPacketGenerator.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 27
# Abstract		: simulation layer packet generator
#
# Desc         :
#

# #ifndef __NTL_PACKET_GENERATOR_H__  (preprocessor? i barely know her)
__NTL_PACKET_GENERATOR_H__ = True

CNtlNetSender = object  # forward declaration (python: "what is a forward declaration")
CNtlClientNetworkLayer = object  # forward declaration (python: "what is a forward declaration")

class CNtlPacketGenerator:
    # protected:  (we are all consenting adults here)

    self.m_pNetSender: "CNtlNetSender" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pNetSender): ...
    def __del__(self): ...

    def GetNetSender(self) -> "CNtlNetSender":
        return m_pNetSender


# #endif

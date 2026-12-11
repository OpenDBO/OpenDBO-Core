# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLEventHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLEventHandler.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLEventHandler.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 01
# Abstract		: Simulation layer event handler
#
# Desc         :
#


# #ifndef __NTL_SLEVENT_HANDLER_H__  (preprocessor? i barely know her)
__NTL_SLEVENT_HANDLER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

class CNtlSLEventHandler(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

# #endif

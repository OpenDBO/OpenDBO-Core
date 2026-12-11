# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEventHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEventHandler.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEventHandler.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 5. 09
# Abstract		: presentation layer event handler
#
# Desc         :
#


# #ifndef __NTL_PLEVENT_HANDLER_H__  (preprocessor? i barely know her)
__NTL_PLEVENT_HANDLER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

class CNtlPLEventHandler(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

# #endif

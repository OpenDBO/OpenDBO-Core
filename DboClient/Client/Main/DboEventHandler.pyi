# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboEventHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboEventHandler.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboEventHandler.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 29
# Abstract		: DBO event handler
#
# Desc         :
#

# #ifndef __DBO_EVENT_HANDLER_H__  (preprocessor? i barely know her)
__DBO_EVENT_HANDLER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)

class CDboEventHandler(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...



# #endif

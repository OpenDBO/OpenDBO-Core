# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharGuiGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CharGuiGroup.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LobbyGuiGroup.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2006. 12. 7
# Update		: 2007. 10. 10
# Abstract		: DBO lobby stage gui group.
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)

CCharCreateGuiGui = object  # forward declaration (python: "what is a forward declaration")
CCharSelectGui = object  # forward declaration (python: "what is a forward declaration")
CServerSelectGui = object  # forward declaration (python: "what is a forward declaration")
CBackboardGui = object  # forward declaration (python: "what is a forward declaration")

class CCharGuiGroup(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    self.m_pCharCreate: "CCharCreateGuiGui" = None
    self.m_pCharSelect: "CCharSelectGui" = None
    self.m_pServerSelect: "CServerSelectGui" = None
    self.m_pTurnOverBackboard: "CBackboardGui" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

# -*- coding: utf-8 -*-
"""
DboClient/Client/NetPySideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/NetPySideIconGui.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SideIconGui import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief PC방 NetPy 정보/알림및 상점용 사이드 아이콘
#
# \date 2009-04-20
# \author agebreak
class CNetPySideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnSideViewClosed(self) -> "VOID": ...
    def Show(self, bShow) -> None: ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotNetPyBtn: "gui.CSlot" = None
    self.m_slotNetPyMouseEnter: "gui.CSlot" = None
    self.m_slotNetPyMouseLeave: "gui.CSlot" = None
    self.m_pBtnNetPy: "gui.CButton" = None
    self.m_bNetmarbleMemberShip: "RwBool" = None

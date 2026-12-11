# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityPropertyTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityPropertyTree.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_ENTITY_PROPERTY_TREE  (preprocessor? i barely know her)
C_ENTITY_PROPERTY_TREE = True

from PropTree import *  # noqa: F403 (it is fine)

class CEntityPropertyTree(CPropTree):
    # protected:  (we are all consenting adults here)

    self.m_pEntity: "CEntity" = None

    self.m_pBase: "CPropTreeItem" = None

    self.m_pSerialID: "CPropTreeItem" = None
    self.m_pParentID: "CPropTreeItem" = None

    self.m_pCategory: "CPropTreeItem" = None
    self.m_pName: "CPropTreeItem" = None
    self.m_pLocality: "CPropTreeItem" = None

    self.m_pLocation: "CPropTreeItem" = None
    self.m_pLocationX: "CPropTreeItemEdit" = None
    self.m_pLocationY: "CPropTreeItemEdit" = None
    self.m_pLocationZ: "CPropTreeItemEdit" = None

    self.m_pDirection: "CPropTreeItem" = None
    self.m_pDirectionX: "CPropTreeItemEdit" = None
    self.m_pDirectionY: "CPropTreeItemEdit" = None
    self.m_pDirectionZ: "CPropTreeItemEdit" = None

    self.m_pScale: "CPropTreeItem" = None
    self.m_pScaleX: "CPropTreeItemEdit" = None
    self.m_pScaleY: "CPropTreeItemEdit" = None
    self.m_pScaleZ: "CPropTreeItemEdit" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def SetEntity(self, pEntity) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self, pWnd, pEntity=None, bUpdate=True) -> "bool": ...
    def Destroy(self) -> None: ...

    def Update(self, pEntity, bUpdate=True) -> "bool": ...
    def Apply(self, pProperty, bUpdate=False) -> "bool": ...

# #endif // C_ENTITY_PROPERTY_TREE

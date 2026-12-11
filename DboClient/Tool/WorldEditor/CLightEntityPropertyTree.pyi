# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CLightEntityPropertyTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CLightEntityPropertyTree.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_LIGHT_ENTITY_PROPERTY_TREE  (preprocessor? i barely know her)
C_LIGHT_ENTITY_PROPERTY_TREE = True

from CEntityPropertyTree import *  # noqa: F403 (it is fine)

class CLightEntityPropertyTree(CEntityPropertyTree):
    # protected:  (we are all consenting adults here)

    self.m_pLight: "CPropTreeItem" = None

    self.m_pLightType: "CPropTreeItem" = None
    self.m_pAffectType: "CPropTreeItem" = None

    self.m_pLightColor: "CPropTreeItem" = None
    self.m_pLightColorR: "CPropTreeItemEdit" = None
    self.m_pLightColorG: "CPropTreeItemEdit" = None
    self.m_pLightColorB: "CPropTreeItemEdit" = None
    self.m_pLightColorA: "CPropTreeItemEdit" = None

    self.m_pShadow: "CPropTreeItem" = None
    self.m_pShadowOffset: "CPropTreeItemEdit" = None
    self.m_pShadowMultipleFactor: "CPropTreeItemEdit" = None
    self.m_pShadowSubShadowFactor: "CPropTreeItemEdit" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        Initialize()
    def __del__(self):
        Destroy()

    # protected:  (we are all consenting adults here)

    def Initialize(self) -> None: ...

    # public:  (we are all consenting adults here)

    def Create(self, pWnd, pEntity=None, bUpdate=True) -> "bool": ...

    def Update(self, pEntity, bUpdate=True) -> "bool": ...
    def Apply(self, pProperty, bUpdate=False) -> "bool": ...

# #endif // C_LIGHT_ENTITY_PROPERTY_TREE

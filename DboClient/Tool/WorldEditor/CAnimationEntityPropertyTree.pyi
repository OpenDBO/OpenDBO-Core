# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CAnimationEntityPropertyTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CAnimationEntityPropertyTree.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_ANIMATION_ENTITY_PROPERTY_TREE  (preprocessor? i barely know her)
C_ANIMATION_ENTITY_PROPERTY_TREE = True

from CEntityPropertyTree import *  # noqa: F403 (it is fine)

class CAnimationEntityPropertyTree(CEntityPropertyTree):
    # protected:  (we are all consenting adults here)

    self.m_pAnimation: "CPropTreeItem" = None

    self.m_pAnimationSpeed: "CPropTreeItemEdit" = None
    self.m_pAnimationOffset: "CPropTreeItemEdit" = None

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

# #endif // C_ANIMATION_ENTITY_PROPERTY_TREE

# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CCameraEntityPropertyTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CCameraEntityPropertyTree.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_CAMERA_ENTITY_PROPERTY_TREE  (preprocessor? i barely know her)
C_CAMERA_ENTITY_PROPERTY_TREE = True

from CEntityPropertyTree import *  # noqa: F403 (it is fine)

class CCameraEntityPropertyTree(CEntityPropertyTree):
    # protected:  (we are all consenting adults here)

    self.m_pCamera: "CPropTreeItem" = None

    self.m_pCameraRaster: "CPropTreeItem" = None
    self.m_pCameraRasterW: "CPropTreeItemEdit" = None
    self.m_pCameraRasterH: "CPropTreeItemEdit" = None

    self.m_pCameraClipPlane: "CPropTreeItem" = None
    self.m_pCameraClipPlaneN: "CPropTreeItemEdit" = None
    self.m_pCameraClipPlaneF: "CPropTreeItemEdit" = None

    self.m_pCameraBackgroundColor: "CPropTreeItem" = None
    self.m_pCameraBackgroundColorR: "CPropTreeItemEdit" = None
    self.m_pCameraBackgroundColorG: "CPropTreeItemEdit" = None
    self.m_pCameraBackgroundColorB: "CPropTreeItemEdit" = None
    self.m_pCameraBackgroundColorA: "CPropTreeItemEdit" = None

    self.m_pCameraFov: "CPropTreeItemEdit" = None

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

# #endif // C_CAMERA_ENTITY_PROPERTY_TREE

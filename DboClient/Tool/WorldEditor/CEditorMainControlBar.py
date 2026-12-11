# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorMainControlBar.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorMainControlBar.cpp` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from AssetObjectView import *  # noqa: F403 (it is fine)
from CInstanceView import *  # noqa: F403 (it is fine)
from CEditorMainControlBar import *  # noqa: F403 (it is fine)


def __init__(self):
    m_nActiveTab = 0

def __del__(self):
    self.m_font.DeleteObject()

    while not m_views.IsEmpty():
        pMember = m_views.RemoveHead()
        del pMember

def AddViewes(self) -> "int":
    AddView("Resource", RUNTIME_CLASS(CAssetObjectView))
    AddView("Instance", RUNTIME_CLASS(CInstanceView))

    return 2

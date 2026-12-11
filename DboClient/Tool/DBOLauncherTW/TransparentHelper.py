# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/TransparentHelper.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/TransparentHelper.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "stdafx.h"
from TransparentHelper import *  # noqa: F403 (it is fine)


def AttachParent(self, hCtrlWnd) -> None:
    m_hParentWnd = .GetParent( hCtrlWnd )

    if m_hParentWnd and None == .GetProp( m_hParentWnd, TRANSPARENT_CTRL_TAG ):
        .SetProp( m_hParentWnd, TRANSPARENT_CTRL_TAG, m_hParentWnd )

def DrawParentBackground(self, hCtrlWnd, hDC) -> None:
    ASSERT( hDC )
    ASSERT( hCtrlWnd )

    hParent = .GetParent( hCtrlWnd )

    if 0 == .SendMessage( hParent, WM_TRANSPARENT_BK, hDC, hCtrlWnd ):
        .SendMessage( hParent, WM_ERASEBKGND, hDC, 0 )

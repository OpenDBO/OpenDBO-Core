# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/LayerMisc.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/LayerMisc.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ..layermisc import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nCurrentLayer = RESOURCE_LAYER

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CLayerMisc":
    layermisc: "CLayerMisc" = None
    return layermisc

def GetLayer(self, nIndex) -> "CView":
    if not ( nIndex < LAYER_MAXCOUNT ):
        return None

    pMainFrm = AfxGetMainWnd()
    if not pMainFrm:
        return None  # the main frame is still being created

    pView = pMainFrm.m_wndLayerBar.GetView( nIndex )

    return pView

def SetLayer(self, nIndex) -> None:
    OldLayer = m_nCurrentLayer
    m_nCurrentLayer = nIndex

    # TODO : 주로 Focus가 바뀔때 호출되는 함수 이므로 Layer에 따른 전환초기화를 해준다.
    pMainFrm = AfxGetMainWnd()
    pMainFrm.m_wndLayerBar.SetActiveView( m_nCurrentLayer )

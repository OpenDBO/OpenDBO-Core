# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/NaviTestBed.py

Python module, lovingly hand-ported from `DboClient/Tool/NaviTool/NaviTestBed.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NaviTestBed import *  # noqa: F403 (it is fine)

from PathEngine import *  # noqa: F403 (it is fine)
from dxutil import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, hWnd, nWidth, nHeight) -> "BOOL":
    DXUtil_Timer( TIMER_START )

    #m_pTestBed = DLLExport_GetITestBed( hWnd, nWidth, nHeight );



    return True

def Destroy(self) -> None:
    DXUtil_Timer( TIMER_STOP )

def Update(self) -> None:
    m_fTime = DXUtil_Timer( TIMER_GETAPPTIME )
    m_fElapsedTime = DXUtil_Timer( TIMER_GETELAPSEDTIME )

    Update( m_fTime, m_fElapsedTime )

def Update(self, fTime, fElapsedTime) -> None:
    CPathEngine.GetInstance().Update()

    # Update Time

    # Render
    # m_pTestBed->drawMesh();

def Render(self) -> None:
    pass  # TODO(snake): port the rest of this


def TestBedMsgProc(self, hWnd, message, wParam, lParam) -> None:
    pass  # TODO(snake): port the rest of this

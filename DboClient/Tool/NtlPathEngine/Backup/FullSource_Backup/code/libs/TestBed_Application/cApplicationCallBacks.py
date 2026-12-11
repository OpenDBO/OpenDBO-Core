# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cApplicationCallBacks.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cApplicationCallBacks.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from platform_common.Header import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from cApplicationCallBacks import *  # noqa: F403 (it is fine)
from KeyBuffer import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from MouseDX8 import *  # noqa: F403 (it is fine)
from cControlInterface import *  # noqa: F403 (it is fine)
from cGraphicsInterface import *  # noqa: F403 (it is fine)

def __init__(self):
    useDInput = False
    sizeX = 800
    sizeY = 600

def __init__(self, hWnd):
    super().__init__()  # was a C++ initializer list: hWnd( hWnd )


def isMinimised(self) -> "bool":
    return IsIconic( hWnd )

def update(self) -> None:
    nKeyBuffer.clear()
    if cConfig.GetInstance().useDInput:
        tSigned32 dx, dy
        GetMouseDeltaXY_DX8(dx, dy)
        cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
    else:
        cControlInterface.refInstance().updateMouseDeltas()

    cGraphicsInterface.refInstance().endFrame()
    cD3D.refInstance().endScene()
    cD3D.refInstance().beginScene()

def update_DontBeginScene(self) -> None:
    nKeyBuffer.clear()
    if cConfig.GetInstance().useDInput:
        tSigned32 dx, dy
        GetMouseDeltaXY_DX8(dx, dy)
        cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
    else:
        cControlInterface.refInstance().updateMouseDeltas()

    cGraphicsInterface.refInstance().endFrame()
    cD3D.refInstance().endScene()

def update_Redraw(self) -> None:
    nKeyBuffer.clear()
    if cConfig.GetInstance().useDInput:
        tSigned32 dx, dy
        GetMouseDeltaXY_DX8(dx, dy)
        cControlInterface.refInstance().setMouseDeltasTo(dx, -dy)
    else:
        cControlInterface.refInstance().updateMouseDeltas()

    cD3D.refInstance().present()

def beginScene(self) -> None:
    cD3D.refInstance().beginScene()

def exit(self) -> None:
    .exit(0)

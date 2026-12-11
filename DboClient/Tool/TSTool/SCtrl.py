# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/SCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/SCtrl.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from SCtrl import *  # noqa: F403 (it is fine)
from TSView import *  # noqa: F403 (it is fine)


#
# CSCtrl


def __init__(self, pView):
    super().__init__()  # was a C++ initializer list: m_pView( pView )

def GetDoc(self) -> "CTSDoc":
    return m_pView.GetDocument()

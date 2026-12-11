# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SCSGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SCSGui.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

#gui
from gui_define import *  # noqa: F403 (it is fine)

#presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)


# table
from HelpTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SCSGui import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, msg) -> None:
    pass  # TODO(snake): port the rest of this


def SwitchDialog(self, bOpen) -> "RwInt32":
    return 0

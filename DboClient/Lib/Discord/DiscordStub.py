# -*- coding: utf-8 -*-
"""
DboClient/Lib/Discord/DiscordStub.py

Python module, lovingly hand-ported from `DboClient/Lib/Discord/DiscordStub.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Discord import *  # noqa: F403 (it is fine)

CDiscord* CDiscord.m_pInstance = None

def __init__(self):
    pass
def __del__(self):
    pass
def CreateInstance(self) -> "bool":
    return True
def DestroyInstance(self) -> None:
    pass
def UpdateDiscordConnection(self) -> None:
    pass
def SetUseDiscord(self, bFlag) -> None:
    pass
def SetHideName(self, bFlag, bUpdatePresence) -> None:
    pass
def LoginAuthServer(self) -> None:
    pass
def LoginCharServer(self) -> None:
    pass
def LoginChannel(self, channelId, name, level, className, classID) -> None:
    pass
def SetConnected(self, bFlag) -> None:
    pass
def UpdateLevel(self, byLevel) -> None:
    pass
def InitDiscord(self) -> None:
    pass
def UpdatePresence(self) -> None:
    pass
def ClearPresence(self) -> None:
    pass

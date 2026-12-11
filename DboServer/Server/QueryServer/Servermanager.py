# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Servermanager.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Servermanager.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AddGameServer(self, byChannel, sessionId) -> None:
    mapGameServerChannelSession.insert(

def RemoveGameServer(self, byChannel) -> None:
    mapGameServerChannelSession.erase(byChannel)

def GetGsSession(self, channelid) -> "HSESSION":
    dict.iterator it = mapGameServerChannelSession.find(channelid)
    if it != mapGameServerChannelSession.end():
        return it.second

    return INVALID_HSESSION

def Broadcast(self, pPacket, exception=INVALID_SERVERCHANNELID*/) -> None:
    dict.iterator it = mapGameServerChannelSession.begin()

    while True:  # was: for(; it != mapGameServerChannelSession.end(); it++)  TODO(snake): figure out what this loop does
        if it.first != exception:
            g_pApp.Send(it.second, pPacket)

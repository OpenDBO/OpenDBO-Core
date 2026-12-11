# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/ChatPacket.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/ChatPacket.cpp` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)

#--------------------------------------------------------------------------------------//
#		NFY THAT CHAT SERVER STARTED
#--------------------------------------------------------------------------------------//
def Tm_NfyServerBegin(self, pPacket, app) -> None:
    UNREFERENCED_PARAMETER(app)

    req = pPacket.GetPacketData()


    g_pSrvMgr.AddChatServerSession(req.sServerInfo.byServerIndex, self)

    g_pSrvMgr.RefreshServerInfo(req.sServerInfo)

    g_pSrvMgr.OnServerTurnedOn(req.sServerInfo)

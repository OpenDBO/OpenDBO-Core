# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SubNeighborServerInfoManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SubNeighborServerInfoManager.cpp` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGM import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this



def SendMasterServerAlive(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGM_PING_RES))
    res = packet.GetPacketData()
    res.wOpCode = GM_PING_RES
    res.dwTick = GetTickCount()
    packet.SetPacketLen(len(sGM_PING_RES))

    rc = app.SendTo(app.GetMasterServerSession(), packet)
    if rc != NTL_SUCCESS:
        NTL_PRINT(PRINT_APP, "Failed to send ping to master server. Fail :%d[%s]", rc, NtlGetErrorMessage(rc))
        ERR_LOG(LOG_NETWORK, "Failed to send ping to master server. Fail :%d[%s]", rc, NtlGetErrorMessage(rc))

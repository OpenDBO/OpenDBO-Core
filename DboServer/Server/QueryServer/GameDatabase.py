# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/GameDatabase.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/GameDatabase.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from GameDatabase import *  # noqa: F403 (it is fine)
from Servermanager import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)


def __init__(self):
    m_set_Packet.clear()

    pThread = CNtlThreadFactory.CreateThread(self, "GameDBQuery")
    pThread.Start()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddQuery(self, pPacket) -> None:
    packet = CNtlPacket
    packet.SetPacket(pPacket.GetPacketData(), pPacket.GetPacketDataSize())

    m_set_Packet.push_back(packet)


def Run(self) -> None:
    dwThreadStartProcess = GetTickCount()

    while IsRunnable():
        dwThreadStartProcess = GetTickCount()

        for d in :vector<CNtlPacket*>.iterator it = m_set_Packet.begin(); it != m_set_Packet.end(); it += 1:
            packet = *it
            pHeader = packet.GetPacketData()

            match pHeader.wOpCode:


                case _:
                    ERR_LOG(LOG_NETWORK, "Could not find GQ packet %d", pHeader.wOpCode)

            del packet

        m_set_Packet.clear()

        if GetTickCount() - dwThreadStartProcess > 500:
            ERR_LOG(LOG_GENERAL, "Game Database thread needed longer than 500 MS to process")

        Wait(1)

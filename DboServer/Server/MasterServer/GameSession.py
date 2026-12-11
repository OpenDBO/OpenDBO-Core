# -*- coding: utf-8 -*-
"""
DboServer/Server/MasterServer/GameSession.py

Python module, lovingly hand-ported from `DboServer/Server/MasterServer/GameSession.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PacketHead import *  # noqa: F403 (it is fine)
from MasterServer import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#// RECEIVE PACKETS FROM CONNECTED SERVERS
#//////////////////////////////////////////////////////////////////////////////////////////////

def OnAccept(self) -> "int":
    NTL_PRINT(PRINT_APP, "GAME SERVER CONNECTED")

    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "GAME SERVER (server %u channel %u) DISCONNECTED", serverFarmID, serverChannelID)
    g_pSrvMgr.SetServerOff(NTL_SERVER_TYPE_GAME, serverFarmID, serverChannelID, serverChannelID)


def OnDispatch(self, pPacket) -> "int":
    app = NtlSfxGetApp()
    pHeader = pPacket.GetPacketData()

    match pHeader.wOpCode:
        case GM_NOTIFY_SERVER_BEGIN:
            Gm_NfyServerBegin(pPacket,app)
        case GM_LOGIN_REQ:
            Gm_PlayerEnter(pPacket,app)
        case GM_LOGOUT_REQ:
            Gm_PlayerLeave(pPacket,app)
        case GM_MOVE_REQ:
            Gm_PlayerMove(pPacket,app)

        case GM_PLAYER_SWITCH_CHANNEL_REQ:
            Gm_PlayerSwitchChannel(pPacket, app)
        case GM_CHAR_SERVER_TELEPORT_REQ:
            RecvCharServerTeleportReq(pPacket, app)

        case GM_PING_RES:
            req = pPacket.GetPacketData()

            ResetAliveTime()

            dwTick = GetTickCount()
            if dwTick - req.dwTick > 10:
                ERR_LOG(LOG_GENERAL, "Game Server %d Channel %d Ping: %d ", req.serverId, req.serverChannelId, dwTick - req.dwTick)
        break

        case GM_SERVER_SHUT_DOWN:
            Gm_RecvServerShutdownNfy(pPacket, app)
            break

        case GM_DRAGONBALL_SCRAMBLE_SEASON_STATE_NFY:
            RecvDragonballScrambleSeasonStateNfy(pPacket, app)
            break

        case _:
            ERR_LOG(LOG_NETWORK, "Game: Undefined Packet. wOpCode = %u", pHeader.wOpCode)
            break


    return NTL_SUCCESS

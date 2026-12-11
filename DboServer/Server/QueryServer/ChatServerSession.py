# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/ChatServerSession.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/ChatServerSession.cpp` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ChatServerSession import *  # noqa: F403 (it is fine)
from QueryServer import *  # noqa: F403 (it is fine)
from NtlPacketTQ import *  # noqa: F403 (it is fine)

def OnAccept(self) -> "int":
    NTL_PRINT(PRINT_APP, "CHAT SERVER CONNECTED \n")

    return CNtlSession.OnAccept()


def OnClose(self) -> None:
    NTL_PRINT(PRINT_APP, "CHAT SERVER DISCONNECTED \n")


def OnDispatch(self, pPacket) -> "int":
    app = g_pApp

    pHeader = pPacket.GetPacketData()

    #ERR_LOG(LOG_GENERAL, "Receive packet %u", pHeader->wOpCode);

    match pHeader.wOpCode:
        case TQ_GUILD_CREATE_REQ:
            RecvGuildCreateReq(pPacket, app)
            break
        case TQ_GUILD_DATA_REQ:
            RecvGuildDataReq(pPacket, app)
            break
        case TQ_GUILD_DISBAND_REQ:
            RecvGuildDisbandReq(pPacket, app)
            break
        case TQ_GUILD_INVITE_REQ:
            RecvGuildInviteReq(pPacket, app)
            break
        case TQ_GUILD_LEAVE_REQ:
            RecvGuildLeaveReq(pPacket, app)
            break
        case TQ_GUILD_KICK_OUT_REQ:
            RecvGuildKickOutReq(pPacket, app)
            break
        case TQ_GUILD_APPOINT_SECOND_MASTER_REQ:
            RecvGuildAppointSecondMasterReq(pPacket, app)
            break
        case TQ_GUILD_DISMISS_SECOND_MASTER_REQ:
            RecvGuildDismissSecondMasterReq(pPacket, app)
            break
        case TQ_GUILD_CHANGE_GUILD_MASTER_REQ:
            RecvGuildChangeGuildMasterReq(pPacket, app)
            break
        case TQ_GUILD_FUNCTION_ADD_REQ:
            RecvGuildFunctionAddReq(pPacket, app)
            break
        case TQ_GUILD_GIVE_ZENNY_REQ:
            RecvGuildGiveZeniReq(pPacket, app)
            break
        case TQ_GUILD_CHANGE_NOTICE_REQ:
            RecvGuildChangeNoticeReq(pPacket, app)
            break
        case TQ_GUILD_CREATE_MARK_REQ:
            RecvGuildCreateMarkReq(pPacket, app)
            break
        case TQ_GUILD_CHANGE_MARK_REQ:
            RecvGuildChangeMarkReq(pPacket, app)
            break
        case TQ_GUILD_CHANGE_NAME_REQ:
            RecvGuildChangeNameRes(pPacket, app)
            break

        case TQ_DOJO_DATA_REQ:
            RecvDojoDataReq(pPacket, app)
            break
        case TQ_DOJO_CREATE_REQ:
            RecvDojoCreateReq(pPacket, app)
            break
        case TQ_DOJO_UPDATE_REQ:
            RecvDojoUpdateReq(pPacket, app)
            break
        case TQ_DOJO_DEL_REQ:
            RecvDojoDeleteReq(pPacket, app)
            break
        case TQ_DOJO_FUNCTION_ADD_REQ:
            RecvDojoFunctionAddReq(pPacket, app)
            break

        case TQ_DOJO_BUDOKAI_SEED_ADD_REQ:
            RecvDojoBudokaiSeedAddReq(pPacket, app)
            break
        case TQ_DOJO_BUDOKAI_SEED_DEL_REQ:
            RecvDojoBudokaiSeedDelReq(pPacket, app)
            break
        case TQ_DOJO_SCRAMBLE_REWARD_REQ:
            RecvDojoScrambleRewardReq(pPacket, app)
            break
        case TQ_DOJO_CHANGE_NOTICE_REQ:
            RecvDojoChangeNoticeReq(pPacket, app)
            break
        case TQ_TENKAICHIDAISIJYOU_SELL_REQ:
            RecvAuctionHouseSellReq(pPacket, app)
            break
        case TQ_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ:
            RecvAuctionHouseSellCancelReq(pPacket, app)
            break
        case TQ_TENKAICHIDAISIJYOU_BUY_REQ:
            RecvAuctionHouseBuyReq(pPacket, app)
            break
        case TQ_TENKAICHIDAISIJYOU_SERVERDATA_REQ:
            RecvAuctionHouseServerDataReq(pPacket, app)
            break
        case TQ_TENKAICHIDAISIJYOU_PERIODEND_REQ:
            RecvAuctionHousePeriodEndReq(pPacket, app)
            break

        case TQ_MUTE_PLAYER_NFY:
            RecvMutePlayerNfy(pPacket, app)
            break

        case TQ_HLS_SLOT_MACHINE_EXTRACT_REQ:
            RecvHlsSlotMachineExtractReq(pPacket, app)
            break

        case _:
            ERR_LOG(LOG_NETWORK, "Received unknown TQ packet. opcode %d", pHeader.wOpCode)
            break


    return NTL_SUCCESS

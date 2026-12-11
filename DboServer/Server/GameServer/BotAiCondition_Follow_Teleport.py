# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_Follow_Teleport.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_Follow_Teleport.cpp` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_Follow_Teleport import *  # noqa: F403 (it is fine)


def __init__(self, pBot, pParty):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_FOLLOW_TELEPORT, "BOTCONTROL_CONDITION_FOLLOW_TELEPORT")
    m_pParty = pParty

def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    #printf("CBotAiCondition_Follow_Teleport::OnUpdate TO DO \n");

    if GetBot().IsMoveAble():  #not sure if ( (unsigned __int8)((int (__fastcall *)(CBotNpc *))v37->vfptr[7].GetName)(v37) )
        if m_pParty:
            pLeader = m_pParty.GetLeader()
            if pLeader:
                if pLeader.IsSummonablePartyMember():
                    if GetBot().GetID() == pLeader.GetID():
                        m_status = COMPLETED
                    else:
                        if not GetBot().IsInRange(pLeader, NTL_MAX_RADIUS_OF_VISIBLE_AREA):
                            pWorld = pLeader.GetCurWorld()
                            if pWorld:
                                GetBot().GetBotController().ChangeControlState_Teleporting(pWorld.GetID(), pWorld.GetIdx(), pLeader.GetCurLoc(), pLeader.GetCurDir())
                                #	printf("Leader:tblidx %u pWorld->GetID(%u), pWorld->GetIdx(%u), pLeader->GetCurLoc(%f %f %f) bot: %u %u %f %f %f\n", pLeader->GetTblidx(), pWorld->GetID(), pWorld->GetIdx(), pLeader->GetCurLoc().x, pLeader->GetCurLoc().y, pLeader->GetCurLoc().z,
                                #		GetBot()->GetWorldID(), GetBot()->GetWorldTblidx(), GetBot()->GetCurLoc().x, GetBot()->GetCurLoc().y, GetBot()->GetCurLoc().z);
                                m_status = CHANGED
        else:
            ERR_LOG(LOG_BOTAI, "fail : Party is Null")

    return m_status

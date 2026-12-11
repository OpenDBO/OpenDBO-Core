# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobPet.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobPet.cpp` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)

# shared
from NpcTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlFSMCharActLayer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)



def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        # SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_CAN_SKILLUSE | SLFLAG_OBJECT_COLLISION | SLFLAG_LUA_INTERLOCKING | SLFLAG_LUA_TRANSFORM_ENABLE |
        # SLFLAG_TARGET_SELECT_GUI_UPDATE);
        # SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE | SLFLAG_ACTOR_HAVE_MOVEABLE | SLFLAG_ACTOR_HAVE_BATTLE);

        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_CAN_SKILLUSE | SLFLAG_CAN_GROUND_FLY | SLFLAG_LUA_INTERLOCKING | SLFLAG_LUA_TRANSFORM_ENABLE | SLFLAG_TARGET_SELECT_GUI_UPDATE)
        SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE | SLFLAG_ACTOR_HAVE_MOVEABLE | SLFLAG_ACTOR_HAVE_BATTLE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobPet::Create")

    # Set up proxy.
    m_pSobProxy = NTL_NEW CNtlSobCharProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    # control data create
    m_pBeData = NTL_NEW CNtlBeCharData

    if not CNtlSobFeelingActor.Create():
        NTL_RETURN(False)

    # Set class name.
    SetClassName(SLCLASS_NAME_PET)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobPet::Destroy")

    # Remove pet from owner.
    pSobFeelingActor = CNtlSobFeelingActor( GetNtlSobManager().GetSobObject(GetOwnerID()) )
    if pSobFeelingActor:
        pSobFeelingActor.GetPetBuffer().RemovePet(GetSerialID())

    # behavior data
    NTL_DELETE( m_pBeData )

    # actor destroy
    CNtlSobFeelingActor.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    CNtlSobFeelingActor.Update(fElapsed)

def CreateFSM(self) -> "CNtlFSMLayer":
    pFSMLayer = NTL_NEW CNtlFSMCharActLayer
    pFSMLayer.SetActor(self)
    pFSMLayer.Create(SLCONTROLLER_SERVER)

    return pFSMLayer


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobPetCreate(pMsg.pData)

        # Register pet to owner.
        pSobPlayer = CNtlSobPlayer( GetNtlSobManager().GetSobObject(pSobCreate.uPetBrief.pPetBrief.hOwner) )
        if pSobPlayer:
            pSobPlayer.GetPetBuffer().AddPet(pSobCreate.hSerialId)

        #// owner setting.
        if pSobCreate.bOwnerAvatar:
            #	m_pFSMLayer = NTL_NEW CNtlFSMCharActLayer;
            #	m_pFSMLayer->SetActor(this);
            #	m_pFSMLayer->Create(SLCONTROLLER_SUMMON_PET);

            SetServerSyncAvatarType(pSobCreate.uPetBrief.pPetProfile.byAvatarType)
            SetOwnerID(pSobCreate.uPetBrief.pPetProfile.hOwner)

            #	RwUInt32 uiFlags = GetFlags();
            #	SetFlags(uiFlags | SLFLAG_SERVER_SENDER);
        else:
            # m_pFSMLayer = NTL_NEW CNtlFSMCharActLayer;
            # m_pFSMLayer->SetActor(this);
            # m_pFSMLayer->Create(SLCONTROLLER_SERVER);

            SetOwnerID(pSobCreate.uPetBrief.pPetBrief.hOwner)

        # game attribute data setting.
        GetSobAttr().HandleEvents(pMsg)

        #// skill setting
        m_SkillContainer.HandleEvents(pMsg)

        # proxy setting
        GetSobProxy().HandleEvents(pMsg)

        # Set up status and relationship.
        RwV3d vLoc, vDir
        RwV3dAssignMacro(vLoc, pSobCreate.vLoc)
        RwV3dAssignMacro(vDir, pSobCreate.vDir)

        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(self, vLoc, sHStuff)
        vLoc.y = sHStuff.fFinialHeight

        SetPosition(vLoc)
        SetDirection(vDir)

        pSobPetAttr = CNtlSobPetAttr( GetSobAttr() )
        if pSobPetAttr.GetFlyHeight() > 0.0:
            uiFlags = GetFlags()
            SetFlags(uiFlags | SLFLAG_CAN_GROUND_FLY)
    elif pMsg.Id == g_EventSobSkillAction:
        m_SkillContainer.HandleEvents(pMsg)
        CNtlSobFeelingActor.HandleEvents(pMsg)

    CNtlSobFeelingActor.HandleEvents(pMsg)

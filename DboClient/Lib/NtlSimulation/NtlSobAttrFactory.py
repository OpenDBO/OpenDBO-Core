# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAttrFactory.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAttrFactory.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobProjectileAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobVehicleAttr import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobMascotAttr import *  # noqa: F403 (it is fine)


def CreateSobAttrFactory(self, uiClassId) -> "CNtlSobAttr":
    NTL_FUNCTION("CNtlSobAttrFactory::CreateSobAttrFactory")

    #
    # CNtlSLAttrFactory *pFactory = CNtlSLAttrFactory::m_pFactory[uiClassId];
    #
    # if(pFactory)
    # {
    # NTL_RETURN(pFactory->CreateFactory());
    # }

    pObjAttr = None
    match uiClassId:
        case SLCLASS_AVATAR:
            pObjAttr = NTL_NEW CNtlSobAvatarAttr
        break
        case SLCLASS_PLAYER:
            pObjAttr = NTL_NEW CNtlSobPlayerAttr
        break
        case SLCLASS_MONSTER:
            pObjAttr = NTL_NEW CNtlSobMonsterAttr
        break
        case SLCLASS_NPC:
            pObjAttr = NTL_NEW CNtlSobNpcAttr
        break
        case SLCLASS_PET:
            pObjAttr = NTL_NEW CNtlSobPetAttr
        break
        case SLCLASS_SLOT_ITEM:
            pObjAttr = NTL_NEW CNtlSobItemAttr
        break
        case SLCLASS_PROJECTILE:
            pObjAttr = NTL_NEW CNtlSobProjectileAttr
        break
        case SLCLASS_SKILL:
            pObjAttr = NTL_NEW CNtlSobSkillAttr
        break
        case SLCLASS_BUFF:
            pObjAttr = NTL_NEW CNtlSobBuffAttr
        break
        case SLCLASS_WORLD_ITEM:
            pObjAttr = NTL_NEW CNtlSobWorldItemAttr
        break
        case SLCLASS_HTBSKILL:
            pObjAttr = NTL_NEW CNtlSobHTBSkillAttr
        break
        case SLCLASS_ACTIONSKILL:
            pObjAttr = NTL_NEW CNtlSobActionSkillAttr
        break
        case SLCLASS_SLOT_QUESTITEM:
            pObjAttr = NTL_NEW CNtlSobQuestItemAttr
        break
        case SLCLASS_TRIGGER_OBJECT:
            pObjAttr = NTL_NEW CNtlSobTriggerObjectAttr
        break
        case SLCLASS_VEHICLE:
            pObjAttr = NTL_NEW CNtlSobVehicleAttr
        break
        case SLCLASS_DYNAMIC_OBJECT:
            pObjAttr = NTL_NEW CNtlSobDynamicObjectAttr
        break
        case SLCLASS_MASCOT:
            pObjAttr = NTL_NEW CNtlSobMascotAttr
        break

    NTL_RETURN(pObjAttr)

def DeleteSobAttrFactory(self, pSobObj) -> None:
    NTL_FUNCTION("CNtlSobAttrFactory::DeleteSobAttrFactory")

    NTL_DELETE( pSobObj )

    NTL_RETURNVOID()

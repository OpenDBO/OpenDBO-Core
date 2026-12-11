# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptPrivateShop.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptPrivateShop.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptPrivateShop import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldConceptPrivateShop : 판매자
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsEnableAction(self, eAction) -> "RwBool":
    match eAction:
        case E_ACTION_MOVE:
            case E_ACTION_PICK_WORLD:
                case E_ACTION_PICK_OBJECT:
                    case E_ACTION_TARGETTING:
                        case E_ACTION_ATTACK:
                            case E_ACTION_CHANGE_HEADING:
                                case E_ACTION_CHARGING:
                                    case E_ACTION_LOOTING:
                                        case E_ACTION_CAN_COMMUNICATION:
                                            return False

    return True

def GetPrivateShopState(self) -> "RwUInt32":
    return m_uiPrivateShopState

def SetPrivateShopState(self, uiPrivateShopState) -> None:
    m_uiPrivateShopState = uiPrivateShopState

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CNtlWorldConceptPrivateShopVisitor : 구매자
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def IsEnableAction(self, eAction) -> "RwBool":
    match eAction:
        case E_ACTION_MOVE:
            case E_ACTION_PICK_WORLD:
                case E_ACTION_PICK_OBJECT:
                    case E_ACTION_TARGETTING:
                        case E_ACTION_ATTACK:
                            case E_ACTION_CHANGE_HEADING:
                                case E_ACTION_CAMERA_CONTROL:
                                    case E_ACTION_CHARGING:
                                        case E_ACTION_LOOTING:
                                            case E_ACTION_CAN_COMMUNICATION:
                                                return False

    return True

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    match iState:
        case WORLD_STATE_ENTER:
            GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_PRIVATE_SHOP, SLCLASS_AVATAR, False)
            GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_PRIVATE_SHOP, SLCLASS_VEHICLE, False)
        break
        case WORLD_STATE_EXIT:
            GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_PRIVATE_SHOP, SLCLASS_AVATAR, True)
            GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_PRIVATE_SHOP, SLCLASS_VEHICLE, False)
            CNtlWorldConceptController.ChangeState(WORLD_PLAY_NONE)
        break

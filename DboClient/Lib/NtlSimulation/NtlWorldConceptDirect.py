# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptDirect.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptDirect.cpp` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptDirect import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# PL
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# World Concept Direct���� ������ ���� �� �繰 �þ߰Ÿ�
dDIRECT_TERRAIN_FAR = (768.)
dDIRECT_OBJECT_FAR = (768.)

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

    return False

def ChangeState(self, iState) -> None:
    CNtlWorldConceptController.ChangeState(iState)

    match iState:
        case WORLD_STATE_ENTER:
            GetInputActionMap().Reset()
            CNtlSLEventGenerator.ActionMapHalt()

            # Entity Culling占쏙옙 占쏙옙占쏙옙 (by agebreak)
            CNtlPLGlobal.m_bEntityNotCulling = True

            # ���� �þ� �Ÿ�, �繰 �þ� �Ÿ� �ɼ��� �ִ�� �����Ѵ�.
            # 占쏙옙占쏙옙 占시야거몌옙 ( 1lv : 200, 2lv : 300, 3lv : 400, 4lv : 512 )
            if GetNtlPLOptionManager().GetTerrainFar() != dDIRECT_TERRAIN_FAR:
                GetNtlPLOptionManager().SetTerrainFar( dDIRECT_TERRAIN_FAR )

            # �繰 �þ߰Ÿ� : 200, 300, 400, 512 )
            if GetNtlPLOptionManager().GetObjectFar() != dDIRECT_OBJECT_FAR:
                GetNtlPLOptionManager().SetObjectFar( dDIRECT_OBJECT_FAR )

            break
        case WORLD_STATE_EXIT:
            CNtlWorldConceptController.ChangeState(WORLD_PLAY_NONE)

            # 占심쇽옙 占쏙옙占쏙옙
            # 占쏙옙占쏙옙 占시야거몌옙 ( 1lv : 200, 2lv : 300, 3lv : 400, 4lv : 512 )
            nTerrainRangeLevel = GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_TERRAIN_RANGE )
            fTerranRange = 512.
            match nTerrainRangeLevel:
                case 0:
                    fTerranRange = 200.
                    break
                case 1:
                    fTerranRange = 300.
                    break
                case 2:
                    fTerranRange = 400.
                    break
                case 3:
                    fTerranRange = 512.
                    break
                case 4:
                    fTerranRange = 768.
                    break

                case _:
                    fTerranRange = 512.
                    break
            if GetNtlPLOptionManager().GetTerrainFar() != fTerranRange:
                GetNtlPLOptionManager().SetTerrainFar( fTerranRange )

            # �繰 �þ߰Ÿ� : 200, 300, 400, 512 )
            nObjectRangeLevel = GetNtlStorageManager().GetIntData( dSTORAGE_GRAPHIC_OBJECT_RANGE )
            fObjectRange = 512.
            match nObjectRangeLevel:
                case 0:
                    fObjectRange = 200.
                    break
                case 1:
                    fObjectRange = 300.
                    break
                case 2:
                    fObjectRange = 400.
                    break
                case 3:
                    fObjectRange = 512.
                    break
                case 4:
                    fObjectRange = 768.
                    break

                case _:
                    fObjectRange = 512.
                    break

            if GetNtlPLOptionManager().GetObjectFar() != fObjectRange:
                GetNtlPLOptionManager().SetObjectFar( fObjectRange )

            CNtlPLGlobal.m_bEntityNotCulling = False

            break

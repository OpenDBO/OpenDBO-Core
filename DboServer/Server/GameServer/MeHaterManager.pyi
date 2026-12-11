# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/MeHaterManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/MeHaterManager.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_MEHATERMANAGER_H__  (preprocessor? i barely know her)
__INC_DBOG_MEHATERMANAGER_H__ = True


from ContainerMeHater import *  # noqa: F403 (it is fine)

from ObjectManager import *  # noqa: F403 (it is fine)
from CharacterObject import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CMeHaterManager:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pChar) -> "bool": ...
    def Destroy(self) -> None: ...
    def Init(self) -> None: ...
    def GetContainerMeHater(self) -> "CContainerMeHater":
        return &m_cContainerMeHater

    def ForEachNearRange(self, func) -> "bool":
        @dataclass  # was a struct
        class sFOREACH_RANGE:
            std.multimap<float, CCharacterObject*> mapRange
            self.vTemp: "CNtlVector" = None
            self.pOwner: "CCharacterObject" = None

            def __operator___(self, rMeHater) -> None:
                pNpc = g_pObjectManager.GetCharacterObject(rMeHater.second)
                if pNpc:
                    vTemp = pOwner.GetCurLoc() - pNpc.GetCurLoc()
                    vTemp.y = 0.0
                    mapRange.insert(std.pair<float, CCharacterObject*>(vTemp.Length(), pNpc))


        sForEach: "sFOREACH_RANGE" = None
        sForEach.pOwner = m_pChar

        GetContainerMeHater().ForEachCondition(sForEach)

        if sForEach.mapRange.empty():
            return True
        else:
            for d in :multimap<float, CCharacterObject*>.iterator it = sForEach.mapRange.begin(); it != sForEach.mapRange.end(); it += 1:
                if it.second:
                    func(it.second)
            return True

        return False

    # private:  (we are all consenting adults here)

    self.m_pChar: "CCharacter" = None
    self.m_cContainerMeHater: "CContainerMeHater" = None


# #endif

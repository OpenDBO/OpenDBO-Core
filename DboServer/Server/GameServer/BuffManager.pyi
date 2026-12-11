# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffManager.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_BUFFMANAGER_H__  (preprocessor? i barely know her)
__DBOG_BUFFMANAGER_H__ = True


from Buff import *  # noqa: F403 (it is fine)
from NtlLinkArray import *  # noqa: F403 (it is fine)
from NtlLinkList import *  # noqa: F403 (it is fine)

sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sUSE_ITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CSkill = object  # forward declaration (python: "what is a forward declaration")
sAVATAR_ATTRIBUTE = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CCharacterAtt = object  # forward declaration (python: "what is a forward declaration")


class CBuffManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def LeaveGame(self) -> None: ...

    def RegisterBuff(self, rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex=None) -> "bool": ...

    def RegisterSubBuff(self, pBuffInfo, effectCode, hCaster, byBuffGroup, rwResultCode, abyEffectType) -> "bool": ...

    def EnableDisableBuff(self, byBuffIndex, buffType) -> None: ...  #disables buff if enabled / enable buff if disabled

    def RemoveBuff(self, byBuffIndex, buffType, nReason) -> None: ...
    def RemoveBuffTS(self, byBuffIndex, buffType, nReason) -> None: ...

    def EndBuff(self, sourceTblidx, nReason) -> None: ...
    def EndBuffTS(self, sourceTblidx, nReason) -> None: ...

    def EndBuff(self, effectcode) -> None: ...
    def EndBuffs(self, effectcode) -> None: ...

    def EndBuff(self, byBuffIndex, nReason) -> None: ...
    def EndBuffTS(self, byBuffIndex, buffType) -> None: ...

    def EndBlessBuff(self, effectcode) -> None: ...
    def EndBlessBuffTS(self, effectcode) -> None: ...
    def EndSubBuff(self, effectcode, effectcode2) -> None: ...
    def RemoveBlessBuff(self, skillTblidx) -> None: ...
    def RemoveRandomBlessBuff(self) -> None: ...

    def EndCurseBuff(self, effectcode) -> None: ...
    def EndCurseBuffTS(self, effectcode) -> None: ...

    def CheckAndApplyOtherStun(self, byEndState, wEffectCodeEnd) -> "bool": ...
    def OnLoginApplyBuffs(self) -> None: ...

    def LoadBuff(self, pBuff) -> "bool": ...

    def AddBuff(self, pBuff, bNeedToDisplayMessage) -> "bool": ...

    def FindBuff(self, byBuffIndex) -> "CBuff": ...
    def FindBuff(self, byBuffGroup, bySourceType) -> "CBuff": ...
    def FindBuff(self, sourceTblidx, bySourceType) -> "CBuff": ...
    def FindBuff(self, effectcode, effectcode2=INVALID_SYSTEM_EFFECT_CODE) -> "CBuff": ...
    def FindAnyBuff(self, effectcode) -> "CBuff": ...  #find any buf with the effect code

    def FindSubBuff(self, byBuffGroup, bySourceType) -> "CBuff": ...

    def FindCurse(self, effectcode, dwLeastDuration) -> "CBuff": ...

    def HasAirSkillBuff(self) -> "bool": ...

    def RemoveAllBuff(self) -> None: ...
    def RemoveAllBuffExceptApplySelf(self) -> None: ...

    def RemoveAllCurseBuff(self) -> None: ...

    def RemoveAllStun(self) -> None: ...

    def RemoveOldestCurseBuff(self) -> "bool": ...
    def RemoveRandomCurseBuff(self, bDontRemoveBodyCurse=False) -> "bool": ...

    def GetNumberOfBuff(self) -> "int":
        return m_listBuffOrderedByRegisteredTime.GetCount()

    def GetSubBuffCount(self) -> "int":
        return m_subBuffList.GetSize()

    def CopyBuffAttributesTo(self, pCharAtt) -> None: ...

    def SendBuffInfo(self, pPlayer) -> None: ...  #send owner buff infos to pPlayer

    # protected:  (we are all consenting adults here)

    def AddBuff_Internal(self, pBuff, rlistBuff, nMaxBuffCount, bIsLoadedBuff, bNeedToDisplayMessage) -> "bool": ...

    def RemoveBuff_Internal(self, nReason, plistBuff, iterBuff) -> "int": ...

    # protected:  (we are all consenting adults here)


    self.m_pOwnerRef: "CCharacter" = None

    self.m_apBuff = [None] * DBO_MAX_BUFF_CHARACTER_HAS  # was CBuff[DBO_MAX_BUFF_CHARACTER_HAS]

    CNtlLinkArray_Static<CBuff *> m_blessBuffList

    CNtlLinkArray_Static<CBuff *> m_curseBuffList

    CNtlLinkArray_Static<CBuff *> m_subBuffList

    self.m_listBuffOrderedByRegisteredTime: "CNtlLinkList" = None


# #endif

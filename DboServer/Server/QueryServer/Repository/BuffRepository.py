# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/BuffRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/BuffRepository.cpp` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BuffRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteBuffs(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM buffs WHERE char_id=%u", charId)

def DeleteBuff(self, charId, buffIndex) -> None:
    GetCharDB.Execute("DELETE FROM buffs WHERE char_id=%u AND buff_index=%u", charId, buffIndex)

def InsertBuff(self, charId, sourceTblidx, bySourceType, buffIndex, byBuffGroup, dwInitialDuration, dwTimeRemaining, effectValue1, effectValue2, arg1_0, arg1_1, arg1_2, arg2_0, arg2_1, arg2_2) -> None:
    GetCharDB.Execute("INSERT INTO buffs (char_id,source_tblidx,source_type,buff_index,buff_group,initial_duration,time_remaining,effect_value_1,effect_value_2,argument_1_0,argument_1_1,argument_1_2,argument_2_0,argument_2_1,argument_2_2) VALUES (%u,%u,%u,%u,%u,%u,%u,%f,%f,%u,%u,%u,%u,%u,%u)", charId, sourceTblidx, bySourceType, buffIndex, byBuffGroup, dwInitialDuration, dwTimeRemaining, effectValue1, effectValue2, arg1_0, arg1_1, arg1_2, arg2_0, arg2_1, arg2_2)

def UpdateBuffTime(self, dwTimeRemaining, arg1_1, arg1_2, charId, buffIndex) -> None:
    GetCharDB.Execute("UPDATE buffs SET time_remaining=%u,argument_1_1=%u,argument_1_2=%u WHERE char_id=%u AND buff_index=%u", dwTimeRemaining, arg1_1, arg1_2, charId, buffIndex)

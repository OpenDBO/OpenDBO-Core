# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/FriendRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/FriendRepository.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from FriendRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteFriendList(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM friendlist WHERE char_id=%u OR friend_char_id=%u", charId, charId)

def UpdateFriendName(self, wszName, friendId) -> None:
    GetCharDB.Execute("UPDATE friendlist SET friend_name=\"%s\" WHERE friend_char_id=%u", GetCharDB.EscapeWideString(wszName).c_str(), friendId)

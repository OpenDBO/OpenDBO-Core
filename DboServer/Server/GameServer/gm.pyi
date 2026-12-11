# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/gm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/gm.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_GAME_GMM_H__  (preprocessor? i barely know her)
__INC_DBOG_GAME_GMM_H__ = True

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlTokenizerW = object  # forward declaration (python: "what is a forward declaration")
sUG_SERVER_COMMAND = object  # forward declaration (python: "what is a forward declaration")

from NtlAdmin import *  # noqa: F403 (it is fine)



ACMD = lambda name: void (CPlayer* pPlayer, CNtlTokenizerW* pToken, int iLine)


@dataclass  # was a struct
class command_info:
    self.command: "WCHAR" = None
    def void(self, pPlayer, pToken, iLine): ...
    self.eAdminLevel: "eADMIN_LEVEL" = None
extern struct command_info cmd_info[]



def gm_read_command(sPacket, pPlayer) -> None: ...

# system chat line to the gm that used a command
def SendGmFeedback(pPlayer, pwszMessage) -> None: ...


# #endif

# -*- coding: utf-8 -*-
"""
DboServer/Server/CharServer/uc_opcodes.py

Python module, lovingly hand-ported from `DboServer/Server/CharServer/uc_opcodes.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from uc_opcodes import *  # noqa: F403 (it is fine)
from ClientSession import *  # noqa: F403 (it is fine)


def __init__(self):
    BuildOpcodeList()


def __del__(self):
    for i in range(0, UC_OPCODE_END - UC_OPCODE_BEGIN):
        del aOpcodeHandler[i]


def BuildOpcodeList(self) -> None:
    for i in range(0, UC_OPCODE_END - UC_OPCODE_BEGIN):
        aOpcodeHandler[i] = OpcodeHandler<CClientSession>


    StoreOpcode(UC_LOGIN_REQ, "UC_LOGIN_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharServerReq)
    StoreOpcode(UC_CHARACTER_SERVERLIST_REQ, "UC_CHARACTER_SERVERLIST_REQ", PROCESS_THREADUNSAFE, CClientSession.SendServerListRes)
    StoreOpcode(UC_CHARACTER_SERVERLIST_ONE_REQ, "UC_CHARACTER_SERVERLIST_ONE_REQ", PROCESS_THREADUNSAFE, CClientSession.LoadOneServerList)
    StoreOpcode(UC_CHARACTER_ADD_REQ, "UC_CHARACTER_ADD_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharCreateReq)
    StoreOpcode(UC_CHARACTER_DEL_REQ, "UC_CHARACTER_DEL_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharDeleteReq)
    StoreOpcode(UC_CHARACTER_SELECT_REQ, "UC_CHARACTER_SELECT_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharSelectReq)
    StoreOpcode(UC_CHARACTER_EXIT_REQ, "UC_CHARACTER_EXIT_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharExitReq)
    StoreOpcode(UC_CHARACTER_LOAD_REQ, "UC_CHARACTER_LOAD_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharLoadReq)
    StoreOpcode(UC_CHARACTER_DEL_CANCEL_REQ, "UC_CHARACTER_DEL_CANCEL_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCancelCharDeleteReq)
    StoreOpcode(UC_CONNECT_WAIT_CHECK_REQ, "UC_CONNECT_WAIT_CHECK_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharWaitCheckReq)
    StoreOpcode(UC_CONNECT_WAIT_CANCEL_REQ, "UC_CONNECT_WAIT_CANCEL_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCancelWaitReq)
    StoreOpcode(UC_CHARACTER_RENAME_REQ, "UC_CHARACTER_RENAME_REQ", PROCESS_THREADUNSAFE, CClientSession.SendCharRenameReq)

# -*- coding: utf-8 -*-
"""
DboClient/Client/DropItemInfoGuiList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/DropItemInfoGuiList.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DROP_ITEM_INFO_GUI_LIST_H__  (preprocessor? i barely know her)
__DROP_ITEM_INFO_GUI_LIST_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)


import unordered_set  # surely this is on PyPI
from DropItemInfoGui import *  # noqa: F403 (it is fine)

CNtlSobWorldItem = object  # forward declaration (python: "what is a forward declaration")

class CDropItemInfoGuiList(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)


    #! Contructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    #! Events
    def HandleEvents(self, msg) -> "VOID": ...


    # private:  (we are all consenting adults here)
    self.m_pMainDropItemInfoGui: "CDropItemInfoGui" = None
    set m_ListDropItemGui

# #endif//__DROP_ITEM_INFO_GUI_LIST_H__

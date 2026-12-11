# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/UserMessageID.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/UserMessageID.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __USERMESSAGEID_H__  (preprocessor? i barely know her)
__USERMESSAGEID_H__ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

WM_USER_SET_DATA = (WM_USER + 3)
WM_USER_ON_SELECTION_CANCEL = (WM_USER + 4)
WM_USER_ON_SELECTION_OK = (WM_USER + 5)
WM_USER_ON_NEW_SELECTION = (WM_USER + 6)


WM_USER_SELECT_EFFECT_ITEM = (WM_USER + 10)
WM_USER_EFFECT_LOAD = (WM_USER + 11)
WM_USER_ITEM_NAME_CHANGE = (WM_USER + 12)


CEffItem = object  # forward declaration (python: "what is a forward declaration")
CEffAct = object  # forward declaration (python: "what is a forward declaration")

class TREE_ITEM_ATTR(IntEnum):
    TI_ATTR_EFFECT_NONE = auto()
    TI_ATTR_EFFECT_FRAME = auto()
    TI_ATTR_EFFECT_ATOMIC = auto()

@dataclass  # was a struct
class _tagTIAttr:
    self.nAttrID: "int" = None
    self.pEffItem: "CEffItem" = None
    self.h: "int" = None

@dataclass  # was a struct
class _tagActAttr:
    self.pAct: "CEffAct" = None


# #endif // !defined(__USERMESSAGEID_H__)

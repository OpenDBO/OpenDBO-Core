# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPSetItemPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPSetItemPane.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

#
# \ingroup MrPoPo
# \brief Buttons for the game server's GM commands (DboServer/Server/GameServer/gm.cpp)
#
# Every button sends its command with the values of its fields, as typed in the chat.
# The character needs the GM level of the command on the server.
class CMPPSetItemPane(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3254(IntEnum):
        IDD = IDD_MPPSETITEMPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    def OnInitialUpdate(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):

        def OnGMButton(self, nID) -> "afx_msg void": ...

    def AddComboItem(self, nComboID, szName, dwData) -> None: ...
    def GetFieldValue(self, nFieldID, strValue) -> "BOOL": ...  #/< the text of an edit, the item data of a combo box
    def SendCommandOfButton(self, nButtonID) -> None: ...
    def SendTypedCommand(self) -> None: ...
    def CollectDragonBalls(self) -> None: ...

# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaCalc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaCalc.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SRV_SCR_FORMULA_CALC__  (preprocessor? i barely know her)
__SERVER_SRV_SCR_FORMULA_CALC__ = True


from ControlScriptGlobal import *  # noqa: F403 (it is fine)
from SvrScrVariableContainer import *  # noqa: F403 (it is fine)

CControlState = object  # forward declaration (python: "what is a forward declaration")
CControlScriptNode = object  # forward declaration (python: "what is a forward declaration")

class CSvrScrFormulaCalc(CSvrScrVariableContainer):
    eDEFINE = sSSD_MESSAGE.eDEFINE CSvrScrFormulaCalc.

    # public:  (we are all consenting adults here)
    def __init__(self, pControlSate): ...
    def __init__(self, pScriptNode): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Calculate(self, rFormula) -> "bool": ...

    def GetMessageA(self) -> "char": ...

    # protected:  (we are all consenting adults here)

    def ConvertVariable(self, sVariable, rFormula) -> "bool": ...


    self.m_szMsg = [None] * eDEFINE.MAX_MESSAGE_LENGTH + 1  # was char[eDEFINE::MAX_MESSAGE_LENGTH + 1]



# #endif

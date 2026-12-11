# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLServerDeclear.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLServerDeclear.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobGroup.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 23
# Abstract		: Simulation entity group class
#
# Desc         :
#


# #ifndef __NTL_SLSERVER_DECLEAR_H__  (preprocessor? i barely know her)
__NTL_SLSERVER_DECLEAR_H__ = True

# table
sPC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sNPC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sMOB_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sITEM_OPTION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sQUESTITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sMERCHANT_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sHTB_SET_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sACTION_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sCHARM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sCHAT_COMMAND_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sQUEST_TEXT_DATA_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sOBJECT_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sTEXT_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sMOVE_PATTERN_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

CWorldTable = object  # forward declaration (python: "what is a forward declaration")
CPCTable = object  # forward declaration (python: "what is a forward declaration")
CMobTable = object  # forward declaration (python: "what is a forward declaration")
CNPCTable = object  # forward declaration (python: "what is a forward declaration")
CItemTable = object  # forward declaration (python: "what is a forward declaration")
CItemOptionTable = object  # forward declaration (python: "what is a forward declaration")
CQuestItemTable = object  # forward declaration (python: "what is a forward declaration")
CSkillTable = object  # forward declaration (python: "what is a forward declaration")
CSystemEffectTable = object  # forward declaration (python: "what is a forward declaration")
CNewbieTable = object  # forward declaration (python: "what is a forward declaration")
CMerchantTable = object  # forward declaration (python: "what is a forward declaration")
CHTBSetTable = object  # forward declaration (python: "what is a forward declaration")
CUseItemTable = object  # forward declaration (python: "what is a forward declaration")
CCharmTable = object  # forward declaration (python: "what is a forward declaration")
CActionTable = object  # forward declaration (python: "what is a forward declaration")
CChatCommandTable = object  # forward declaration (python: "what is a forward declaration")
CQuestTextDataTable = object  # forward declaration (python: "what is a forward declaration")
CObjectTable = object  # forward declaration (python: "what is a forward declaration")
CTextAllTable = object  # forward declaration (python: "what is a forward declaration")

# character
sCHARSTATE = object  # forward declaration (python: "what is a forward declaration")
sPC_BRIEF = object  # forward declaration (python: "what is a forward declaration")
sMOB_BRIEF = object  # forward declaration (python: "what is a forward declaration")
sNPC_BRIEF = object  # forward declaration (python: "what is a forward declaration")
sSUMMON_PET_BRIEF = object  # forward declaration (python: "what is a forward declaration")
sSUMMON_PET_PROFILE = object  # forward declaration (python: "what is a forward declaration")
sCHARSTATE = object  # forward declaration (python: "what is a forward declaration")
sSKILL_RESULT = object  # forward declaration (python: "what is a forward declaration")

from NtlSharedType import *  # noqa: F403 (it is fine)

# #endif

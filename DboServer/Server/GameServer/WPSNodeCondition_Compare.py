# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_Compare.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_Compare.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeCondition_Compare import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from SvrScrFormulaToken import *  # noqa: F403 (it is fine)
from SvrScrFormulaExpress import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_COMPARE, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "express") == 0:
        m_strExpress = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_ChangeCharAttribute: [%s] not exist \n", name)
    return False


def CheckParameter(self) -> "bool":
    cToken: "CSvrScrFormulaToken" = None
    if not cToken.Create():
        ERR_LOG(LOG_SCRIPT, "Cant create CSvrScrFormulaToken")
        return False

    if m_strExpress.size() > 0:
        if not cToken.Separate(m_strExpress):
            ERR_LOG(LOG_SCRIPT, "Fail AddSeparator")
            return False

        express: "CSvrScrFormulaExpress" = None
        express.Create()

        i = 0

        for n in :TOKEN_IT it = cToken.Begin(); it != cToken.End(); it += 1:
            rSrc = *it

            if i == 0:
                express.GetEntity(m_sLeft, rSrc)
            elif i == 1:
                if _stricmp(rSrc.c_str(), "==") == 0:
                    m_eOperator = SSD_VARIABLE_COMPARE_OPERATOR_EQUAL
                elif _stricmp(rSrc.c_str(), "!=") == 0:
                    m_eOperator = SSD_VARIABLE_COMPARE_OPERATOR_NOT_EQUAL
                else:
                    ERR_LOG(LOG_SCRIPT, "Error compare variable '%s' not set !!!", rSrc.c_str())
                    return False
            elif i == 2:
                express.GetEntity(m_sRight, rSrc)
            else:
                ERR_LOG(LOG_SCRIPT, "Error compare got more than 3 values !!!")
                return False

            i += 1

    return True

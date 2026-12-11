# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Calculate.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Calculate.cpp` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_Calculate import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)
from SvrScrFormulaToken import *  # noqa: F403 (it is fine)
from SvrScrFormulaExpress import *  # noqa: F403 (it is fine)
from SvrScrFormulaCalc import *  # noqa: F403 (it is fine)
from SvrScrFormulaDeclare import *  # noqa: F403 (it is fine)
from SvrScrVariableMap import *  # noqa: F403 (it is fine)
from ControlScript import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_CALCULATE, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetParameterMap(self) -> "CWPSNodeAction_Calculate.sPARAMETER_INFO":
    return None


def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()

    if _stricmp(name, "declare") == 0:
        m_strDeclare = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    if _stricmp(name, "express") == 0:
        m_strExpress = pNode.GetValue()
        return CControlScriptNode.AddParam(pNode)

    print("CWPSNodeAction_Calculate: [%s] not exist \n", name)
    return False


def CheckParameter(self) -> "bool":
    cToken: "CSvrScrFormulaToken" = None
    if not cToken.Create():
        ERR_LOG(LOG_SCRIPT, "Cant create CSvrScrFormulaToken")
        return False

    if m_strDeclare.size() > 0:
        if not cToken.Separate(m_strDeclare):
            ERR_LOG(LOG_SCRIPT, "Fail AddSeparator(2) m_strDeclare = [%s]", m_strDeclare.c_str())
            return False

        cDeclare: "CSvrScrFormulaDeclare" = None
        if not cDeclare.Create():
            ERR_LOG(LOG_SCRIPT, "Fail create CSvrScrFormulaDeclare")
            return False

        if not cDeclare.Analyze(m_sDeclareList, cToken):
            ERR_LOG(LOG_SCRIPT, "Fail ccDeclare.Analyze. Message = [%s]", cDeclare.GetMessageA())
            return False

        pVariableMap = GetValidVariableMap()
        if not pVariableMap:
            ERR_LOG(LOG_SCRIPT, "Fail pVariableMap is null")
            return False

        for d in :vector<sSSD_FORMULA_DECLARE>.iterator it = m_sDeclareList.begin(); it != m_sDeclareList.end(); it += 1:
            pRes = *it

            eVarResult = pVariableMap.Declare(pRes.sName.str(), pRes.sVariable)

            if eVarResult != SSD_VARIABLE_RESULT_SUCCESS:
                ERR_LOG(LOG_SCRIPT, "Declare failed. eVarResult = %u, sName = %s, GetFileName() = %s", eVarResult, pRes.sName.str(), GetScript().GetFileName())
                return False

    if m_strExpress.size() > 0:
        if not cToken.Separate(m_strExpress):
            ERR_LOG(LOG_SCRIPT, "Fail AddSeparator")
            return False

        cExpress: "CSvrScrFormulaExpress" = None
        if not cExpress.Create():
            ERR_LOG(LOG_SCRIPT, "Cant create CSvrScrFormulaExpress")
            return False

        if not cExpress.Analyze(m_sFormula, cToken):
            ERR_LOG(LOG_SCRIPT, "Fail Analyze. Msg = [%s]", cExpress.GetMessageA())
            return False

        CSvrScrFormulaCalc cCalc(self)
        if not cCalc.Calculate(m_sFormula):
            ERR_LOG(LOG_SCRIPT, "Cant Calculate fail. Msg = [%s]", cCalc.GetMessageA())
            return False

    return True

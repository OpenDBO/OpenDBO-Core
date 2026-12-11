# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/FieldMethodImp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/FieldMethodImp.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from FieldMethodImp import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from ISectorMethod import *  # noqa: F403 (it is fine)


def __init__(self, _MethodStyle):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    for i in range(0, m_vecSM.size()):
        m_vecSM[i].DestroySelfRetMap()

def Analyze(self) -> "RwBool":
    for i in range(0, m_vecSM.size()):
        m_vecSM[i].DestroySelfRetMap()

    _pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    _pField = CNtlWorldField(_pMgr.GetFields())
    SectorCnt = 0
    SPos: "RwV3d" = None
    SectorSPos: "RwV3d" = None
    SectorIdx = [None] * 4  # was RwInt32[4]
    pAnalysis = [None] * 4  # was VOID[4]
    AnalyzeRet = [None] * 4  # was RwBool[4]

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        SectorCnt = 0
        SPos = _pField[i].GetSPos()

        while True:  # was: for(RwInt32 l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(RwInt32 m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                SectorSPos.x = m
                SectorSPos.z = l
                SectorIdx[SectorCnt += 1] = _pMgr.GetSectorIdx(SectorSPos)

        for k in range(0, m_vecSM.size()):
            AnalyzeRet[0] = m_vecSM[k].Analyze(SectorIdx[0]); if (not AnalyzeRet[0]) continue
            AnalyzeRet[1] = m_vecSM[k].Analyze(SectorIdx[1]); if (not AnalyzeRet[1]) continue
            AnalyzeRet[2] = m_vecSM[k].Analyze(SectorIdx[2]); if (not AnalyzeRet[2]) continue
            AnalyzeRet[3] = m_vecSM[k].Analyze(SectorIdx[3]); if (not AnalyzeRet[3]) continue

            AnalyzeRet[0] = m_vecSM[k].Analyze(SectorIdx[0]); pAnalysis[0] = m_vecSM[k].GetAnalysis()
            AnalyzeRet[1] = m_vecSM[k].Analyze(SectorIdx[1]); pAnalysis[1] = m_vecSM[k].GetAnalysis()
            AnalyzeRet[2] = m_vecSM[k].Analyze(SectorIdx[2]); pAnalysis[2] = m_vecSM[k].GetAnalysis()
            AnalyzeRet[3] = m_vecSM[k].Analyze(SectorIdx[3]); pAnalysis[3] = m_vecSM[k].GetAnalysis()

            m_vecSM[k].m_SelfRetMap.insert(ISectorMethod.tSELF_VALUE_TYPE(SectorIdx[0], pAnalysis[0]))
            m_vecSM[k].m_SelfRetMap.insert(ISectorMethod.tSELF_VALUE_TYPE(SectorIdx[1], pAnalysis[1]))
            m_vecSM[k].m_SelfRetMap.insert(ISectorMethod.tSELF_VALUE_TYPE(SectorIdx[2], pAnalysis[2]))
            m_vecSM[k].m_SelfRetMap.insert(ISectorMethod.tSELF_VALUE_TYPE(SectorIdx[3], pAnalysis[3]))

            # 			AnalyzeRet[0] = m_vecSM[k]->Analyze(SectorIdx[0]);	pAnalysis[0] = m_vecSM[k]->GetAnalysis();
            # 			AnalyzeRet[1] = m_vecSM[k]->Analyze(SectorIdx[1]);	pAnalysis[1] = m_vecSM[k]->GetAnalysis();
            # 			AnalyzeRet[2] = m_vecSM[k]->Analyze(SectorIdx[2]);	pAnalysis[2] = m_vecSM[k]->GetAnalysis();
            # 			AnalyzeRet[3] = m_vecSM[k]->Analyze(SectorIdx[3]);	pAnalysis[3] = m_vecSM[k]->GetAnalysis();
            #
            # 			if(AnalyzeRet[0] && AnalyzeRet[1] && AnalyzeRet[2] && AnalyzeRet[3])
            # 			{
            # 				m_vecSM[k]->m_SelfRetMap.insert(ISectorMethod::tSELF_VALUE_TYPE(SectorIdx[0], pAnalysis[0]));
            # 				m_vecSM[k]->m_SelfRetMap.insert(ISectorMethod::tSELF_VALUE_TYPE(SectorIdx[1], pAnalysis[1]));
            # 				m_vecSM[k]->m_SelfRetMap.insert(ISectorMethod::tSELF_VALUE_TYPE(SectorIdx[2], pAnalysis[2]));
            # 				m_vecSM[k]->m_SelfRetMap.insert(ISectorMethod::tSELF_VALUE_TYPE(SectorIdx[3], pAnalysis[3]));
            # 			}
            # 			else
            # 			{
            # 				// 메모리 누수 남. void 형 삭제로 인해 소멸자 호출이 안됨.
            # 				NTL_DELETE(pAnalysis[0]);
            # 				NTL_DELETE(pAnalysis[1]);
            # 				NTL_DELETE(pAnalysis[2]);
            # 				NTL_DELETE(pAnalysis[3]);
            # 			}

    return True

def Execute(self) -> "RwBool":
    for i in range(0, m_vecSM.size()):
        m_vecSM[i].Execute(eSMETI_FIELD)

    return True

def Report(self) -> "RwBool":
    for i in range(0, m_vecSM.size()):
        m_vecSM[i].Report()

    return True

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTBCrowdController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTBCrowdController.cpp` (174 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdController import *  # noqa: F403 (it is fine)
from NtlSLCENode import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bLoop = True
    m_fLifeTime = 0.0
    m_fInstanceTime = 0.0

def __del__(self):
    for each(CNtlSLCENode* pNode in m_listNode)
        pNode.Destory()
        NTL_DELETE(pNode)
    m_listNode.clear()

def Create(self) -> None:
    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode:
            pNode.Create()

def Destroy(self) -> None:
    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode:
            pNode.Destory()

def Update(self, fElapsedTime) -> "RwBool":
    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode:
            pNode.Update(fElapsedTime)

    if not IsLoop():
        m_fInstanceTime += fElapsedTime
        if m_fInstanceTime >= m_fLifeTime:
            m_fInstanceTime = 0.
            Destroy()
            return False

    return True

def Load(self, s) -> "RwBool":
    nSize = 0
    nType = 0
    pCENode = None

    s>>m_strKeyName
    s>>m_bLoop
    s>>m_fLifeTime
    s>>nSize
    s>>m_v3Pos.x
    s>>m_v3Pos.y
    s>>m_v3Pos.z

    for i in range(0, nSize):
        s>>nType

        match nType:
            case CNtlSLCENode::
                E_CE_EFFECT:
                    pass  # TODO(snake): port the rest of this
            pCENode = NTL_NEW CNtlSLCENodeEffect()
            break
            case CNtlSLCENode::
                E_CE_SOUND:
                    pass  # TODO(snake): port the rest of this
            pCENode = NTL_NEW CNtlSLCENodeSound()
            break
            case CNtlSLCENode::
                E_CE_JUDGE:
                    pass  # TODO(snake): port the rest of this
            pCENode = NTL_NEW CNtlSLCENodeReferee()
            break
            # case CNtlSLCENode::E_CE_BALLOON:
            # pCENode = NTL_NEW CNtlSLCENodeBalloon();
            # break;
            case _:
                NTL_ASSERTFAIL("[CENode] Not Type")
            break

        pCENode.Load(s)
        pCENode.SetPosition(m_v3Pos)

        AddNode(pCENode)

    return True

def Save(self, s) -> "RwBool":
    s<<m_strKeyName
    s<<m_bLoop
    s<<m_fLifeTime
    s<<m_listNode.size()
    s<<m_v3Pos.x
    s<<m_v3Pos.y
    s<<m_v3Pos.z

    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode:
            pNode.Save(s)
    return True

def AddNode(self, pCENode) -> None:
    m_listNode.push_back(pCENode)

def RemoveNode(self, pCENode) -> None:
    m_listNode.remove(pCENode)

def GetNode(self, szName) -> "CNtlSLCENode":
    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode.GetName() == szName:
            return pNode

    return None

def SetPosition(self, vPos) -> None:
    for each(CNtlSLCENode* pNode in m_listNode)
        if pNode:
            pNode.SetPosition(vPos)

    m_v3Pos = vPos

def GetPosition(self) -> "RwV3d":
    return m_v3Pos

def HandleEvents(self, pMsg) -> None:
    for each( CNtlSLCENode* pNode in m_listNode )
    pNode.HandleEvents(pMsg)

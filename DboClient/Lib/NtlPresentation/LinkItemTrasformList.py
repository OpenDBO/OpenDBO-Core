# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/LinkItemTrasformList.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/LinkItemTrasformList.cpp` (315 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from LinkItemTrasformList import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlLogic import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

def __init__(self, _EGCT, _LIT):
    m_LIT[_EGCT] = _LIT

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Set(self, _EGCT, _LIT) -> "VOID":
    m_LIT[_EGCT] = _LIT

def Get(self, _EGCT) -> "sLINK_ITEM_TRASFORM":
    return &m_LIT[_EGCT]

#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetInstance(self) -> "CLinkItemTrasformList":
    s_LinkItemTransformList: "CLinkItemTrasformList" = None
    return s_LinkItemTransformList

def __init__(self):
    Create()

def __del__(self):
    Destroy()

def Refresh(self) -> None:
    Destroy()
    Create()

def Create(self) -> None:
    XMLDoc: "CNtlXMLDoc" = None

    if not XMLDoc.Create():
        NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.Create()\n")
        return

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pPackBuffer = None
        iPackSize = 0

        GetNtlResourcePackManager().LoadScript(dLINK_ITEM_TRANSFORM_LIST_XML_FILE_PATH, (void**)&pPackBuffer, iPackSize)
        if pPackBuffer:
            pTempBuffer = NTL_NEW BYTE [iPackSize + 1]
            memcpy(pTempBuffer, pPackBuffer, iPackSize)
            pTempBuffer[iPackSize] = '\0'

            if not XMLDoc.LoadXML(pTempBuffer):
                XMLDoc.Destroy()
                NTL_ARRAY_DELETE(pTempBuffer)
                NTL_ARRAY_DELETE(pPackBuffer)
                NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.Load(dLINK_ITEM_TRANSFORM_LIST_XML_FILE_PATH)\n")
                return
            NTL_ARRAY_DELETE(pTempBuffer)
            NTL_ARRAY_DELETE(pPackBuffer)
    else:
        if not XMLDoc.Load(dLINK_ITEM_TRANSFORM_LIST_XML_FILE_PATH):
            XMLDoc.Destroy()
            NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.Load(dLINK_ITEM_TRANSFORM_LIST_XML_FILE_PATH)\n")
            return

    pItemPropertyNodeList = XMLDoc.SelectNodeList((char*)"ITEM_TRANSFORM")
    if pItemPropertyNodeList == None:
        NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), pItemPropertyNodeList == NULL")
        return

    itemPropertyCount = 0
    pItemPropertyNodeList.get_length(itemPropertyCount)
    for i in range(0, itemPropertyCount):
        pItemPropertyNode = None
        pItemPropertyNodeList.get_item(i, pItemPropertyNode)
        if pItemPropertyNode:
            pLMPNodeList = None
            pItemPropertyNode.selectNodes(L"LINK_MESH_PREFIX", pLMPNodeList)
            if pLMPNodeList == None:
                NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), pLMPNodeList == NULL")
                return

            if pLMPNodeList:
                LMPTypeCount = 0
                pLMPNodeList.get_length(LMPTypeCount)
                for m in range(0, LMPTypeCount):
                    pLMPTypeNode = None
                    pLMPNodeList.get_item(m, pLMPTypeNode)
                    if pLMPTypeNode:
                        sLMPName = [0,]
                        if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode,"TYPE", sLMPName, len(sLMPName)):
                            NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pLMPTypeNode, ""TYPE"", sLMPName, sizeof(sLMPName))")
                            return

                        pTypeNode = None
                        pTypeNodeList = None

                        pLMPTypeNode.selectNodes(L"DATA", pTypeNodeList)

                        if pTypeNodeList:
                            dataCount = 0
                            pTypeNodeList.get_length(dataCount)
                            for t in range(0, dataCount):
                                pDataNode = None
                                pTypeNodeList.get_item(t, pDataNode)
                                szType = [0,]
                                char szSCL[3][32] = [0,]
                                char szROT[3][32] = [0,]
                                char szPOS[3][32] = [0,]

                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""TYPE"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"CHAR_TYPE", szType, len(szType)):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""CHAR_TYPE"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"SCL_X", szSCL[0], len(szSCL[0])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""SCL_X"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"SCL_Y", szSCL[1], len(szSCL[1])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""SCL_Y"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"SCL_Z", szSCL[2], len(szSCL[2])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""SCL_Z"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"ROT_X", szROT[0], len(szROT[0])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""ROT_X"", szType, sizeof(szType))")
                                    return

                                strcpy_s(szROT[1], 32, "1.0")
                                strcpy_s(szROT[2], 32, "1.0")

                                #
                                # if(!XMLDoc.GetTextWithAttributeName(pDataNode,"ROT_Y", szROT[1], sizeof(szROT[1])))
                                # {
                                # NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""ROT_Y"", szType, sizeof(szType))");
                                # return;
                                # }
                                # if(!XMLDoc.GetTextWithAttributeName(pDataNode,"ROT_Z", szROT[2], sizeof(szROT[2])))
                                # {
                                # NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""ROT_Z"", szType, sizeof(szType))");
                                # return;
                                # }
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"POS_X", szPOS[0], len(szPOS[0])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""POS_X"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"POS_Y", szPOS[1], len(szPOS[1])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""POS_Y"", szType, sizeof(szType))")
                                    return
                                if not XMLDoc.GetTextWithAttributeName(pDataNode,"POS_Z", szPOS[2], len(szPOS[2])):
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), !XMLDoc.GetTextWithAttributeName(pDataNode,""POS_Z"", szType, sizeof(szType))")
                                    return

                                # get a char type id
                                eRGCT = RACE_GENDER_CLASS_TYPE_INVALID

                                if not _stricmp(szType, "HUMAN_ADULT_MALE_FIGHTER"):
                                    eRGCT = HUMAN_ADULT_MALE_FIGHTER
                                elif not _stricmp(szType, "HUMAN_ADULT_MALE_MYSTIC"):
                                    eRGCT = HUMAN_ADULT_MALE_MYSTIC
                                elif not _stricmp(szType, "HUMAN_ADULT_MALE_ENGINEER"):
                                    eRGCT = HUMAN_ADULT_MALE_ENGINEER
                                elif not _stricmp(szType, "HUMAN_CHILD_MALE_FIGHTER"):
                                    eRGCT = HUMAN_CHILD_MALE_FIGHTER
                                elif not _stricmp(szType, "HUMAN_CHILD_MALE_MYSTIC"):
                                    eRGCT = HUMAN_CHILD_MALE_MYSTIC
                                elif not _stricmp(szType, "HUMAN_CHILD_MALE_ENGINEER"):
                                    eRGCT = HUMAN_CHILD_MALE_ENGINEER
                                elif not _stricmp(szType, "HUMAN_ADULT_FEMALE_FIGHTER"):
                                    eRGCT = HUMAN_ADULT_FEMALE_FIGHTER
                                elif not _stricmp(szType, "HUMAN_ADULT_FEMALE_MYSTIC"):
                                    eRGCT = HUMAN_ADULT_FEMALE_MYSTIC
                                elif not _stricmp(szType, "HUMAN_ADULT_FEMALE_ENGINEER"):
                                    eRGCT = HUMAN_ADULT_FEMALE_ENGINEER
                                elif not _stricmp(szType, "HUMAN_CHILD_FEMALE_FIGHTER"):
                                    eRGCT = HUMAN_CHILD_FEMALE_FIGHTER
                                elif not _stricmp(szType, "HUMAN_CHILD_FEMALE_MYSTIC"):
                                    eRGCT = HUMAN_CHILD_FEMALE_MYSTIC
                                elif not _stricmp(szType, "HUMAN_CHILD_FEMALE_ENGINEER"):
                                    eRGCT = HUMAN_CHILD_FEMALE_ENGINEER
                                elif not _stricmp(szType, "NAMEK_ADULT_FIGHTER"):
                                    eRGCT = NAMEK_ADULT_FIGHTER
                                elif not _stricmp(szType, "NAMEK_ADULT_MYSTIC"):
                                    eRGCT = NAMEK_ADULT_MYSTIC
                                elif not _stricmp(szType, "NAMEK_CHILD_FIGHTER"):
                                    eRGCT = NAMEK_CHILD_FIGHTER
                                elif not _stricmp(szType, "NAMEK_CHILD_MYSTIC"):
                                    eRGCT = NAMEK_CHILD_MYSTIC
                                elif not _stricmp(szType, "MAJIN_ADULT_MALE_MIGHTY"):
                                    eRGCT = MAJIN_ADULT_MALE_MIGHTY
                                elif not _stricmp(szType, "MAJIN_ADULT_MALE_WONDER"):
                                    eRGCT = MAJIN_ADULT_MALE_WONDER
                                elif not _stricmp(szType, "MAJIN_CHILD_MALE_MIGHTY"):
                                    eRGCT = MAJIN_CHILD_MALE_MIGHTY
                                elif not _stricmp(szType, "MAJIN_CHILD_MALE_WONDER"):
                                    eRGCT = MAJIN_CHILD_MALE_WONDER
                                elif not _stricmp(szType, "MAJIN_ADULT_FEMALE_MIGHTY"):
                                    eRGCT = MAJIN_ADULT_FEMALE_MIGHTY
                                elif not _stricmp(szType, "MAJIN_ADULT_FEMALE_WONDER"):
                                    eRGCT = MAJIN_ADULT_FEMALE_WONDER
                                elif not _stricmp(szType, "MAJIN_CHILD_FEMALE_MIGHTY"):
                                    eRGCT = MAJIN_CHILD_FEMALE_MIGHTY
                                elif not _stricmp(szType, "MAJIN_CHILD_FEMALE_WONDER"):
                                    eRGCT = MAJIN_CHILD_FEMALE_WONDER
                                else:
                                    NTL_ASSERTFAIL("CLinkItemTrasformList::Create(), eRACE_GENDER_CLASS_TYPE eRGCT = RACE_GENDER_CLASS_TYPE_INVALID;")
                                    return

                                LinkItemTrasform: "sLINK_ITEM_TRASFORM" = None
                                for v in range(0, 3):
                                    LinkItemTrasform._SCL[v] = atof(szSCL[v])
                                    LinkItemTrasform._ROT[v] = atof(szROT[v])
                                    LinkItemTrasform._POS[v] = atof(szPOS[v])

                                strLMPName = sLMPName
                                Set(strLMPName, eRGCT, LinkItemTrasform)

    XMLDoc.Destroy()

def Destroy(self) -> None:
    The = m_mapLinkItemTransformChunk.begin()

    while The != m_mapLinkItemTransformChunk.end():
        pDel = The.second
        NTL_DELETE(pDel)

        The = m_mapLinkItemTransformChunk.erase(The)

    m_mapLinkItemTransformChunk.clear()

def Set(self, _KeyStr, _EGCT, _LIT) -> "VOID":
    The = m_mapLinkItemTransformChunk.find(_KeyStr)

    if The == m_mapLinkItemTransformChunk.end():
        pAdd = NTL_NEW CLinkItemTrasformChunk(_EGCT, _LIT)

        m_mapLinkItemTransformChunk.insert(tLINK_ITEM_TRASFORM_MAP_VALUE(_KeyStr, pAdd))
    else:
        return CLinkItemTrasformChunk(The.second).Set(_EGCT, _LIT)

def Get(self, _KeyStr, _EGCT) -> "sLINK_ITEM_TRASFORM":
    if _EGCT == RACE_GENDER_CLASS_TYPE_INVALID:
        return None

    The = m_mapLinkItemTransformChunk.find(_KeyStr)

    if The != m_mapLinkItemTransformChunk.end():
        return CLinkItemTrasformChunk(The.second).Get(_EGCT)

    return None

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDefaultItemData.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDefaultItemData.cpp` (1287 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlLogic import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)


def GetInstance(self) -> "CNtlDefaultItemTable":
    s_DefaultItemTable: "CNtlDefaultItemTable" = None
    return s_DefaultItemTable


def GetCharType(self, _Class, _Gender, bIsAdult) -> "eRACE_GENDER_CLASS_TYPE":
    #///////////////////////////////////////////////////////////////////////////////////
    # HUMAN
    #///////////////////////////////////////////////////////////////////////////////////

    if _Class == PC_CLASS_HUMAN_FIGHTER or _Class == PC_CLASS_STREET_FIGHTER or _Class == PC_CLASS_SWORD_MASTER:
        if _Gender == GENDER_MALE:
            return bIsAdult ? HUMAN_ADULT_MALE_FIGHTER : HUMAN_CHILD_MALE_FIGHTER
        elif _Gender == GENDER_FEMALE:
            return bIsAdult ? HUMAN_ADULT_FEMALE_FIGHTER : HUMAN_CHILD_FEMALE_FIGHTER
    elif _Class == PC_CLASS_HUMAN_MYSTIC or _Class == PC_CLASS_CRANE_ROSHI or _Class == PC_CLASS_TURTLE_ROSHI:
        if _Gender == GENDER_MALE:
            return bIsAdult ? HUMAN_ADULT_MALE_MYSTIC : HUMAN_CHILD_MALE_MYSTIC
        elif _Gender == GENDER_FEMALE:
            return bIsAdult ? HUMAN_ADULT_MALE_MYSTIC : HUMAN_CHILD_FEMALE_MYSTIC
    elif _Class == PC_CLASS_HUMAN_ENGINEER or _Class == PC_CLASS_GUN_MANIA or _Class == PC_CLASS_MECH_MANIA:
        if _Gender == GENDER_MALE:
            return bIsAdult ? HUMAN_ADULT_MALE_ENGINEER : HUMAN_CHILD_MALE_ENGINEER
        elif _Gender == GENDER_FEMALE:
            return bIsAdult ? HUMAN_ADULT_FEMALE_ENGINEER : HUMAN_CHILD_FEMALE_ENGINEER

    #///////////////////////////////////////////////////////////////////////////////////
    # NAMEK
    #///////////////////////////////////////////////////////////////////////////////////
    elif _Class == PC_CLASS_NAMEK_FIGHTER or _Class == PC_CLASS_DARK_WARRIOR or _Class == PC_CLASS_SHADOW_KNIGHT:
        return bIsAdult ? NAMEK_ADULT_FIGHTER : NAMEK_CHILD_FIGHTER
    elif _Class == PC_CLASS_NAMEK_MYSTIC or _Class == PC_CLASS_DENDEN_HEALER or _Class == PC_CLASS_POCO_SUMMONER:
        return bIsAdult ? NAMEK_ADULT_MYSTIC : NAMEK_CHILD_MYSTIC

    #///////////////////////////////////////////////////////////////////////////////////
    # MAJIN
    #///////////////////////////////////////////////////////////////////////////////////
    if _Class == PC_CLASS_MIGHTY_MAJIN or _Class == PC_CLASS_GRAND_MA or _Class == PC_CLASS_ULTI_MA:
        if _Gender == GENDER_MALE:
            return bIsAdult ? MAJIN_ADULT_MALE_MIGHTY : MAJIN_CHILD_MALE_MIGHTY
        elif _Gender == GENDER_FEMALE:
            return bIsAdult ? MAJIN_ADULT_FEMALE_MIGHTY : MAJIN_CHILD_FEMALE_MIGHTY
    elif _Class == PC_CLASS_WONDER_MAJIN or _Class == PC_CLASS_PLAS_MA or _Class == PC_CLASS_KAR_MA:
        if _Gender == GENDER_MALE:
            return bIsAdult ? MAJIN_ADULT_MALE_WONDER : MAJIN_CHILD_MALE_WONDER
        elif _Gender == GENDER_FEMALE:
            return bIsAdult ? MAJIN_ADULT_FEMALE_WONDER : MAJIN_CHILD_FEMALE_WONDER

    return RACE_GENDER_CLASS_TYPE_INVALID

def GetClassGenderType(self, uiRace, uiGender, bIsAdult) -> "EClassGenderType":
    if uiRace == RACE_HUMAN:
        if uiGender == GENDER_MALE:
            return bIsAdult ? HUMAN_ADULT_MALE : HUMAN_CHILD_MALE
        else:
            return bIsAdult ? HUMAN_ADULT_FEMALE : HUMAN_CHILD_FEMALE
    elif uiRace == RACE_NAMEK:
        return bIsAdult ? NAMEK_ADULT : NAMEK_CHILD
    elif uiRace == RACE_MAJIN:
        if uiGender == GENDER_MALE:
            return bIsAdult ? MAJIN_ADULT_MALE : MAJIN_CHILD_MALE
        else:
            return bIsAdult ? MAJIN_ADULT_FEMALE : MAJIN_CHILD_FEMALE

    return CLASS_GENDER_INVALID

def GetHeadKeyName(self, eClassGenderType, uiHeadType) -> "str":
    uiKey = CREATE_DEF_ITEM_HEAD(eClassGenderType, uiHeadType)

    if m_mapHeadKeyName.find( uiKey ) == m_mapHeadKeyName.end():
        return None

    return &m_mapHeadKeyName[uiKey]

def AddHeadKeyName(self, eClassGenderType, uiHeadType, strHeadKeyName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_HEAD(eClassGenderType, uiHeadType)

    if m_mapHeadKeyName.find( uiKey ) != m_mapHeadKeyName.end():
        NTL_ASSERTE(0)
        return False

    m_mapHeadKeyName[uiKey] = strHeadKeyName

    return True

def GetSuperSaiyanHeadKeyName(self, eClassGenderType, uiHeadType) -> "str":
    uiKey = CREATE_DEF_ITEM_HEAD(eClassGenderType, uiHeadType)

    if m_mapSuperSaiyanHeadKeyName.find( uiKey ) == m_mapSuperSaiyanHeadKeyName.end():
        return None

    return &m_mapSuperSaiyanHeadKeyName[uiKey]

def AddSuperSaiyanHeadKeyName(self, eClassGenderType, uiHeadType, strHeadKeyName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_HEAD(eClassGenderType, uiHeadType)

    if m_mapSuperSaiyanHeadKeyName.find( uiKey ) != m_mapSuperSaiyanHeadKeyName.end():
        NTL_ASSERTE(0)
        return False

    m_mapSuperSaiyanHeadKeyName[uiKey] = strHeadKeyName

    return True

def GetHeadBaseTextureName(self, eClassGenderType, uiHeadType, uiSkinColorType) -> "str":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiHeadType, uiSkinColorType)
    if m_mapHeadBaseTexName.find( uiKey ) == m_mapHeadBaseTexName.end():
        return None

    return &m_mapHeadBaseTexName[uiKey]

def AddHeadBaseTextureName(self, eClassGenderType, uiHeadType, uiSkinColorType, strFaceTextureName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiHeadType, uiSkinColorType)
    if m_mapHeadBaseTexName.find( uiKey ) != m_mapHeadBaseTexName.end():
        NTL_ASSERTE(0)
        return False

    m_mapHeadBaseTexName[uiKey] = strFaceTextureName
    return True

def GetFaceKeyName(self, eClassGenderType, uiFaceType) -> "str":
    uiKey = CREATE_DEF_ITEM_FACE(eClassGenderType, uiFaceType)
    if m_mapFaceKeyName.find( uiKey ) == m_mapFaceKeyName.end():
        return None
    return &m_mapFaceKeyName[uiKey]

def AddFaceKeyName(self, eClassGenderType, uiFaceType, strFaceKeyName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_FACE(eClassGenderType, uiFaceType)

    if m_mapFaceKeyName.find( uiKey ) != m_mapFaceKeyName.end():
        NTL_ASSERTE(0)
        return False

    m_mapFaceKeyName[uiKey] = strFaceKeyName

    return True

def GetFaceBaseTextureName(self, eClassGenderType, uiFaceType, uiColorType) -> "str":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiColorType)
    if m_mapFaceBaseTexName.find( uiKey ) == m_mapFaceBaseTexName.end():
        return None

    return &m_mapFaceBaseTexName[uiKey]

def AddFaceBaseTextureName(self, eClassGenderType, uiFaceType, uiColorType, strFaceTextureName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiColorType)
    if m_mapFaceBaseTexName.find( uiKey ) != m_mapFaceBaseTexName.end():
        NTL_ASSERTE(0)
        return False

    m_mapFaceBaseTexName[uiKey] = strFaceTextureName
    return True

def GetFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColorType)
    if m_mapFaceMultiTexName.find( uiKey ) == m_mapFaceMultiTexName.end():
        return None

    return &m_mapFaceMultiTexName[uiKey]

def AddFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType, strHairKeyName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColorType)
    if m_mapFaceMultiTexName.find( uiKey ) != m_mapFaceMultiTexName.end():
        NTL_ASSERTE(0)
        return False

    m_mapFaceMultiTexName[uiKey] = strHairKeyName
    return True


def GetSuperSaiyanFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColorType)
    if m_mapSuperSaiyanFaceMultiTexName.find( uiKey ) == m_mapSuperSaiyanFaceMultiTexName.end():
        return None

    return &m_mapSuperSaiyanFaceMultiTexName[uiKey]

def AddSuperSaiyanFaceMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColortype, strFaceTextureName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColortype)
    if m_mapSuperSaiyanFaceMultiTexName.find( uiKey ) != m_mapSuperSaiyanFaceMultiTexName.end():
        NTL_ASSERTE(0)
        return False

    m_mapSuperSaiyanFaceMultiTexName[uiKey] = strFaceTextureName
    return True

def GetFaceAniMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType) -> "str":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColorType)
    if m_mapFaceAniMultiTexName.find( uiKey ) == m_mapFaceAniMultiTexName.end():
        return None

    return &m_mapFaceAniMultiTexName[uiKey]

def AddFaceAniMultiTextureName(self, eClassGenderType, uiFaceType, uiSkinColorType, strFaceTextureName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_TEX(eClassGenderType, uiFaceType, uiSkinColorType)
    if m_mapFaceAniMultiTexName.find( uiKey ) != m_mapFaceAniMultiTexName.end():
        NTL_ASSERTE(0)
        return False

    m_mapFaceAniMultiTexName[uiKey] = strFaceTextureName
    return True

def GetBodyKeyName(self, eClassGenderType, uiColorType, uiAttachSlotType) -> "str":
    uiKey = CREATE_DEF_ITEM_BODY(eClassGenderType, uiColorType, uiAttachSlotType)
    if m_mapParts.find( uiKey ) == m_mapParts.end():
        return None

    return &m_mapParts[uiKey]

def AddBodyKeyName(self, eClassGenderType, uiColorType, uiAttachSlotType, strPartsName) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_BODY(eClassGenderType, uiColorType, uiAttachSlotType)

    if m_mapParts.find( uiKey ) != m_mapParts.end():
        NTL_ASSERTE(0)
        return False

    m_mapParts[uiKey] = strPartsName

    return True


def GetSkinColor(self, eClassGenderType, uiSkinColorType) -> "RwRGBA":
    uiKey = CREATE_DEF_ITEM_SKIN_COLOR(eClassGenderType, uiSkinColorType)
    if m_mapSkinColor.find( uiKey ) == m_mapSkinColor.end():
        return None

    return m_mapSkinColor[uiKey]

def GetSkinTex(self, _KeyColor) -> "RwTexture":
    ARGB = 0xff000000 | _KeyColor

    if m_mapCharSkinTex.find(ARGB) == m_mapCharSkinTex.end():
        return None

    return m_mapCharSkinTex[ARGB]

def AddSkinColor(self, eClassGenderType, uiSkinColorType, byRed, byGreen, byBlue) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_SKIN_COLOR(eClassGenderType, uiSkinColorType)

    if m_mapSkinColor.find( uiKey ) != m_mapSkinColor.end():
        NTL_ASSERTE(0)
        return False

    pColor = NTL_NEW RwRGBA
    pColor.red = byRed
    pColor.green = byGreen
    pColor.blue = byBlue

    m_mapSkinColor[uiKey] = pColor

    # Skin textures
    KeyColor = 0xff000000 | byRed << 16 | byGreen << 8 | byBlue
    ColorExisting = False
    pCurSkinTex: "RwTexture" = None

    if m_mapCharSkinTex.find(KeyColor) == m_mapCharSkinTex.end():
        pCurSkinTex = CNtlPLResourceManager.GetInstance().CreateTexture("SkinTex", 2, 2, 32, rwRASTERFORMAT8888)
        CNtlPLResourceManager.GetInstance().SetColor(pCurSkinTex, DWORD(KeyColor))

        m_mapCharSkinTex[KeyColor] = pCurSkinTex

    return True

def GetHeadColor(self, eClassGenderType, uiHeadColorType) -> "RwRGBA":
    uiKey = CREATE_DEF_ITEM_HEAD_COLOR(eClassGenderType, uiHeadColorType)
    if m_mapHeadColor.find( uiKey ) == m_mapHeadColor.end():
        return None

    return m_mapHeadColor[uiKey]

def AddHeadColor(self, eClassGenderType, uiHeadColorType, byRed, byGreen, byBlue) -> "RwBool":
    uiKey = CREATE_DEF_ITEM_HEAD_COLOR(eClassGenderType, uiHeadColorType)

    if m_mapHeadColor.find( uiKey ) != m_mapHeadColor.end():
        NTL_ASSERTE(0)
        return False

    pColor = NTL_NEW RwRGBA
    pColor.red = byRed
    pColor.green = byGreen
    pColor.blue = byBlue

    m_mapHeadColor[uiKey] = pColor

    return True

def GetScouterAttachInfo(self, eRGCT) -> "SScouterAttachInfo":
    uiKey = RwUInt32(eRGCT)
    if m_mapScouterAttachInfo.find( uiKey ) == m_mapScouterAttachInfo.end():
        return None

    return m_mapScouterAttachInfo[uiKey]

def AddScouterAttachInfo(self, eRGCT, fScaleX, fScaleY, fScaleZ, fRotX, fOffsetX, fOffsetY, fOffsetZ) -> "RwBool":
    uiKey = RwUInt32(eRGCT)
    if m_mapScouterAttachInfo.find( uiKey ) != m_mapScouterAttachInfo.end():
        NTL_ASSERTE(0)
        return False

    pAttachInfo = NTL_NEW SScouterAttachInfo
    pAttachInfo.fScaleX = fScaleX
    pAttachInfo.fScaleY = fScaleY
    pAttachInfo.fScaleZ = fScaleZ

    pAttachInfo.fRotX = fRotX

    pAttachInfo.fOffsetX = fOffsetX
    pAttachInfo.fOffsetY = fOffsetY
    pAttachInfo.fOffsetZ = fOffsetZ

    m_mapScouterAttachInfo[uiKey] = pAttachInfo

    return True

#
# SScouterAttachInfo *CNtlDefaultItemTable::GetScouterAttachInfo(EClassGenderType eClassGenderType)
# {
# RwUInt32 uiKey = eClassGenderType;
# if( m_mapScouterAttachInfo.find( uiKey ) == m_mapScouterAttachInfo.end() )
# return NULL;
#
# return m_mapScouterAttachInfo[uiKey];
# }
#
# RwBool CNtlDefaultItemTable::AddScouterAttachInfo(EClassGenderType eClassGenderType, RwReal fScaleX, RwReal fScaleY, RwReal fScaleZ, RwReal fOffsetX, RwReal fOffsetY, RwReal fOffsetZ)
# {
# RwUInt32 uiKey = eClassGenderType;
# if(m_mapScouterAttachInfo.find( uiKey ) != m_mapScouterAttachInfo.end() )
# {
# NTL_ASSERTE(0);
# return FALSE;
# }
#
# SScouterAttachInfo *pAttachInfo = NTL_NEW SScouterAttachInfo;
# pAttachInfo->fScaleX = fScaleX;
# pAttachInfo->fScaleY = fScaleY;
# pAttachInfo->fScaleZ = fScaleZ;
#
# pAttachInfo->fOffsetX = fOffsetX;
# pAttachInfo->fOffsetY = fOffsetY;
# pAttachInfo->fOffsetZ = fOffsetZ;
#
# m_mapScouterAttachInfo[uiKey] = pAttachInfo;
#
# return TRUE;
# }
void CNtlDefaultItemTable.operator = (CNtlDefaultItemTable& _TmpTbl)
    # need to clone specific part of scripts


def Refresh(self) -> None:
    Destroy()
    Create()

def Create(self) -> None:
    LoadXml()

def Destroy(self) -> None:
    stSkinMapIT = m_mapCharSkinTex.begin()
    endSkinMapIT = m_mapCharSkinTex.end()
    while True:  # was: for(;stSkinMapIT != endSkinMapIT;)  TODO(snake): figure out what this loop does
        pTex = stSkinMapIT.second
        if pTex != None:
            RwTextureDestroy(pTex)
        stSkinMapIT += 1
    m_mapCharSkinTex.clear()

    stSkinColorMapIT = m_mapSkinColor.begin()
    endSkinColorMapIT = m_mapSkinColor.end()
    while True:  # was: for(;stSkinColorMapIT != endSkinColorMapIT;)  TODO(snake): figure out what this loop does
        pColor = stSkinColorMapIT.second
        if pColor != None:
            NTL_DELETE( pColor )
        stSkinColorMapIT += 1
    m_mapSkinColor.clear()

    stHeadColorMapIT = m_mapHeadColor.begin()
    endHeadColorMapIT = m_mapHeadColor.end()
    while True:  # was: for(;stHeadColorMapIT != endHeadColorMapIT;)  TODO(snake): figure out what this loop does
        pColor = stHeadColorMapIT.second
        if pColor != None:
            NTL_DELETE( pColor )
        stHeadColorMapIT += 1

    stScouterAttachInfoMapIT = m_mapScouterAttachInfo.begin()
    endScouterAttachInfoMapIT = m_mapScouterAttachInfo.end()
    while True:  # was: for(;stScouterAttachInfoMapIT != endScouterAttachInfoMapIT;)  TODO(snake): figure out what this loop does
        pAttachInfo = stScouterAttachInfoMapIT.second
        if pAttachInfo != None:
            NTL_DELETE( pAttachInfo )
        stScouterAttachInfoMapIT += 1

    m_mapCharSkinTex.clear()
    m_mapHeadColor.clear()
    m_mapSkinColor.clear()
    m_mapHeadKeyName.clear()
    m_mapHeadBaseTexName.clear()
    m_mapFaceKeyName.clear()
    m_mapFaceBaseTexName.clear()
    m_mapFaceMultiTexName.clear()
    m_mapFaceAniMultiTexName.clear()
    m_mapParts.clear()
    m_mapScouterAttachInfo.clear()
    m_mapSuperSaiyanHeadKeyName.clear()
    m_mapSuperSaiyanFaceMultiTexName.clear()

def LoadXml(self) -> "RwBool":
    xmlDoc: "CNtlXMLDoc" = None

    if not xmlDoc.Create():
        NTL_ASSERTFAIL("xmlDoc.Create Fail\n")
        return False

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pPackBuffer = None
        iPackSize = 0

        GetNtlResourcePackManager().LoadScript(DEF_ITEM_XML_FILE, (void**)&pPackBuffer, iPackSize)
        if pPackBuffer:
            pTempBuffer = NTL_NEW BYTE [iPackSize + 1]
            memcpy(pTempBuffer, pPackBuffer, iPackSize)
            pTempBuffer[iPackSize] = '\0'

            if not xmlDoc.LoadXML(pTempBuffer):
                xmlDoc.Destroy()
                NTL_ARRAY_DELETE(pTempBuffer)
                NTL_ARRAY_DELETE(pPackBuffer)
                return False
            NTL_ARRAY_DELETE(pTempBuffer)
            NTL_ARRAY_DELETE(pPackBuffer)
    else:
        if not xmlDoc.Load(DEF_ITEM_XML_FILE):
            xmlDoc.Destroy()
            return False

    if not LoadXmlData(xmlDoc):
        NTL_ASSERTFAIL("Item/DefaultItemList.xml parse Fail\n")
        return False


    xmlDoc.Destroy()

    return True

def LoadXmlData(self, pDoc) -> "RwBool":
    pItemPropertyNodeList = pDoc.SelectNodeList((char*)"DEFAULT_ITEM_PROPERTY")
    if pItemPropertyNodeList == None:
        NTL_ASSERTFAIL("script/DefaultItemList.xml error")
        return False

    eClassGenderType = CLASS_GENDER_INVALID

    itemPropertyCount = 0
    pItemPropertyNodeList.get_length(itemPropertyCount)
    for i in range(0, itemPropertyCount):
        pItemPropertyNode = None
        pItemPropertyNodeList.get_item(i, pItemPropertyNode)
        if pItemPropertyNode:
            pCharTypeNodeList = None
            pItemPropertyNode.selectNodes(L"CHARACTER_TYPE", pCharTypeNodeList)
            if pCharTypeNodeList == None:

                NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                return False

            if pCharTypeNodeList:
                charTypeCount = 0
                pCharTypeNodeList.get_length(charTypeCount)
                for m in range(0, charTypeCount):
                    pCharTypeNode = None
                    pCharTypeNodeList.get_item(m, pCharTypeNode)
                    if pCharTypeNode:
                        szCharTypeName = [0,]
                        if not pDoc.GetTextWithAttributeName(pCharTypeNode,"TYPE", szCharTypeName, len(szCharTypeName)):
                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                            return False

                        #Character Type
                        if _stricmp(szCharTypeName, "HUMAN_ADULT_MALE") == 0:
                            eClassGenderType = HUMAN_ADULT_MALE
                        elif _stricmp(szCharTypeName, "HUMAN_ADULT_FEMALE") == 0:
                            eClassGenderType = HUMAN_ADULT_FEMALE
                        elif _stricmp(szCharTypeName, "HUMAN_CHILD_MALE") == 0:
                            eClassGenderType = HUMAN_CHILD_MALE
                        elif _stricmp(szCharTypeName, "HUMAN_CHILD_FEMALE") == 0:
                            eClassGenderType = HUMAN_CHILD_FEMALE
                        elif _stricmp(szCharTypeName, "NAMEK_ADULT") == 0:
                            eClassGenderType = NAMEK_ADULT
                        elif _stricmp(szCharTypeName, "NAMEK_CHILD") == 0:
                            eClassGenderType = NAMEK_CHILD
                        elif _stricmp(szCharTypeName, "MAJIN_ADULT_MALE") == 0:
                            eClassGenderType = MAJIN_ADULT_MALE
                        elif _stricmp(szCharTypeName, "MAJIN_ADULT_FEMALE") == 0:
                            eClassGenderType = MAJIN_ADULT_FEMALE
                        elif _stricmp(szCharTypeName, "MAJIN_CHILD_MALE") == 0:
                            eClassGenderType = MAJIN_CHILD_MALE
                        elif _stricmp(szCharTypeName, "MAJIN_CHILD_FEMALE") == 0:
                            eClassGenderType = MAJIN_CHILD_FEMALE
                        else:
                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                            return False

                        pType_NodeList = None
                        pData_NodeList = None
                        typeCount = 0
                        dataCount = 0

                        pCharTypeNode.selectNodes(L"FACE_MESH", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szKeyName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"KEY_NAME", szKeyName, len(szKeyName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddFaceKeyName(eClassGenderType,atoi(szType), szKeyName)

                        pCharTypeNode.selectNodes(L"FACE_BASE_TEXTURE", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szColorType = [0,]
                                        szTexName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("scirpt/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"COLOR_TYPE", szColorType, len(szColorType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TEX_NAME", szTexName, len(szTexName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddFaceBaseTextureName(eClassGenderType, atoi(szType), atoi(szColorType), szTexName)

                        pCharTypeNode.selectNodes(L"FACE_MULTI_TEXTURE", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szColorType = [0,]
                                        szTexName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"COLOR_TYPE", szColorType, len(szColorType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TEX_NAME", szTexName, len(szTexName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddFaceMultiTextureName(eClassGenderType, atoi(szType), atoi(szColorType), szTexName)

                        pCharTypeNode.selectNodes(L"FACE_MULTI_TEXTURE_SUPER_SAIYAN", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szColorType = [0,]
                                        szTexName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"COLOR_TYPE", szColorType, len(szColorType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TEX_NAME", szTexName, len(szTexName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddSuperSaiyanFaceMultiTextureName(eClassGenderType, atoi(szType), atoi(szColorType), szTexName)

                        pCharTypeNode.selectNodes(L"FACE_ANI_MULTI_TEXTURE", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szColorType = [0,]
                                        szTexName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"COLOR_TYPE", szColorType, len(szColorType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TEX_NAME", szTexName, len(szTexName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddFaceAniMultiTextureName(eClassGenderType, atoi(szType), atoi(szColorType), szTexName)

                        pCharTypeNode.selectNodes(L"HEAD_MESH", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szKeyName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"KEY_NAME", szKeyName, len(szKeyName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddHeadKeyName(eClassGenderType, atoi(szType), szKeyName)

                        pCharTypeNode.selectNodes(L"HEAD_MESH_SUPER_SAIYAN", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szKeyName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"KEY_NAME", szKeyName, len(szKeyName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddSuperSaiyanHeadKeyName(eClassGenderType, atoi(szType), szKeyName)

                        pCharTypeNode.selectNodes(L"HEAD_BASE_TEXTURE", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szColorType = [0,]
                                        szTexName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"COLOR_TYPE", szColorType, len(szColorType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TEX_NAME", szTexName, len(szTexName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        AddHeadBaseTextureName(eClassGenderType, atoi(szType), atoi(szColorType), szTexName)


                        pCharTypeNode.selectNodes(L"BODY_MESH", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szEquip = [0,]
                                        szKeyName = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"EQUIP", szEquip, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"KEY_NAME", szKeyName, len(szKeyName)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        if _stricmp("EQUIP_JACKET", szEquip) == 0:
                                            AddBodyKeyName(eClassGenderType, atoi(szType), ITEM_EQUIP_JACKET, szKeyName)
                                        elif _stricmp("EQUIP_PANTS", szEquip) == 0:
                                            AddBodyKeyName(eClassGenderType, atoi(szType),ITEM_EQUIP_PANTS, szKeyName)
                                        elif _stricmp("EQUIP_BOOTS", szEquip) == 0:
                                            AddBodyKeyName(eClassGenderType, atoi(szType),ITEM_EQUIP_BOOTS, szKeyName)
                                        elif _stricmp("EQUIP_TWO_HAND", szEquip) == 0:
                                            AddBodyKeyName(eClassGenderType, atoi(szType),ITEM_EQUIP_TWO_HAND, szKeyName)
                                        else:
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                        pCharTypeNode.selectNodes(L"SKIN_COLOR", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szRedColor = [0,]
                                        szGreenColor = [0,]
                                        szBlueColor = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"RED", szRedColor, len(szRedColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"GREEN", szGreenColor, len(szGreenColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"BLUE", szBlueColor, len(szBlueColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        AddSkinColor(eClassGenderType, atoi(szType), atoi(szRedColor), atoi(szGreenColor), atoi(szBlueColor))

                        pCharTypeNode.selectNodes(L"HEAD_COLOR", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        szRedColor = [0,]
                                        szGreenColor = [0,]
                                        szBlueColor = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"RED", szRedColor, len(szRedColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"GREEN", szGreenColor, len(szGreenColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"BLUE", szBlueColor, len(szBlueColor)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

                                        AddHeadColor(eClassGenderType, atoi(szType), atoi(szRedColor), atoi(szGreenColor), atoi(szBlueColor))

                        pCharTypeNode.selectNodes(L"SCOUTER_TRANSFORM", pType_NodeList)
                        if pType_NodeList:
                            pType_NodeList.get_length(typeCount)
                            for n in range(0, typeCount):
                                pTypeNode = None
                                pType_NodeList.get_item(n, pTypeNode)
                                pTypeNode.selectNodes(L"DATA", pData_NodeList)
                                if pData_NodeList:
                                    pData_NodeList.get_length(dataCount)
                                    for t in range(0, dataCount):
                                        pDataNode = None
                                        pData_NodeList.get_item(t, pDataNode)
                                        szType = [0,]
                                        char szSCL[3][32] = [0,]
                                        szROT = [0,]
                                        char szPOS[3][32] = [0,]

                                        if not pDoc.GetTextWithAttributeName(pDataNode,"TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"CHAR_TYPE", szType, len(szType)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"SCL_X", szSCL[0], len(szSCL[0])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"SCL_Y", szSCL[1], len(szSCL[1])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"SCL_Z", szSCL[2], len(szSCL[2])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"ROT_X", szROT, len(szROT)):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"POS_X", szPOS[0], len(szPOS[0])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"POS_Y", szPOS[1], len(szPOS[1])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False
                                        if not pDoc.GetTextWithAttributeName(pDataNode,"POS_Z", szPOS[2], len(szPOS[2])):
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error")
                                            return False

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
                                            NTL_ASSERTFAIL("script/DefaultItemList.xml error; <SCOUTER_TRANSFORM> node's got some wrong values")
                                            return False

                                        AddScouterAttachInfo( eRGCT, atof(szSCL[0]), atof(szSCL[1]), atof(szSCL[2]), atof(szROT), atof(szPOS[0]), atof(szPOS[1]), atof(szPOS[2]) )
    return True

# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLItem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLItem.cpp` (1626 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLItemUVTimeLine import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from LinkItemTrasformList import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLPalette import *  # noqa: F403 (it is fine)


# 기획쪽 요청으로 도복의 기본 색상을 흰색으로 한다
dDEFAULT_DOGI_COLOR_RED = (255)
dDEFAULT_DOGI_COLOR_GREEN = (255)
dDEFAULT_DOGI_COLOR_BLUE = (255)

p_Owner: "CNtlPLCharacter" = None

const char* g_strTraceBoneName[] =

def new(size) -> "void* CNtlPLItem.operator":
    NTL_FUNCTION("CNtlPLObject::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_ITEM))

def delete(pObj) -> "void CNtlPLItem.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_ITEM, pObj)

def __init__(self):
    m_pResourceClump(None),
m_eInstanceEquipSlotType(ITEM_EQUIP_NONE),
m_pBaseTexture(None),
m_pMultiTexture(None),
m_pOwner(None),
m_pAnimLayer(None),
m_pBaseHierarchy(None),
m_pInstanceAnimTable(None),
m_uiCurAnimKey(0),
m_bAnimUpdate(False),
m_bVisualEffect(True),
m_nGrade(0),
m_bEnableUpgradeEffect(True),
m_pUVMatrix(None),
m_pUVTexture(None),
m_bRunTimeAlpha(False),
m_SimpleMaterial(False),
m_PetrifyMaterial(False)
    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetClassType(PLENTITY_ITEM)
    SetFlags(NTL_PLEFLAG_PICKING | NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOTUPDATE)

    m_sColor.red = 255
    m_sColor.green = 255
    m_sColor.blue = 255
    m_sColor.alpha = 255

    m_sAddColor.red = 0
    m_sAddColor.green = 0
    m_sAddColor.blue = 0
    m_sAddColor.alpha = 255

    m_bEnableTrace = False
    m_bVisualEffect = True
    RwMatrixSetIdentity(m_matWorld)

    m_pEMUVController = None
    m_pDogiEmblemTex = None

    # should be a blue belt if it's not, it's not
    m_DogiBeltClr.red = 255
    m_DogiBeltClr.green = 255
    m_DogiBeltClr.blue = 0
    m_DogiBeltClr.alpha = 255

    # 도복 색상
    m_DogiEditedColor.red = dDEFAULT_DOGI_COLOR_RED
    m_DogiEditedColor.green = dDEFAULT_DOGI_COLOR_GREEN
    m_DogiEditedColor.blue = dDEFAULT_DOGI_COLOR_BLUE
    m_DogiEditedColor.alpha = 255

    m_fnDefRenderCallBack = None

def __del__(self):
    m_pDogiEmblemTex = None

def Create(self, pParam) -> "RwBool":
    if pParam:
        pItemParam = pParam
        m_nGrade = pItemParam.byUpgrade
        #SetSerialID(pItemParam->uiSerialId);

    if not CreateScheduling(pParam):
        return False

    return True

def SetThreadSafeProperty(self, pData) -> "RwBool":
    NTL_ASSERTE(pData)
    if pData == None:
        return False

    m_pProperty = pData

    m_eInstanceEquipSlotType = m_pProperty.GetEquipSlotType()
    m_bEnableTrace = m_pProperty.GetTraceEnableDefault()

    # Update registration is registered dynamically when it is registered in Visual Manager
    #Can not be done. Registration is required here.
    if strlen(m_pProperty.m_eventTrace.strStartBoneName) > 0 and strlen(m_pProperty.m_eventTrace.strEndBoneName) > 0 or m_pProperty.m_vLinkEffect.size() or IsHaveAnimData():
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() ^ NTL_PLEFLAG_NOTUPDATE)

    return True

def CreateScheduling(self, pParam) -> "RwBool":
    NTL_ASSERT(m_pProperty, "CNtlPLItem::CreateScheduling - Property is null.")

    strClumpFileName = m_pProperty.GetMeshPath()
    strClumpFileName += m_pProperty.GetMeshFileName()

    strTexPath = "Texture\\Item\\"
    CNtlPLResourceManager.GetInstance().LoadSchedulingClump( strClumpFileName.c_str(), strTexPath.c_str(), self )

    return True

def CallSchedulingResource(self, pResource) -> None:
    m_pResourceClump = pResource

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    CreateThreadSafe()

def CreateThreadSafe(self) -> "RwBool":
    # In case of Body, Clone Atomic List is kept.
    if g_CheckItemBody(GetResType()):
        Helper_SetClumpAllAtomics(m_pResourceClump.GetClump(), m_vecAtomicList, True)
    else:
        Helper_SetClumpAllAtomics(m_pResourceClump.GetClump(), m_vecAtomicList, False)

    Helper_GetBoneList(m_pResourceClump.GetClump(), m_mapFrame)

    if g_CheckItemWeapon(GetResType()):
        SetPicking(False)

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        RpNtlAtomicSetData(pAtomic, self)
        Helper_SetAtomicAllMaterialSkinInfo(pAtomic)

        if GetEquipSlotType() == ITEM_EQUIP_NONE:
            RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
            RpAtomicSetRenderCallBack(pAtomic, CNtlPLCharacter.RenderCallBack)
            NtlMatExtSetPipeline(pAtomic)

    # Upgrade Effect
    if m_nGrade > ITEM_GRADE_2:
        SetUpgradeEffect(m_nGrade)

    m_sScheduleResInfo.bLoadComplete = True
    AddWorld()

    SetVisible( m_sScheduleResInfo.bVisible )

    #SetEMUV();

    # Link Effect를 설정한다.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)

    # 애니메이션을 설정한다.
    if m_sScheduleResInfo.uiAnimKey > 0:
        SetAnimation(m_sScheduleResInfo.uiAnimKey, 0.0, True)

    GetSceneManager().AddUpdate(self)

    return True

def SetProperty(self, pProperty) -> "RwBool":
    return SetThreadSafeProperty(pProperty)

def AddWorld(self) -> None:
    if g_CheckItemBody( GetResType() ) or m_pResourceClump == None or CNtlPLGlobal.m_pRpWorld == None:
        return

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) == None:
        RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())

def RemoveWorld(self) -> None:
    if g_CheckItemBody( GetResType() ) or m_pResourceClump == None or CNtlPLGlobal.m_pRpWorld == None:
        return

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) != None:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())

def IsExistWorld(self) -> "RwBool":
    if m_pResourceClump == None:
        return False

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) != None:
        return True

    return False

def Destroy(self) -> None:
    RemoveWorld()

    GetSceneManager().RemoveUpdate(self)

    NTL_DELETE(m_pEMUVController)

    if m_pUVMatrix:
        RwMatrixDestroy(m_pUVMatrix)

    # Upgrade Effect Delete
    for each(CNtlInstanceEffect* pUpgradeEffect in m_pUpgradeEffects)
        if not pUpgradeEffect:
            continue

        GetSceneManager().DeleteEntity(pUpgradeEffect)
    m_pUpgradeEffects.clear()

    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if strcmp(pPLAttachAttr.pPLEntity.GetName(), EFFECT_NAME_TRACE) == 0 or strcmp(pPLAttachAttr.pPLEntity.GetName(), EFFECT_NAME_GRADE) == 0:
            pPLAttachAttr.pPLEntity.SetAttachParent(None)
            GetSceneManager().DeleteEntity(pPLAttachAttr.pPLEntity)
            pPLAttachAttr.pPLEntity = None


    for i in range(0, m_vecAtomicList.size()):
        if m_vecAtomicList[i].bClone:
            if not m_sScheduleResInfo.bApplyedEquip and g_CheckItemBody(GetResType()):
                pAtomic = m_vecAtomicList[i].pData
                RpAtomicDestroy(pAtomic)
        NTL_DELETE (m_vecAtomicList[i])
    m_vecAtomicList.clear()

    CNtlPLResourceManager.GetInstance().UnLoadScheduling(self, m_pResourceClump )
    m_pResourceClump = None

    if m_pBaseTexture:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pBaseTexture)
        m_pBaseTexture = None

    if m_pMultiTexture:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pMultiTexture)
        m_pMultiTexture = None

    if m_ToonData.pToonPaint:
        RpToonPaintDestroy(m_ToonData.pToonPaint)
    if m_ToonData.pToonInk:
        RpToonInkDestroy(m_ToonData.pToonInk)

    if m_ToonData.pTexture:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_ToonData.pTexture)

    if m_pInstanceAnimTable:
        m_pInstanceAnimTable.Destroy()
        NTL_DELETE(m_pInstanceAnimTable)

    if m_pAnimLayer:
        m_pAnimLayer.Destroy()
        NTL_DELETE(m_pAnimLayer)

def SetBaseTexture(self, pTexture) -> None:
    if m_pBaseTexture != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pBaseTexture)

    m_pBaseTexture = pTexture
    RwTextureAddRef(m_pBaseTexture)

def SetMultiTexture(self, pTexture) -> None:
    if m_pMultiTexture != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pMultiTexture)

    m_pMultiTexture = pTexture
    RwTextureAddRef(m_pMultiTexture)

def SetMatrix(self, matWorld) -> None:
    m_matWorld = matWorld

    if m_pResourceClump == None or m_pResourceClump.GetClump() == None:
        return

    pFrame = RpClumpGetFrame( m_pResourceClump.GetClump() )
    RwMatrixCopy( RwFrameGetMatrix( pFrame ), matWorld )
    RwFrameUpdateObjects(pFrame)

    CNtlPLAttach.SetMatrix(matWorld)

def SetPosition(self, pPos) -> None:
    *RwMatrixGetPos(m_matWorld) = *pPos

    if m_pResourceClump == None or m_pResourceClump.GetClump() == None:
        return

    pFrame = RpClumpGetFrame( m_pResourceClump.GetClump() )
    RwFrameTranslate(pFrame, pPos, rwCOMBINEREPLACE )

    CNtlPLAttach.SetPosition(pPos)

def SetChangeEquip(self, pOwner, bApplyAttach) -> None:
    m_pOwner = pOwner
    p_Owner = pOwner

    m_sScheduleResInfo.bEquip = True
    m_sScheduleResInfo.bAttach = bApplyAttach

    if m_pOwner.GetCharScheduleResInfo().bLoadComplete:
        SetApplyEquipData()

def GetMeshFilePrefixName(self, _MeshFileName) -> "RwBool":
    if m_pProperty:
        _MeshFileName = m_pProperty.GetMeshFileName()
        SequenceIdx = _MeshFileName.find_first_of('_')
        SequenceIdx = _MeshFileName.find_first_of('_', SequenceIdx + 1)

        _MeshFileName.erase(_MeshFileName.begin() + SequenceIdx, _MeshFileName.end())

        return True

    return False

def SetApplyEquipData(self) -> None:
    if not m_sScheduleResInfo.bLoadComplete or m_sScheduleResInfo.bApplyedEquip or not m_pOwner:
        return
    p_Owner = m_pOwner
    if m_sScheduleResInfo.bEquip:
        if m_sScheduleResInfo.bAttach:
            pOwnerClump = m_pOwner.GetClump()
            NTL_ASSERT(pOwnerClump, "pOwnerClump Failed")

            #Body is added to World in Clump of Owner.
            if g_CheckItemBody(GetResType()):
                bOwnerAddWorld = m_pOwner.IsExistWorld()
                m_pOwner.RemoveWorld()

                for i in range(0, m_vecAtomicList.size()):
                    pAtomic = m_vecAtomicList[i].pData
                    NTL_ASSERT(pAtomic, "pAtomic Failed")

                    pFrame = m_vecAtomicList[i].pFrame
                    NTL_ASSERT(pFrame, "pFrame Failed")

                    chBoneName = Helper_BoneName(pFrame)
                    NTL_ASSERT(chBoneName, "chBoneName Failed")

                    pNewFrame = m_pOwner.GetBoneByName(chBoneName)
                    NTL_ASSERT(pNewFrame, "pNewFrame Failed " << chBoneName)

                    RpAtomicSetFrame(pAtomic, pNewFrame)
                    RpSkinAtomicSetHAnimHierarchy(pAtomic, m_pOwner.GetBaseHierarchy())
                    RpClumpAddAtomic(pOwnerClump, pAtomic)

                    SetApplyEquipDataOwner(pAtomic, m_pOwner)

                if bOwnerAddWorld:
                    m_pOwner.AddWorld()
            else:
                bOwnerAddWorld = m_pOwner.IsExistWorld()
                RemoveWorld()

                PivotName = [0,]
                Ready2LinkBone = True

                if GetEquipSlotType() == ITEM_EQUIP_HEAD:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_MASK_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_TWO_HAND:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_TWO_HAND_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_L_HAND:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_L_HAND_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_R_HAND:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_R_HAND_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_R_EYE:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_R_EYE_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_BACK:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_BACK_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_MASK:
                    strcpy_s(PivotName, 64, ITEM_EQUIP_MASK_NAME)
                elif GetEquipSlotType() == ITEM_EQUIP_USER_MOVE1:
                    Ready2LinkBone = False

                    m_pOwner.AttachBoneOffsetPosRootRotateY(self, ITEM_EQUIP_USER_MOVE1_NAME, m_pProperty.GetAttachOffset())
                else:
                    Ready2LinkBone = False

                if Ready2LinkBone:
                    pInfo = m_pOwner.GetCharScheduleResInfo()

                    MeshFileName: "string" = None
                    if GetMeshFilePrefixName(MeshFileName):
                        pGet = CLinkItemTrasformList.GetInstance().Get(MeshFileName, CNtlDefaultItemTable.GetCharType(pInfo.uiClass, pInfo.uiGender, pInfo.bIsAdult))
                        if pGet:
                            TmpSPLAttachAttr: "SPLAttachAttr" = None
                            CNtlMath.MathRwV3dAssign(TmpSPLAttachAttr.vScale, pGet._SCL[0], pGet._SCL[1], pGet._SCL[2])
                            CNtlMath.MathRwV3dAssign(TmpSPLAttachAttr.vRot, pGet._ROT[0], pGet._ROT[1], pGet._ROT[2])
                            CNtlMath.MathRwV3dAssign(TmpSPLAttachAttr.vOffsetPos, pGet._POS[0], pGet._POS[1], pGet._POS[2])

                            m_pOwner.AttachBone(self, PivotName, TmpSPLAttachAttr)
                        else:
                            m_pOwner.AttachBone(self, PivotName)
                    else:
                        m_pOwner.AttachBone(self, PivotName)

                if bOwnerAddWorld:
                    AddWorld()

                for i in range(0, m_vecAtomicList.size()):
                    pAtomic = m_vecAtomicList[i].pData
                    SetApplyEquipDataOwner(pAtomic, m_pOwner)
        else:
            bOwnerAddWorld = m_pOwner.IsExistWorld()
            RemoveWorld()
            for i in range(0, m_vecAtomicList.size()):
                pAtomic = m_vecAtomicList[i].pData
                SetApplyEquipDataOwner(pAtomic, m_pOwner)
            if bOwnerAddWorld:
                AddWorld()
        m_sScheduleResInfo.bApplyedEquip = True

def SetRemoveEquip(self) -> None:
    if not m_sScheduleResInfo.bLoadComplete or not m_sScheduleResInfo.bApplyedEquip:
        return

    if m_sScheduleResInfo.bAttach:
        if g_CheckItemBody(GetResType()):
            bOwnerAddWorld = m_pOwner.IsExistWorld()

            pOwnerClump = m_pOwner.GetClump()

            if pOwnerClump != None:
                m_pOwner.RemoveWorld()

            if m_sScheduleResInfo.bApplyedEquip:
                for i in range(0, m_vecAtomicList.size()):
                    pAtomic = m_vecAtomicList[i].pData
                    NTL_ASSERTE(pAtomic)
                    RpClumpRemoveAtomic(pOwnerClump, pAtomic)
                    RpAtomicSetFrame(pAtomic, m_vecAtomicList[i].pFrame)
                    RpSkinAtomicSetHAnimHierarchy(pAtomic, None)

            if bOwnerAddWorld:
                m_pOwner.AddWorld()
        else:
            RemoveWorld()

            if m_sScheduleResInfo.bApplyedEquip:
                m_pOwner.Detach(self)
    else:
        RemoveWorld()

    m_sScheduleResInfo.bApplyedEquip = False
    m_pOwner = None



def SetApplyEquipDataOwner(self, pAtomic, pOwner) -> None:
    SetSerialID(pOwner.GetSerialID())


    # Apparel color
    if ITEM_EQUIP_JACKET == m_eInstanceEquipSlotType:
        byColorIndex = Logic_GetDogiColorIndex( pOwner.GetSerialID() )

        if INVALID_BYTE == byColorIndex:
            m_DogiEditedColor.red = dDEFAULT_DOGI_COLOR_RED
            m_DogiEditedColor.green = dDEFAULT_DOGI_COLOR_GREEN
            m_DogiEditedColor.blue = dDEFAULT_DOGI_COLOR_BLUE
            m_DogiEditedColor.alpha = 255
        else:
            colorREF = GetNtlPLPalette().GetColor( PALETTETYPE_DOGI, byColorIndex )

            m_DogiEditedColor.red = GetRValue(colorREF)
            m_DogiEditedColor.green = GetGValue(colorREF)
            m_DogiEditedColor.blue = GetBValue(colorREF)
            m_DogiEditedColor.alpha = 255


    pToonData = pOwner.GetToonData()
    if pToonData.pToonInk == None or pToonData.pToonPaint == None:
        return

    if m_ToonData.pToonInk != None:
        RpToonInkDestroy(m_ToonData.pToonInk)
        m_ToonData.pToonInk = None

    if m_ToonData.pToonPaint != None:
        RpToonPaintDestroy(m_ToonData.pToonPaint)
        m_ToonData.pToonPaint = None

    m_ToonData.pToonInk = pToonData.pToonInk
    RpToonInkAddRef(m_ToonData.pToonInk)

    m_ToonData.pToonPaint = pToonData.pToonPaint
    RpToonPaintAddRef(m_ToonData.pToonPaint)

    #//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    # void	_rpToonAtomicChainAtomicRenderCallback(RpAtomic *atomic) CB is twisted here.
    # There are times when each atom in a dff that holds multiple atoms comes in differently.
    # For example, defaultrender or ToonAtomRender. By the way, m_fnDefRenderCallBack
    # If the current PLItem has 3 atoms, the first CB is stored in m_fnDefRenderCallBack
    # The following children are forced to put this m_fnDefRenderCallBack _rpToonAtomicChainAtomicRenderCallback
    # Here cb is twisted. Elder Nemek in the chair of the item, child not in the chair, above the chair and chair
    # Pool (blending) corresponds to this. When multiple atoms of dff are loaded into memory, the order is not always constant.
    # I have seen it. Also, the current chair mesh is exporting something wrong. All of the basic cbs' information is NULL.
    # It seems to be a problem. Sung Bong must help. I am worried.
    # prevents repeated calls due to dead call.
    #//////////////////////////////////////////////////////////////////////////////////////////////////////////////////
    #  	if(m_fnDefRenderCallBack == NULL)
    #  	{
    #  		m_fnDefRenderCallBack = RpAtomicGetRenderCallBack(pAtomic);
    #  	}
    #  	else
    #  	{
    #  		RpAtomicSetRenderCallBack(pAtomic, m_fnDefRenderCallBack);
    #  	}

    #///////////////////////////////////////////////////////////////////////////////////////////////////////////////////

    # I will change it as follows.
    #RpAtomicSetRenderCallBack(pAtomic, RpAtomicGetRenderCallBack(pAtomic));
    RpAtomicSetRenderCallBack(pAtomic, AtomicDefaultRenderCallBack)

    # Toon설정
    Helper_SetToonAtomic(pAtomic, m_ToonData)

    # RenderCallBack 설정
    #if(RpAtomicGetRenderCallBack(pAtomic) != CNtlPLCharacter::RenderCallBack)
    if True:  # scoped block (python does not have those, so here is an if)
        RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
        RpAtomicSetRenderCallBack(pAtomic, CNtlPLCharacter.RenderCallBack)

    # Cz : Character Atomic List
    if pOwner:
        pOwner.UpdateCharacterAtomicList()

def SetVisible(self, bVisible) -> None:
    m_sScheduleResInfo.bVisible = bVisible
    if not GetItemScheduleResInfo().bLoadComplete:
        return

    CNtlPLAttach.SetVisible(bVisible)

    if not bVisible:
        #m_bAnimUpdate = FALSE;
        m_bVisualEffect = False
    else:
        m_bAnimUpdate = True
        m_bVisualEffect = True

def GetBoneMatrix(self, pszBoneName) -> "RwMatrix":
    pFrame = GetBoneByName(pszBoneName)
    if pFrame != None:
        return &pFrame.ltm

    return None

def GetBoneByName(self, pszBoneName) -> "RwFrame":
    if m_mapFrame.find( pszBoneName ) == m_mapFrame.end():
        return None

    pFrame = None

    if g_CheckItemBody( GetResType() ) and m_pOwner:
        pFrame = m_pOwner.GetBoneByName( pszBoneName )
    else:
        pFrame = m_mapFrame[pszBoneName]

    return pFrame

def SetApplyRunTimeAlpha(self) -> None:
    if m_sColor.alpha >= 255 and GetWeightAlpha() >= 1.:
        if not m_bRunTimeAlpha:
            return

        m_bRunTimeAlpha = False
    else:
        if m_bRunTimeAlpha:
            return

        m_bRunTimeAlpha = True

    for i in range(0, m_vecAtomicList.size()):
        uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)

        if m_bRunTimeAlpha:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)
        else:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag &(~NTL_RUNTIME_ALPHA))

def SetAlpha(self, byValue) -> None:
    m_sColor.alpha = byValue

    SetApplyRunTimeAlpha()

def SetWeightAlpha(self, fWeightValue) -> None:
    CNtlPLAttach.SetWeightAlpha( fWeightValue )

    SetApplyRunTimeAlpha()

def SetColor(self, byRed, byGreen, byBlue) -> None:
    m_sColor.red = byRed
    m_sColor.green = byGreen
    m_sColor.blue = byBlue

def SetAddColor(self, byRed, byGreen, byBlue) -> None:
    m_sAddColor.red = byRed
    m_sAddColor.green = byGreen
    m_sAddColor.blue = byBlue

def IsColorMaterial(chMatName) -> "RwBool":
    chBuffer = [None] * 64  # was RwChar[64]
    strcpy_s(chBuffer, 64, chMatName)
    for i in range(0, 64):
        if chBuffer[i] == '_':
            chBuffer[i] = 0
            break

    if _stricmp(chBuffer, "Skin") == 0:
        return True

    return False

def GetToonData(self) -> "SToonData":
    return &m_ToonData

def RenderToTexture(self) -> "RwBool":
    if m_pResourceClump == None or m_pResourceClump.GetClump() == None:
        return False

    while True:  # was: for(unsigned int i = 0; i < m_vecAtomicList.size(); i++)  TODO(snake): figure out what this loop does
        pAtomic = m_vecAtomicList[i].pData

        uiRenderFlags = RpNtlAtomicGetFlag(pAtomic)

        if uiRenderFlags & NTL_ALPHATEST:
            BeginNtlAotmicAlphaTestState()
        if uiRenderFlags & NTL_TWOSIDE:
            BeginNtlAtomicTwoSideState()

        if uiRenderFlags & NTL_ALPHA:
            UpdateAlphaState(True)

        pAtomic.renderCallBack(pAtomic)

        if uiRenderFlags & NTL_ALPHA:
            UpdateAlphaState(False)

        if uiRenderFlags & NTL_TWOSIDE:
            EndNtlAtomicTwoSideState()
        if uiRenderFlags & NTL_ALPHATEST:
            EndNtlAtomicAlphaTestState()

    return True

def GetFrame(self) -> "RwFrame":
    if m_pResourceClump == None:
        return None

    pFrame = RpClumpGetFrame( m_pResourceClump.GetClump() )

    return pFrame

def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect":
    if not pEventLinkEffect:
        return False

    return m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)

def DetachLinkEffect(self, pLinkEffect) -> "RwBool":
    if not pLinkEffect:
        return False

    return m_LinkEffectInstance.DetachLinkEffect(self, pLinkEffect)

def SetEMUVController(self, _Activation) -> "VOID":
    if _Activation:
        if m_pEMUVController:
            Helper_SetClumpAllAtomicsEMUV(m_pResourceClump.GetClump(), m_pEMUVController.GetEnvTex(), m_pEMUVController.GetTexMat(), m_pEMUVController.GetActivation())
    else:
        Helper_ResetClumpAllAtomicsEMUV(m_pResourceClump.GetClump())

def Update(self, fElapsed) -> "RwBool":
    if IsVisible():
        CNtlPLAttach.Update(fElapsed)

    if m_bAnimUpdate:
        if m_pAnimLayer:
            m_pAnimLayer.Update(fElapsed)
            RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

    if m_pEMUVController:
        m_pEMUVController.Update(fElapsed)

    return True

def Render(self) -> "RwBool":
    return True

#
# 궤적 이펙트를 생성한다.
# \param pEventTrace 궤적 이펙트를 설정한 이벤트 객체의 포인터.
# NULL이면 Item Property에 설정된 궤적 이벤트 설정값을 사용한다.
# return 생성 성공 유무
def ActiveTraceEffect(self, pEventTrace) -> "RwBool":
    # 테스트
    m_bEnableTrace = True

    if not m_bEnableTrace or not pEventTrace:
        return False

    for i in range(0, 2):
        pFrame = GetBoneByName(g_strTraceBoneName[i * 2])
        if not pFrame:
            continue

        pTraceSystem = NTL_NEW CNtlInstanceTraceSystem()

        if pEventTrace.eTraceKind == SEventTrace.ITEM_TRACE:
            m_pProperty.m_eventTrace.fTime = pEventTrace.fTime
            m_pProperty.m_eventTrace.fLifeTime = pEventTrace.fLifeTime
            m_pProperty.m_eventTrace.fEdgeLifeTime = pEventTrace.fEdgeLifeTime

            # 무기의 Bone을 설정한다.
            strcpy_s(m_pProperty.m_eventTrace.strStartBoneName, MAX_DEFAULT_NAME, g_strTraceBoneName[i * 2])
            strcpy_s(m_pProperty.m_eventTrace.strEndBoneName, MAX_DEFAULT_NAME, g_strTraceBoneName[i * 2 + 1])

            pTraceSystem.Create(m_pProperty.m_eventTrace, self)
        elif pEventTrace.eTraceKind == SEventTrace.EVENT_TRACE:
            # 무기의 Bone을 설정한다.
            strcpy_s(pEventTrace.strStartBoneName, MAX_DEFAULT_NAME, g_strTraceBoneName[i * 2])
            strcpy_s(pEventTrace.strEndBoneName, MAX_DEFAULT_NAME, g_strTraceBoneName[i * 2 + 1])

            pTraceSystem.Create(pEventTrace, self)

        pTraceEffect = NTL_NEW CNtlInstanceEffect()
        pTraceEffect.SetName(EFFECT_NAME_TRACE)
        pTraceEffect.SetFlags(NTL_PLEFLAG_NOT_PROPERTY_USED)
        pTraceEffect.AddComponentSystem(pTraceSystem)
        GetSceneManager().AddPLEntity(pTraceEffect)
        Attach(pTraceEffect)

    return True

def CreateAnimData(self, uiAnimKey) -> "RwBool":
    # Item은 Animation이 적용되지 않은것이 많기 때문에, 필요한 경우에만 Animation 관련 데이터들을 생성한다.

    NTL_FUNCTION(__FUNCTION__)
    if not m_pResourceClump:
        NTL_RETURN(False)

    # Instance Anim Table 생성
    m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
    m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())
    pInstanceAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pInstanceAnimData:
        m_pInstanceAnimTable.Destroy()
        NTL_DELETE(m_pInstanceAnimTable)
        NTL_RETURN(False)

    # Hierarchy 설정
    m_pBaseHierarchy = Helper_GetHierarchyClump( m_pResourceClump.GetClump() )
    if not m_pBaseHierarchy:
        NTL_RETURN(False)

    Helper_SetHierarchyClumpSkin( m_pResourceClump.GetClump() , m_pBaseHierarchy)
    RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, pInstanceAnimData.pResource.GetAnimation())

    RpHAnimHierarchySetFlags( m_pBaseHierarchy, (RpHAnimHierarchyGetFlags(m_pBaseHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))

    RpHAnimHierarchyAttach(m_pBaseHierarchy)
    RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

    m_pAnimLayer = NTL_NEW CNtlAnimLayer()
    if not m_pAnimLayer.Create(m_pBaseHierarchy):
        NTL_RETURN(False)

    m_pAnimLayer.SetCallBack(self, CNtlPLItem.CallBackBaseAnim)

    NTL_RETURN(True)

def SetAnimation(self, uiAnimKey, fStartTime=0.0*/, bLoop=True*/) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not IsSchedulingLoadingComplete():
        m_sScheduleResInfo.uiAnimKey = uiAnimKey

    if not m_pAnimLayer:
        if not CreateAnimData(uiAnimKey):
            NTL_RETURN(False)
    m_uiCurAnimKey = uiAnimKey
    pInstanceAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pInstanceAnimData:
        NTL_RETURN(False)
    m_bAnimUpdate = True

    NTL_RETURN(m_pAnimLayer.SetAnimation(pInstanceAnimData))

def CallBackBaseAnim(self, pEventData) -> "int":
    pEventAnim = pEventData

    match pEventAnim.eEventID:
        case EVENT_ANIM_END:
            pAnimEnd = pEventData

            if pAnimEnd.uiAnimKey == ITEM_ATTACK:
                SetAnimation(ITEM_IDLE)
        break

    return True

def GetBaseDurationAnimTime(self) -> "RwReal":
    if not m_pAnimLayer:
        return 0.0

    return m_pAnimLayer.GetDurationAnimTime()

def AttachVisualEffect(self, pInstanceEffect, pEventVisualEffect) -> "RwBool":
    if not pInstanceEffect or not pEventVisualEffect:
        return False

    m_bVisualEffect = True

    pInstanceEffect.SetSerialID(GetSerialID())

    # Item의 Visual Effect는 무조건 Item의 Bone에 붙는다.
    return AttachBone(pInstanceEffect, pEventVisualEffect.chBoneName)

def SetEMUV(self) -> "VOID":
    #if(GetResType() != ITEM_RES_EQUIP_BODY)
    #{
    #	return;
    #}

    #if(GetEquipSlotType() == ITEM_EQUIP_TWO_HAND)
    #{
    #	return;
    #}

    #if(!Helper_IsArmorType(m_pResourceClump->GetClump()))
    #{
    #	return;
    #}

    CNtlPLItemEMUVController.SetActiveController(m_pEMUVController, m_nGrade)

def SetUpgradeEffect(self, eGrade) -> "RwBool":
    #if(m_nGrade == eGrade)
    #    return TRUE;

    m_nGrade = eGrade

    SetEMUV()

    if not m_pProperty:
        return False

    # Erase existing effects.
    if not m_pUpgradeEffects.empty():
        for each(CNtlInstanceEffect* pEffect in m_pUpgradeEffects)
            if pEffect:
                pEffect.Finish()
        m_pUpgradeEffects.clear()

    # 1,2 Upgrades do not display effects.
    if eGrade < ITEM_GRADE_3:
        return True

    pGradeEffect = None

    match m_pProperty.GetEquipSlotType():
        case ITEM_EQUIP_JACKET:
            if p_Owner.GetCharScheduleResInfo().uiRace == 0:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03", "Bip01 Spine2")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04", "Bip01 Spine2")
        if p_Owner.GetCharScheduleResInfo().uiRace == 1:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_AM_G03_NMY", "Bip01 Spine2")
            if eGrade == 14 or eGrade == 15:
                SetEffect(eGrade, "GME_ITM_AM_G04_NMY", "Bip01 Spine2")
        if p_Owner.GetCharScheduleResInfo().uiRace == 2:
            if p_Owner.GetCharScheduleResInfo().uiGender == 1:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03", "Bip01 Spine2")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04", "Bip01 Spine2")
            else:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_MAJ", "Bip01 Spine2")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_MAJ", "Bip01 Spine2")
        break
        case ITEM_EQUIP_PANTS:
            if p_Owner.GetCharScheduleResInfo().uiRace == 0:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_Pants", "Bip01 R Calf", "Bip01 L Calf")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_Pants", "Bip01 R Calf", "Bip01 L Calf")
        if p_Owner.GetCharScheduleResInfo().uiRace == 1:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_AM_G03_NMY_Pants", "Bip01 R Calf", "Bip01 L Calf")
            if eGrade == 14 or eGrade == 15:
                SetEffect(eGrade, "GME_ITM_AM_G04_NMY_Pants", "Bip01 R Calf", "Bip01 L Calf")
        if p_Owner.GetCharScheduleResInfo().uiRace == 2:
            if p_Owner.GetCharScheduleResInfo().uiGender == 1:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_Pants", "Bip01 R Calf", "Bip01 L Calf")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_Pants", "Bip01 R Calf", "Bip01 L Calf")
            else:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_MAJ", "Bip01 Pelvis")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_MAJ", "Bip01 Pelvis")
        break
        case ITEM_EQUIP_BOOTS:
            if p_Owner.GetCharScheduleResInfo().uiRace == 0:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_Shoes", "Bip01 R Calf", "Bip01 L Foot")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_Shoes", "Bip01 R Calf", "Bip01 L Foot")
        if p_Owner.GetCharScheduleResInfo().uiRace == 1:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_AM_G03_NMY_Shoes", "Bip01 R Calf", "Bip01 L Foot")
            if eGrade == 14 or eGrade == 15:
                SetEffect(eGrade, "GME_ITM_AM_G04_NMY_Shoes", "Bip01 R Calf", "Bip01 L Foot")
        if p_Owner.GetCharScheduleResInfo().uiRace == 2:
            if p_Owner.GetCharScheduleResInfo().uiGender == 1:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_Shoes", "Bip01 R Calf", "Bip01 L Foot")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_Shoes", "Bip01 R Calf", "Bip01 L Foot")
            else:
                if eGrade > 10 or eGrade < 14:
                    SetEffect(eGrade, "GME_ITM_AM_G03_MAJ_Shoes", "Bip01 Pelvis")
                if eGrade == 14 or eGrade == 15:
                    SetEffect(eGrade, "GME_ITM_AM_G04_MAJ_Shoes", "Bip01 Pelvis")
        break
        case ITEM_EQUIP_TWO_HAND:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_WP_G05")
        if eGrade == 14:
            SetEffect(eGrade, "GME_ITM_WP_G07")
        if eGrade == 15:
            SetEffect(eGrade, "GME_ITM_WP_G08")
        if p_Owner.GetCharScheduleResInfo().uiRace == 2 and p_Owner.GetCharScheduleResInfo().uiGender == 0:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_WP_G05_02")
            if eGrade == 14:
                SetEffect(eGrade, "GME_ITM_WP_G07_02")
            if eGrade == 15:
                SetEffect(eGrade, "GME_ITM_WP_G08_02")
        break
        case ITEM_EQUIP_R_HAND:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_WP_G05_02")
        if eGrade == 14:
            SetEffect(eGrade, "GME_ITM_WP_G07_02")
        if eGrade == 15:
            SetEffect(eGrade, "GME_ITM_WP_G08_02")
        break
        case ITEM_EQUIP_BACK:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_WP_G05_02")
        if eGrade == 14:
            SetEffect(eGrade, "GME_ITM_WP_G07_02")
        if eGrade == 15:
            SetEffect(eGrade, "GME_ITM_WP_G08_02")
        break
        case ITEM_EQUIP_USER_MOVE1:
            if eGrade > 10 or eGrade < 14:
                SetEffect(eGrade, "GME_ITM_WP_G05_03")
        if eGrade == 14:
            SetEffect(eGrade, "GME_ITM_WP_G07_03")
        if eGrade == 15:
            SetEffect(eGrade, "GME_ITM_WP_G08_03")
        break

    #// creates upgrade effects for each
    match eGrade:
        case ITEM_GRADE_11:
            pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pProperty.GetUpgradeEffectProperty().szEffect[11])
        break
        case ITEM_GRADE_12:
            pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pProperty.GetUpgradeEffectProperty().szEffect[12])
        break
        case ITEM_GRADE_13:
            pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pProperty.GetUpgradeEffectProperty().szEffect[13])
        break
        case ITEM_GRADE_14:
            pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pProperty.GetUpgradeEffectProperty().szEffect[14])
        break
        case ITEM_GRADE_15:
            pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pProperty.GetUpgradeEffectProperty().szEffect[15])
        break

    if not pGradeEffect:
        return True

    if pGradeEffect.IsAutoDelete():
        # #ifdef MODEL_TOOL  (preprocessor? i barely know her)
        .MessageBox(None, "[Error] Grade Effect Must Loop Effect", "", MB_OK)
        # #endif

        NTL_ASSERTFAIL("Grade Effect Must Loop Effect - " << pGradeEffect.GetName())
        return False

    # First bone
    if strlen(m_pProperty.GetUpgradeEffectProperty().szBone1) > 0:
        sAttachAttr: "SPLAttachAttr" = None
        sAttachAttr.vOffsetPos = m_pProperty.GetUpgradeEffectProperty().vOffset1
        AttachBone(pGradeEffect, m_pProperty.GetUpgradeEffectProperty().szBone1, sAttachAttr)
        m_pUpgradeEffects.push_back(pGradeEffect)
        pGradeEffect.SetVisible(m_bEnableUpgradeEffect)

    # If the second bone is set, add an Effect.
    if strlen(m_pProperty.GetUpgradeEffectProperty().szBone2) > 0:
        pGradeEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pGradeEffect.GetName())

        sAttachAttr2: "SPLAttachAttr" = None
        sAttachAttr2.vOffsetPos = m_pProperty.GetUpgradeEffectProperty().vOffset2
        AttachBone(pGradeEffect, m_pProperty.GetUpgradeEffectProperty().szBone2, sAttachAttr2)
        m_pUpgradeEffects.push_back(pGradeEffect)
        pGradeEffect.SetVisible(m_bEnableUpgradeEffect)

    return True

def SetEffect(self, eGrade, effect, bone1, bone2) -> None:
    strcpy(m_pProperty.GetUpgradeEffectProperty().szEffect[eGrade], effect)

    if bone1 != None:
        strcpy(m_pProperty.GetUpgradeEffectProperty().szBone1, bone1)
    if bone2 != None:
        strcpy(m_pProperty.GetUpgradeEffectProperty().szBone2, bone2)

def SetEnableUpgradeEffect(self, bEnable) -> None:
    if m_bEnableUpgradeEffect == bEnable:
        return

    m_bEnableUpgradeEffect = bEnable

    for each(CNtlInstanceEffect* pEffect in m_pUpgradeEffects)
        if pEffect:
            pEffect.SetVisible(bEnable)

def AttachDogiEmblem(self, _pTexture) -> "RwBool":
    NTL_ASSERTE(_pTexture != None)

    # Current mesh should be DOGI if it's not, nothing will happen
    m_pDogiEmblemTex = _pTexture

    return True

def DetachDogiEmblem(self) -> "RwBool":
    m_pDogiEmblemTex = None

    return True

def SetDogiBeltColor(self, _BeltRGBA) -> "RwBool":
    m_DogiBeltClr.red = _BeltRGBA.red
    m_DogiBeltClr.green = _BeltRGBA.green
    m_DogiBeltClr.blue = _BeltRGBA.blue

    return True

def SetDogiEditedColor(self, _DogiEditedColor) -> "VOID":
    m_DogiEditedColor.red = _DogiEditedColor.red
    m_DogiEditedColor.green = _DogiEditedColor.green
    m_DogiEditedColor.blue = _DogiEditedColor.blue
    m_DogiEditedColor.alpha = 255

def CreatePetrifyMaterial(self) -> None:
    if m_PetrifyMaterial:
        for i in range(0, m_vecAtomicList.size()):
            pGeom = RpAtomicGetGeometry(m_vecAtomicList[i].pData)
            if pGeom:
                nMatCount = RpGeometryGetNumMaterials(pGeom)

                for m in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, m)
                    if pMaterial:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_PETRIFY)

def RestorePetrifyMaterial(self) -> None:
    # careful for material sharing, must be reset
    for i in range(0, m_vecAtomicList.size()):
        pGeom = RpAtomicGetGeometry(m_vecAtomicList[i].pData)
        if pGeom:
            nMatCount = RpGeometryGetNumMaterials(pGeom)

            for m in range(0, nMatCount):
                pMaterial = RpGeometryGetMaterial(pGeom, m)
                if pMaterial:
                    RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_PETRIFY)

def CreateSimpleMaterial(self) -> None:
    if m_SimpleMaterial:
        for i in range(0, m_vecAtomicList.size()):
            pGeom = RpAtomicGetGeometry(m_vecAtomicList[i].pData)
            if pGeom:
                nMatCount = RpGeometryGetNumMaterials(pGeom)

                for m in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, m)
                    if pMaterial:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_SIMPLEMATERIAL)

def RestoreSimpleMaterial(self) -> None:
    if m_SimpleMaterial:
        for i in range(0, m_vecAtomicList.size()):
            pGeom = RpAtomicGetGeometry(m_vecAtomicList[i].pData)
            if pGeom:
                nMatCount = RpGeometryGetNumMaterials(pGeom)

                for m in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, m)
                    if pMaterial:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_SIMPLEMATERIAL)

    m_SimpleMaterial = False

def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID":
    for i in range(0, m_vecAtomicList.size()):
        if _Visibility:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, RpNtlAtomicGetFlag(m_vecAtomicList[i].pData) & ~NTL_TOON_EDGE_OFF)
        else:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, RpNtlAtomicGetFlag(m_vecAtomicList[i].pData) | NTL_TOON_EDGE_OFF)

def IsHaveAnimData(self) -> "RwBool":
    if m_pProperty and m_pProperty.GetAnimTable().GetTypeAnimMap().size():
        return True

    return False

# #ifdef dNTL_WORLD_CULLING_NEW
def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
    if m_pOwner:
        return m_pOwner.CullingTest(pRwCamera, uiRenderFrame)
    return CNtlPLEntity.CullingTest(pRwCamera, uiRenderFrame)
# #endif

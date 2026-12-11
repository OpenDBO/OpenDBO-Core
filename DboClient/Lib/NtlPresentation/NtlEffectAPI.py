# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectAPI.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectAPI.cpp` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlEffectSystemFreeList.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlEffectAPI import *  # noqa: F403 (it is fine)

#------------------------------------------------------------------
#	FuncName	: SetAnimation
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetChildFrameHierarchy(frame, data) -> "RwFrame":
    hierarchy = *data
    hierarchy = RpHAnimFrameGetHierarchy(frame)
    if hierarchy == None:
        RwFrameForAllChildren(frame, GetChildFrameHierarchy, data)
        return frame
    *data = hierarchy
    return None

def GetHierarchy(clump) -> "RpHAnimHierarchy":
    hierarchy = None
    RwFrameForAllChildren(RpClumpGetFrame(clump), GetChildFrameHierarchy, (void *)&hierarchy)
    return hierarchy


def SetHierarchyForSkinAtomic(atomic, data) -> "RpAtomic":
    RpSkinAtomicSetHAnimHierarchy(atomic, data)
    return atomic

def API_GetSkinHierarchy(atomic, data) -> "RpAtomic":
    *data = RpSkinAtomicGetHAnimHierarchy(atomic)
    return None

#------------------------------------------------------------------
#	FuncName	: API_SetAnimation();
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def API_SetAnimation(pClump, pAnimation) -> None:
    # Hierarchy
    hierarchy = GetHierarchy(pClump)
    RpClumpForAllAtomics(pClump, SetHierarchyForSkinAtomic, hierarchy)
    RpHAnimHierarchySetCurrentAnim(hierarchy, pAnimation)


#------------------------------------------------------------------
#	FuncName	: API_MeshColorUpdate();
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EffectGeometryColorUpdate(pMaterial, data) -> "RpMaterial":
    RpMaterialSetColor(pMaterial,data)
    return pMaterial

def API_MeshColorUpdate(pAtomic, __RWUNUSED__) -> "RpAtomic":
    pGeometry = RpAtomicGetGeometry(pAtomic)
    if pGeometry:
        uFlags = RpGeometryGetFlags(pGeometry)
        uFlags |= rpGEOMETRYMODULATEMATERIALCOLOR
        RpGeometrySetFlags(pGeometry, uFlags)
        RpGeometryForAllMaterials(pGeometry, EffectGeometryColorUpdate, data)

    return pAtomic

@dataclass  # was a struct
class MaterialCBAndData:
    self.cb: "RpMaterialCallBack" = None
    self.data: "void" = None

def AtomicForAllMaterials(atomic, data) -> "RpAtomic":
    cbAndData = data

    RpGeometryForAllMaterials( RpAtomicGetGeometry(atomic), cbAndData.cb, cbAndData.data)

    return atomic

def ClumpForAllMaterials(clump, data) -> "RpClump":
    RpClumpForAllAtomics(clump, AtomicForAllMaterials, data)

    return clump

def AddAnimatedMaterialToList(material, data) -> "RpMaterial":
    list = data
    if RpMaterialUVAnimExists(material):
        current = rwSListGetBegin(list)

        # No duplicates
        while current != rwSListGetEnd(list):
            if material==*current:
                # Don't add, and that's OK
                return material
            current += 1

        # Add it
        *rwSListGetNewEntry(list, rwID_NAOBJECT)=material



    return material
#------------------------------------------------------------------
#	FuncName	: API_AddAnimatedMaterialsList();
#	Desc		: UVAnim이 적용된 Material을 찾아서 리스트에 담는다.
#	Parameter	:
#	Return		: UVAnim이 적용도니 Material들의 List
#------------------------------------------------------------------
def API_AddAnimatedMaterialsList(pList, pClump) -> "RwSList":
    cbAndData = [ AddAnimatedMaterialToList, None ]
    cbAndData.data = pList

    ClumpForAllMaterials(pClump, cbAndData)

    return pList

#------------------------------------------------------------------
#	FuncName	: API_MaterialsInterpolatorsAddAnimTime();
#	Desc		: UVAnim을 업데이트한다. (시간을 더한다)
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def API_MaterialsInterpolatorsAddAnimTime(animatedMaterials, deltaTime) -> None:
    material = rwSListGetBegin(animatedMaterials)
    while material!=rwSListGetEnd(animatedMaterials):
        RpMaterialUVAnimAddAnimTime(*material, deltaTime)
        material += 1

#
# UVAnim을 업데이트 한다. (현재 시간을 적용한다)
# \param animatedMaterials 업데이트할 Material List
# \param fTime 적용한 Time
def API_MaterialsInterpolatorsSetCurrentTime(animatedMaterials, fTime) -> None:
    material = rwSListGetBegin(animatedMaterials)
    while material != rwSListGetEnd(animatedMaterials):
        RpMaterialUVAnimSetCurrentTime(*material, fTime)
        material += 1


#------------------------------------------------------------------
#	FuncName	: API_MaterialsAnimApply();
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def API_MaterialsAnimApply(animatedMaterials) -> None:
    material = rwSListGetBegin(animatedMaterials)
    while material!=rwSListGetEnd(animatedMaterials):
        RpMaterialUVAnimApplyUpdate(*material)
        material += 1

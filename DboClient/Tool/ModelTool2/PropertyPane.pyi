# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/PropertyPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/PropertyPane.h` (606 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from PropertyGridItems import *  # noqa: F403 (it is fine)
from MTObject import *  # noqa: F403 (it is fine)
from MTItem import *  # noqa: F403 (it is fine)

MAX_ALPHA_ATOMIC = 32

# CPropertyPane form view

class CPropertyPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    #/ 현재 수정중인 모드
    class EPropertyMode(IntEnum):
        PROPERTY_MODE_NONE = auto()
        PROPERTY_MODE_CHARACTER = auto()
        PROPERTY_MODE_OBJECT = auto()
        PROPERTY_MODE_ITEM = auto()
        PROPERTY_MODE_ANIM_EVENT = auto()
        PROPERTY_MODE_ANIMATION = auto()

    #/ 프로퍼티 컨트롤에 포함된 아이템들의 ID
    class EItemID(IntEnum):
        # Character 설정 관련
        ID_CHAR_FACE_CAMERA_POS = auto()
        ID_CHAR_FACE_CAMERA_HEIGHT = auto()
        ID_CHAR_INIT_WALK_SPEED = auto()
        ID_CHAR_INIT_RUN_SPEED = auto()
        ID_CHAR_APPLY_TANGENT = auto()
        ID_CHAR_ALPHA_DIST = auto()

        # Animation 프로퍼티
        ID_ANIM_CULL_CULLTEST = auto()

        # Hit Event
        ID_HIT_TIME = auto()
        ID_HIT_POWER_EFFECT = auto()
        ID_HIT_TARGET_BRHAVIOR = auto()
        ID_HIT_KB2PUSH = auto()
        ID_HIT_HAND_TYPE = auto()
        ID_HIT_PROJECTILE_TYPE = auto()
        ID_HIT_PROJECTILE_SHOT = auto()
        ID_HIT_BONE_NAME = auto()
        ID_HIT_SUBWEAPON_BONE_FLAG = auto()
        ID_HIT_PROJECTILE_NAME = auto()
        ID_HIT_PROJECTILE_SPEED = auto()
        ID_HIT_TARGET_ATTACH = auto()
        ID_HIT_TARGET_EFFECT_NAME = auto()
        ID_HIT_TARGET_EFFECT_TYPE = auto()
        ID_HIT_SUB_TARGET_EFFECT = auto()
        ID_HIT_TARGET_SOUND_NAME = auto()
        ID_HIT_SOUND_TYPE = auto()
        ID_HIT_SOUND_ECHO = auto()
        ID_HIT_TARGET_HEIGHT = auto()
        ID_HIT_WORD_EFFECT = auto()
        ID_HIT_CAMERA_SHAKE = auto()
        ID_HIT_SHAKE_FACTOR = auto()
        ID_HIT_SHAKE_MAX_HEIGHT = auto()
        ID_HIT_HOIDAN_OFFSET = auto()
        ID_HIT_HOIDAN_START_WAIT_TIME = auto()
        ID_HIT_HOIDAN_SPEED = auto()
        ID_HIT_HISSDIAN_DIRECTION = auto()
        ID_HIT_HISSIDAN_APPLY_ANGLE = auto()
        ID_HIT_MULTI_HISSIDAN_COUNT = auto()
        ID_HIT_MULTI_HISSIDAN_INDEX = auto()
        ID_HIT_MULTI_HISSIDAN_DIR = auto()

        # Visual Effect Event
        ID_VE_TIME = auto()
        ID_VE_NAME = auto()
        ID_VE_BONE_TYPE = auto()
        ID_VE_BONE_NAME = auto()
        ID_VE_SUB_WEAPON_BONE_NAME = auto()
        ID_VE_ATTACH = auto()
        ID_VE_ATTACH_BONE = auto()
        ID_VE_OFFSET_POS = auto()
        ID_VE_OFFSET_ROT = auto()
        ID_VE_APPLY_SCALE = auto()
        ID_VE_PROJECTILE_TYPE = auto()

        # Sound Event
        ID_SE_TIME = auto()
        ID_SE_SOUND_NAME1 = auto()
        ID_SE_SOUND_NAME2 = auto()
        ID_SE_SOUND_NAME3 = auto()
        ID_SE_SOUND_NAME4 = auto()
        ID_SE_SOUND_TYPE = auto()
        ID_SE_SOUND_LOOP = auto()
        ID_SE_SOUND_VOLUME = auto()
        ID_SE_SOUND_DIST = auto()
        ID_SE_SOUND_DECAY_DIST = auto()
        ID_SE_SOUND_PITCH_MIN = auto()
        ID_SE_SOUND_PITCH_MAX = auto()

        # Foot Step Event
        ID_FS_TIME = auto()
        ID_FS_TYPE = auto()
        ID_FS_MOB_TYPE = auto()

        # Link Effect Event
        ID_LE_BONE_NAME = auto()
        ID_LE_ATTACH_BONE = auto()
        ID_LE_OFFSET_POS = auto()
        ID_LE_OFFSET_ROT = auto()

        # Weight TIme Event
        ID_ST_TIME = auto()
        ID_ST_LIFE_TIME = auto()
        ID_ST_WEIGHT = auto()

        # Trace Effect Event
        ID_TE_TIME = auto()
        ID_TE_LIFE_TIME = auto()
        ID_TE_EDGE_LIFE_TIME = auto()
        ID_TE_SRC_BLEND = auto()
        ID_TE_DEST_BLEND = auto()
        ID_TE_ATTACH_TYPE = auto()
        ID_TE_TRACE_KIND = auto()
        ID_TE_START_BONE_NAME = auto()
        ID_TE_END_BONE_NAME = auto()
        ID_TE_TEXTURE_NAME = auto()
        ID_TE_START_BONE_OFFSET = auto()
        ID_TE_END_BONE_OFFSET = auto()
        ID_TE_FRAME_SKIP_COUNT = auto()
        ID_TE_SPLINE_POINT_COUNT = auto()
        ID_TE_MAX_EDGE_COUNT = auto()
        ID_TE_MAX_LENGTH = auto()
        ID_TE_START_COLOR = auto()
        ID_TE_START_ALPHA = auto()
        ID_TE_END_COLOR = auto()
        ID_TE_END_ALPHA = auto()

        # Sub Weapon Effect Event
        ID_SW_TIME = auto()
        ID_SW_ACTIVE = auto()

        # Post Effect Event
        ID_PE_TIME = auto()
        ID_PE_NAME = auto()
        ID_PE_TARGET = auto()
        ID_PE_OFFSET = auto()
        ID_PE_CENTER_FIX = auto()
        ID_PE_TARGET_HEIGHT = auto()
        ID_PE_PC_BONE = auto()

        # Summon Pet Event
        ID_SUE_TIME = auto()

        # TMQ Event
        ID_TMQ_TIME = auto()
        ID_TMQ_TYPE = auto()

        # Alpha Fade Event
        ID_ALPHA_TIME = auto()
        ID_ALPHA_START = auto()
        ID_ALPHA_DEST = auto()
        ID_ALPHA_FADE_TIME = auto()
        ID_ALPHA_LIFE_TIME = auto()
        ID_ALPHA_TYPE = auto()
        ID_ALPHA_ATOMIC = auto()

        # Explosion Event
        ID_EXPLOSION_TIME = auto()
        ID_EXPLOSION_TYPE = auto()

        # Object Properties
        ID_OBJ_SHADOW = ID_ALPHA_ATOMIC + MAX_ALPHA_ATOMIC
        ID_OBJ_BBOX = auto()
        ID_OBJ_PICKING = auto()
        ID_OBJ_CULLDIST = auto()
        ID_OBJ_UVANIM = auto()
        ID_OBJ_UVANIM_SPEED = auto()
        ID_OBJ_ANIM = auto()
        ID_OBJ_COLLISION = auto()
        ID_OBJ_COLLISON_MESH = auto()
        ID_OBJ_TYPE = auto()
        ID_OBJ_APPLY_PVS = auto()
        ID_OBJ_SORT_BY_POS = auto()
        ID_OBJ_FORCE_PICKING = auto()
        ID_OBJ_PE_NAVI_PRESS = auto()
        ID_OBJ_CULLTEST_ALL_ATOMIC = auto()

        # Item Properties
        ID_ITEM_NAME = auto()
        ID_ITEM_MESH_PATH = auto()
        ID_ITEM_MESH_NAME = auto()
        ID_ITEM_ATTACH_TYPE = auto()
        ID_ITEM_ATTACH_SLOT = auto()
        ID_ITEM_ATTACH_OFFSET = auto()
        ID_ITEM_TRACE_ENABLE = auto()
        ID_ITEM_APPLY_EMBLEM = auto()

        # Upgrade Properties
        ID_UPGRADE_BONE1 = auto()
        ID_UPGRADE_BONE2 = auto()
        ID_UPGRADE_EFFECT1 = auto()
        ID_UPGRADE_EFFECT2 = auto()
        ID_UPGRADE_OFFSET1 = auto()
        ID_UPGRADE_OFFSET2 = auto()

        # Direct Event
        ID_DIRECT_TIME = auto()
        ID_DIRECT_TYPE = auto()

        # Color Change Event
        ID_COLCHANGE_TIME = auto()
        ID_COLCHANGE_TYPE = auto()
        ID_COLCHANGE_EDGE = auto()
        ID_COLCHANGE_BODY = auto()
        ID_COLCHANGE_ADD = auto()

        # 본 늘리는 이벤트
        ID_STRETCH_TIME = auto()
        ID_STRETCH_TYPE = auto()
        ID_STRETCH_BONE1_NAME = auto()
        ID_STRETCH_BONE2_NAME = auto()
        ID_STRETCH_BONE_SPEED = auto()
        ID_STRETCH_BONE_WIDTH = auto()
        ID_STRETCH_BONE_ACCEL = auto()
        ID_STRETCH_SCALE_NAME = auto()
        ID_STRETCH_SCALE_SIZE = auto()
        ID_STRETCH_AXIS_BONE = auto()
        ID_STRETCH_TARGET_EFFECT = auto()

        # 트리거 이벤트
        ID_TRIGGER_TIME = auto()

        # 스킬 캔슬 이벤트
        ID_SC_TIME = auto()

    # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum8086(IntEnum):
        IDD = IDD_PROPERTYPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CPropertyPane":
        return m_pInstance

    def SetCharacter(self, pCharacter) -> None: ...  #/< 프로퍼티 데이터를 수정할 캐릭터를 설정한다.
    def SetEvent(self, pEventAnim, pClump=None, bRefresh=False) -> None: ...  #/< 프로퍼티의 데이터를 세팅한다.
    def SetObject(self, pObject) -> None: ...  #/< 오브젝트 프로퍼티를 세팅한다.
    def SetAnimation(self, pTypeAnimData) -> None: ...  #/< 애니메이션 데이터를 세팅한다.
    def SetItem(self, pItem) -> None: ...  #/< Item Property를 세팅한다.
    def SetAttackType(self, eAttackType) -> None: ...  #/< Attack Type을 설정한다.
    def Update(self) -> None: ...  #/< 데이터 내용을 업데이트한다.

    # protected:  (we are all consenting adults here)
    def SetBoneList(self) -> None: ...  #/< Bone 데이터를 업데이트한다.
    def SetAtomicList(self, pEventAlpah) -> None: ...  #/< Atomic List를 업데이트한다.
    def SetEffectTypeList(self) -> None: ...  #/< Effect Type 리스트 항목을 세팅한다.
    def SetEffectNameList(self) -> None: ...  #/< Effect Name을 가져와서 세팅한다.
    def SetProjectileType(self) -> None: ...  #/< Projectile Type에 따라 UI를 변경한다.

    def HideAllCategory(self) -> None: ...  #/< 모든 카테고리를 숨긴다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CPropertyPane" = None

    self.m_ePropertyMode: "EPropertyMode" = None

    self.m_pClump: "RpClump" = None
    self.m_pEventAnim: "SEventAnim" = None
    self.m_pObject: "CMTObject" = None
    self.m_pItem: "CMTItem" = None
    self.m_pCharacter: "CMTCharacter" = None  #/< 프로퍼티의 데이터를 설정한 Character
    self.m_pAnimData: "STypeAnimData" = None

    # protected:  (we are all consenting adults here)
    self.m_property: "CPropertyGrid" = None
    self.m_pCatHitEvent: "CPropertyGridItem" = None
    self.m_pCatVisualEffectEvent: "CPropertyGridItem" = None
    self.m_pCatVisualSoundEvent: "CPropertyGridItem" = None
    self.m_pCatFootStepEvent: "CPropertyGridItem" = None
    self.m_pCatLinkEffectEvent: "CPropertyGridItem" = None
    self.m_pCatSlowTimeEvent: "CPropertyGridItem" = None
    self.m_pCatTraceEvent: "CPropertyGridItem" = None
    self.m_pCatSubWeaponEvent: "CPropertyGridItem" = None
    self.m_pCatPostEffectEvent: "CPropertyGridItem" = None
    self.m_pCatSummonPetEvent: "CPropertyGridItem" = None
    self.m_pCatObjectProperty: "CPropertyGridItem" = None
    self.m_pCatItemProperty: "CPropertyGridItem" = None
    self.m_pCatCharacterProperty: "CPropertyGridItem" = None
    self.m_pCatUpgradeProperty: "CPropertyGridItem" = None
    self.m_pCatTMQEvent: "CPropertyGridItem" = None
    self.m_pCatAlphaEvent: "CPropertyGridItem" = None
    self.m_pCatExplosionEvent: "CPropertyGridItem" = None
    self.m_pCatObjSoundProperty: "CPropertyGridItem" = None
    self.m_pCatDirectEvent: "CPropertyGridItem" = None
    self.m_pCatColorChangeEvent: "CPropertyGridItem" = None
    self.m_pCatStretchEvent: "CPropertyGridItem" = None
    self.m_pCatTriggerEvent: "CPropertyGridItem" = None
    self.m_pCatSkillCancelEvent: "CPropertyGridItem" = None
    self.m_pCatAnimation: "CPropertyGridItem" = None

    # Character
    self.m_pCharFaceCameraPos: "CCustomItemOffset" = None
    self.m_pCharFaceCameraLookAt: "CCustomItemOffset" = None
    self.m_pCharInitWalkSpeed: "CCustomItemSpinDouble" = None
    self.m_pCharInitRunSpeed: "CCustomItemSpinDouble" = None
    self.m_pCharApplyTangent: "CPropertyGridItemBool" = None
    self.m_pCharAlphaDistance: "CCustomItemSpinDouble" = None

    # Animation
    self.m_pAnimCullTestAllAtomic: "CPropertyGridItemBool" = None

    # Hit Event
    self.m_pItemTime: "CCustomItemSpinDouble" = None
    self.m_pItemPowerEffect: "CPropertyGridItemBool" = None
    self.m_pItemTargetBehavior: "CPropertyGridItemEnum" = None
    self.m_pItemKB2Push: "CPropertyGridItemBool" = None
    self.m_pItemHandType: "CPropertyGridItemEnum" = None
    self.m_pItemProjectileType: "CPropertyGridItemEnum" = None
    self.m_pItemProjectileShot: "CPropertyGridItemEnum" = None
    self.m_pItemBoneName: "CPropertyGridItem" = None
    self.m_pItemSubWeaponBoneFlag: "CPropertyGridItemFlags" = None
    self.m_pItemProjectileName: "CPropertyGridItem" = None
    self.m_pItemProjSpeed: "CCustomItemSpinDouble" = None
    self.m_pItemTargetAttach: "CPropertyGridItemBool" = None
    self.m_pItemTargetEffectName: "CPropertyGridItem" = None
    self.m_pItemTargetEffectType: "CPropertyGridItemEnum" = None
    self.m_pItemSubTargetEffect: "CPropertyGridItem" = None
    self.m_pItemTargetHeight: "CCustomItemSpinDouble" = None
    self.m_pItemTargetSoundName: "CCustomItemFileBox" = None
    self.m_pItemSoundType: "CPropertyGridItemEnum" = None
    self.m_pItemHitSoundEcho: "CPropertyGridItemBool" = None
    self.m_pItemWordEffect: "CPropertyGridItem" = None
    self.m_pItemCameraShake: "CPropertyGridItemBool" = None
    self.m_pItemShakeFactor: "CCustomItemSpinDouble" = None
    self.m_pItemShakeMaxHeight: "CCustomItemSpinDouble" = None
    self.m_pHitHissidanApplyAngle: "CPropertyGridItemBool" = None
    self.m_pHitHissidianDirection: "CCustomItemOffset" = None
    self.m_pHitHosidanOffset: "CCustomItemOffset" = None
    self.m_pHitHosidanWaitTime: "CCustomItemSpinDouble" = None
    self.m_pHitHosidanSpeed: "CCustomItemSpinDouble" = None
    self.m_pHitMultiHissidanCount: "CPropertyGridItemNumber" = None
    self.m_pHitMultiHissidanIndex: "CPropertyGridItemEnum" = None
    self.m_pHitMultiHissidanDir: "CCustomItemOffset" = None

    # Visual Effect Event
    self.m_pVETime: "CCustomItemSpinDouble" = None
    self.m_pVEName: "CPropertyGridItem" = None
    self.m_pVEAttach: "CPropertyGridItemBool" = None
    self.m_pVEAttachType: "CPropertyGridItemEnum" = None
    self.m_pVEProjectileType: "CPropertyGridItemBool" = None
    self.m_pVEBoneType: "CPropertyGridItemEnum" = None
    self.m_pVEBoneName: "CPropertyGridItem" = None
    self.m_pVEWeaponBoneName: "CPropertyGridItem" = None
    self.m_pVEOffsetPos: "CCustomItemOffset" = None
    self.m_pVEApplyScale: "CPropertyGridItemBool" = None

    # Visual Sound Event
    self.m_pSETime: "CCustomItemSpinDouble" = None
    self.m_pSESoundName1: "CCustomItemFileBox" = None
    self.m_pSESoundName2: "CCustomItemFileBox" = None
    self.m_pSESoundName3: "CCustomItemFileBox" = None
    self.m_pSESoundName4: "CCustomItemFileBox" = None
    self.m_pSESoundType: "CPropertyGridItemEnum" = None
    self.m_pSESoundLoop: "CPropertyGridItemBool" = None
    self.m_pSESoundVolume: "CCustomItemSpin" = None
    self.m_pSESoundDist: "CCustomItemSpin" = None
    self.m_pSESoundDecayDist: "CCustomItemSpin" = None
    self.m_pSESoundPitchMin: "CCustomItemSpinDouble" = None
    self.m_pSESoundPitchMax: "CCustomItemSpinDouble" = None

    # Foot Step Event
    self.m_pFSTime: "CCustomItemSpinDouble" = None
    self.m_pFSType: "CPropertyGridItemEnum" = None
    self.m_pFSMobType: "CPropertyGridItemEnum" = None

    # Link  Event
    self.m_pLEName: "CPropertyGridItem" = None
    self.m_pLEAttachBone: "CPropertyGridItemBool" = None
    self.m_pLEBoneName: "CPropertyGridItem" = None
    self.m_pLEOffsetPos: "CCustomItemOffset" = None
    self.m_pLEOffsetRot: "CCustomItemOffset" = None

    # Weight TIme Event
    self.m_pSTTime: "CCustomItemSpinDouble" = None
    self.m_pSTLifeTime: "CCustomItemSpinDouble" = None
    self.m_pSTWeight: "CCustomItemSpinDouble" = None

    # Trace Event
    self.m_pTEStartTime: "CCustomItemSpinDouble" = None
    self.m_pTELifeTime: "CCustomItemSpinDouble" = None
    self.m_pTEEdgeLifeTime: "CCustomItemSpinDouble" = None
    self.m_pTEAttachType: "CPropertyGridItemEnum" = None
    self.m_pTETraceKind: "CPropertyGridItemEnum" = None
    self.m_pTEStartBoneName: "CPropertyGridItem" = None
    self.m_pTEEndBoneName: "CPropertyGridItem" = None
    self.m_pTETexture: "CCustomItemFileBox" = None
    self.m_pTEStartBoneOffset: "CCustomItemOffset" = None
    self.m_pTEEndBoneoffset: "CCustomItemOffset" = None
    self.m_pTEEdgeGap: "CCustomItemSpinDouble" = None
    self.m_pTESplinePointCount: "CCustomItemSpin" = None
    self.m_pTEMaxEdgeCount: "CPropertyGridItemNumber" = None
    self.m_pTEMaxLength: "CCustomItemSpinDouble" = None
    self.m_pTESrcBlend: "CPropertyGridItemEnum" = None
    self.m_pTEDestBlend: "CPropertyGridItemEnum" = None
    self.m_pTEStartColor: "CPropertyGridItemColor" = None
    self.m_pTEStartAlpha: "CPropertyGridItemNumber" = None
    self.m_pTEEndColor: "CPropertyGridItemColor" = None
    self.m_pTEEndAlpha: "CPropertyGridItemNumber" = None

    # SubWeapon Event
    self.m_pSWTime: "CCustomItemSpinDouble" = None
    self.m_pSWActive: "CPropertyGridItemEnum" = None

    # PostEffect Event
    self.m_pPETime: "CCustomItemSpinDouble" = None
    self.m_pPEEffectName: "CPropertyGridItem" = None
    self.m_pPETarget: "CPropertyGridItemEnum" = None
    self.m_pPEOffset: "CCustomItemOffset" = None
    self.m_pPECenterFix: "CPropertyGridItemBool" = None
    self.m_pPETargetHeight: "CCustomItemSpinDouble" = None
    self.m_pPEPCBoneName: "CPropertyGridItem" = None

    # Summon Event
    self.m_pSUETime: "CCustomItemSpinDouble" = None

    # TMQ Event
    self.m_pTMQTime: "CCustomItemSpinDouble" = None
    self.m_pTMQType: "CPropertyGridItemEnum" = None

    # Alpha Event
    self.m_pAlphaTime: "CCustomItemSpinDouble" = None
    self.m_pAlphaStart: "CPropertyGridItemNumber" = None
    self.m_pAlphaDest: "CPropertyGridItemNumber" = None
    self.m_pAlphaFadeTime: "CCustomItemSpinDouble" = None
    self.m_pAlphaLifeTime: "CCustomItemSpinDouble" = None
    self.m_pAlphaType: "CPropertyGridItemEnum" = None
    self.m_pAlphaAtomic = [None] * MAX_ALPHA_ATOMIC  # was CPropertyGridItemBool[MAX_ALPHA_ATOMIC]

    # Explosion Event
    self.m_pExplosionTime: "CCustomItemSpinDouble" = None
    self.m_pExplosionType: "CPropertyGridItemEnum" = None

    # Object Properties
    self.m_pObjClumpName: "CPropertyGridItem" = None
    self.m_pObjName: "CPropertyGridItem" = None
    self.m_pObjShadow: "CPropertyGridItemBool" = None
    self.m_pObjCullDist: "CCustomItemSpinDouble" = None
    self.m_pObjBBox: "CCustomItemOffset" = None
    self.m_pObjUVAnim: "CCustomItemFileBox" = None
    self.m_pObjUVAnimSpeed: "CCustomItemSpinDouble" = None
    self.m_pObjAnim: "CCustomItemFileBox" = None
    self.m_pObjCollision: "CPropertyGridItemBool" = None
    self.m_pObjCollisonMesh: "CCustomItemFileBox" = None
    self.m_pObjType: "CPropertyGridItemEnum" = None
    self.m_pObjApplyPVS: "CPropertyGridItemBool" = None
    self.m_pObjSortByPos: "CPropertyGridItemBool" = None
    self.m_pObjForcePicking: "CPropertyGridItemBool" = None
    self.m_pObjPENaviPress: "CPropertyGridItemBool" = None
    self.m_pObjCullTestAllAtomic: "CPropertyGridItemBool" = None
    self.m_pObjSoundName: "CCustomItemFileBox" = None
    self.m_pObjSoundVolume: "CCustomItemSpin" = None
    self.m_pObjSoundDist: "CCustomItemSpin" = None
    self.m_pObjSoundDecayDist: "CCustomItemSpin" = None
    self.m_pObjSoundPicth: "CCustomItemSpinDouble" = None


    # Item Properties
    self.m_pItemName: "CPropertyGridItem" = None
    self.m_pItemMeshPath: "CPropertyGridItem" = None
    self.m_pItemMeshName: "CPropertyGridItem" = None
    self.m_pItemAttachType: "CPropertyGridItemEnum" = None
    self.m_pItemAttachSlot: "CPropertyGridItemEnum" = None
    self.m_pItemAttachOffset: "CCustomItemOffset" = None
    self.m_pItemTraceEnable: "CPropertyGridItemBool" = None
    self.m_pItemApplyEmblem: "CPropertyGridItemBool" = None

    # Upgrade Properties
    self.m_pUpgradeBone1: "CPropertyGridItem" = None
    self.m_pUpgradeBone2: "CPropertyGridItem" = None
    self.m_pUpgradeEffect1: "CPropertyGridItem" = None
    self.m_pUpgradeEffect2: "CPropertyGridItem" = None
    self.m_pUpgradeOffset1: "CCustomItemOffset" = None
    self.m_pUpgradeOffset2: "CCustomItemOffset" = None

    # Direct Event
    self.m_pDirectEventTime: "CCustomItemSpinDouble" = None
    self.m_pDirectEventType: "CPropertyGridItemEnum" = None

    # Color Change Event
    self.m_pColChangeEventTime: "CCustomItemSpinDouble" = None
    self.m_pColChangeEventType: "CPropertyGridItemEnum" = None
    self.m_pColChangeEventEdge: "CPropertyGridItemColor" = None
    self.m_pColChangeEventBody: "CPropertyGridItemColor" = None
    self.m_pColChangeEventAdd: "CPropertyGridItemColor" = None

    # Bone Stretch Event
    self.m_pStretchEventTime: "CCustomItemSpinDouble" = None
    self.m_pStretchEventType: "CPropertyGridItemEnum" = None
    self.m_pStretchBoneName = [None] * 2  # was CPropertyGridItem[2]
    self.m_pStretchSpeed: "CCustomItemSpinDouble" = None
    self.m_pStretchWidth: "CCustomItemSpinDouble" = None
    self.m_pStretchAccel: "CCustomItemSpinDouble" = None
    self.m_pStretchScaleName: "CPropertyGridItem" = None
    self.m_pStretchScaleSize: "CCustomItemSpinDouble" = None
    self.m_pStretchAxisBoneName: "CPropertyGridItem" = None
    self.m_pStretchTargetEffect: "CPropertyGridItem" = None

    # Trigger Event
    self.m_pTriggerEventTime: "CCustomItemSpinDouble" = None

    # Skill Cancel Event
    self.m_pSCTime: "CCustomItemSpinDouble" = None

    # protected:  (we are all consenting adults here)

    def OnUpdateMultiHissidanIndex(self, pAnimHit) -> None: ...

    # Link Effect Event
    def OnLEBoneName(self) -> None: ...
    def OnLEAttachBone(self) -> None: ...
    def OnLEOffsetPos(self) -> None: ...
    def OnLEOffsetRot(self) -> None: ...

    # Weight Time Event
    def OnSTTIme(self) -> None: ...
    def OnSTLifeTime(self) -> None: ...
    def OnSTWeight(self) -> None: ...

    # Character Properties
    def OnCharFaceCameraPos(self) -> None: ...
    def OnCharFaceCameraHeight(self) -> None: ...

    def SetObjectProperties(self, pObject, nID) -> None: ...  #/< 오브젝트의 프로퍼티를 설정한다.
    def SetItemProperties(self, pProperty, nID) -> None: ...  #/< 아이템 프로퍼티를 설정한다.
    def SetCharacterProperties(self, pProperty, nID) -> None: ...  #/< 캐릭터 프로퍼티를 설정한다.
    def SetAnimationProperties(self, pAnimData, nID) -> None: ...  #/< 애니메이션 프로퍼티를 설정한다.

    def ApplyHitEventProperties(self, pAnimHit) -> None: ...
    def SetHitEventProperties(self, pAnimHit, nID) -> None: ...

    def ApplyTraceEventProperties(self, pEventTrace) -> None: ...  #/< Trace Event에 설정된 내용으로 업데이트한다.
    def SetTraceEventProperties(self, pEventTrace, nID) -> None: ...  #/< Trace Event의 프로퍼티를 설정한다.

    def ApplyVisualEffectEventProperties(self, pEventVisualEffect) -> None: ...  #/< Visual Effect Event에 설정된 내용으로 업데이트한다.
    def SetVisualEffectEventProperties(self, pEventVisualEffect, nID) -> None: ...  #/< Visual Effect Event의 프로퍼티를 설정한다

    def ApplySubWeaponEventProperties(self, pEventSubWeapon) -> None: ...  #/< SubWeapon Evnet에 설정된 내용으로 업데이트한다.
    def SetSubWeaponProperties(self, pEventSubWeapon, nID) -> None: ...  #/< SubWeapon Event의 프로퍼티를 설정한다.

    def ApplyPostEffectEventProperties(self, pEventPostEffect) -> None: ...  #/< PostEffect Event에 설정된 내용으로 업데이트한다.
    def SetPostEffectEventProperties(self, pEventPostEffect, nID) -> None: ...  #/< PostEffect Event의 프로퍼티를 설정한다.

    def ApplySummonPetEventProperties(self, pEventSummonPet) -> None: ...  #/< SummonPet Event에 설정된 내용으로 업데이트 한다.
    def SetSummonPetEventProperties(self, pEventSummonPet, nID) -> None: ...  #/< SummonPet Event의 프로퍼티를 설정한다.

    def ApplyTMQEventProperties(self, pEventTMQ) -> None: ...  #/< TMQ Event에 설정된 내용으로 컨트롤들의 값을 업데이트한다.
    def SetTMQEventProperties(self, pEventTMQ, nID) -> None: ...  #/< TMQ Event의 프로퍼티를 설정한다.

    def ApplyAlphaEventProperties(self, pEventAlpha) -> None: ...  #/< Alpha Evnet에 설정된 내용으로 컨트롤들의 값을 업데이트한다.
    def SetAlphaEventProperties(self, pEventAlpha, nID) -> None: ...  #/< Alpha Event의 프로퍼티를 설정한다.

    def ApplyFootStepEventProperties(self, pEventFootStep) -> None: ...  #/< 풋스텝(발자국) 이벤트에 설정된 내용으로 값을 업데이트한다.
    def SetFootStepEventProperties(self, pEventFootStep, nID) -> None: ...  #/< 풋스텝의 프로퍼티를 설정한다.

    def ApplyExplosionEventProperties(self, pEventExplosion) -> None: ...  #/< 폭발 이벤트에 설정된 내용으로 값을 업데이트한다.
    def SetExplosionEventProperties(self, pEventExplosion, nID) -> None: ...  #/< 폭발 이벤트의 프로퍼티를 설정한다.

    def ApplyUpgradeEffectProperties(self, pUpgradeEffectProperty) -> None: ...  #/< 아이템 업그레이드 이펙트 프로퍼티에 설정된 내용으로 값을 업데이트한다.
    def SetUpgradeEffectProperties(self, pUpgradeEffectProperty, nID) -> None: ...  #/< 아이템 업그레이드 이펙트 프로퍼티를 설정한다.

    def ApplySoundEventProperties(self, pEventSound) -> None: ...  #/< 사운드 이벤트에 설정된 내용으로 값을 업데이트한다.
    def SetSoundEventProperties(self, pEventSound, nID) -> None: ...  #/< 사운드 이벤트 프로퍼티를 설정한다.

    def ApplyDirectEventProperties(self, pEventDirect) -> None: ...  #/< 연출용 이벤트에 설정된 내용으로 값을 업데이트한다.
    def SetDirectEventProperties(self, pEventDirect, nID) -> None: ...  #/< 연출용 이벤트 프로퍼티를 설정한다.

    def ApplyColorChangeEventProperties(self, pEventColorChange) -> None: ...  #/< 색상 변경 이벤트 업데이트
    def SetColorChangeEventProperties(self, pEventColorChange, nID) -> None: ...  #/< 색상 변경 프로퍼티 설정

    def ApplyStretchEventProperties(self, pEventStretch) -> None: ...  #/< 스트레치 이벤트 업데이트
    def SetStretchEventProperties(self, pEventStretch, nID) -> None: ...  #/< 스트레치 이벤트 프로퍼티 설정

    def ApplyTriggerEventPrperties(self, pEventTrigger) -> None: ...  #/< 트리거 이벤트 업데이트
    def SetTriggerEventProperties(self, pEventTrigger, nID) -> None: ...  #/< 트리거 이벤트 프로퍼티 설정

    def ApplySkillCancelProperties(self, pEventSkillCancel) -> None: ...  #/< 스킬 캔슬 이벤트 업데이트
    def SetSkillCancelProperties(self, pEventSkillCancel, nID) -> None: ...  #/< 스킬 캔슬 이벤트 프로퍼티 설정

    #////////////////////////////////////////////////////////////////////////
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    def OnGridNotify(self, arg1, arg2) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...

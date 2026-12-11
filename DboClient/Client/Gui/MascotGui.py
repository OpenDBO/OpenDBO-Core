# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MascotGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MascotGui.cpp` (1482 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MascotGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLCameraRenderTexture import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

# renderware
from rpskin import *  # noqa: F403 (it is fine)
from rphanim import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MascotFusion import *  # noqa: F403 (it is fine)
from MascotSkillReMake import *  # noqa: F403 (it is fine)
from ItemBindSealingGui import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # layout of MascotEx.frm
    MASCOT_SLOT_X = 25
    MASCOT_SLOT_Y = 343
    MASCOT_SLOT_GAP_X = 75
    MASCOT_SLOT_GAP_Y = 41

    SKILL_SLOT_X = 236
    SKILL_SLOT_Y = 54
    SKILL_SLOT_GAP_Y = 62
    SKILL_BTN_OFFSET_X = 40
    SKILL_BTN_OFFSET_Y = 15

    PREVIEW_X = 50
    PREVIEW_Y = 51
    PREVIEW_WIDTH = 132
    PREVIEW_HEIGHT = 176

    # render target of the preview, the same proportions as the status window avatar
    PREVIEW_TEX_SIZE = 512
    PREVIEW_REAL_WIDTH = 386
    PREVIEW_REAL_HEIGHT = 512

    # the first frames skin with an unposed skeleton, the next ones measure the idle animation
    PREVIEW_SKIP_FRAMES = 2
    PREVIEW_MEASURE_FRAMES = 10
    # camera distance in model heights, child (rank 1) mascots stand further back on the pedestal art
    PREVIEW_DISTANCE = 1.2
    PREVIEW_DISTANCE_CHILD = 2.2
    # aims a little above the model so it sits slightly lower in the frame, in model extents
    PREVIEW_LOOK_UP = 0.1

    @dataclass  # was a struct
    class SMeshBounds:
        self.bbox: "RwBBox" = None
        self.bValid: "RwBool" = None

    def AddBoundsPoint(pBounds, pPos) -> None:
        if not pBounds.bValid:
            pBounds.bbox.inf = *pPos
            pBounds.bbox.sup = *pPos
            pBounds.bValid = True
        else:
            RwBBoxAddPoint(pBounds.bbox, pPos)

    # the vertices of a rendered atomic where they are drawn: skinned by the current pose of the
    # animation (the bind pose can be far bigger than the animated mesh), then placed in the world
    def AddAtomicBounds(pAtomic, pData) -> "RpAtomic":
        pBounds = SMeshBounds(pData)

        if not (RpAtomicGetFlags(pAtomic) & rpATOMICRENDER):
            return pAtomic

        pGeometry = RpAtomicGetGeometry(pAtomic)
        if pGeometry == None or RpGeometryGetNumMorphTargets(pGeometry) <= 0:
            return pAtomic

        iNumVerts = RpGeometryGetNumVertices(pGeometry)
        pVerts = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeometry, 0))
        pFrame = RpAtomicGetFrame(pAtomic)
        if pVerts == None or iNumVerts <= 0 or pFrame == None:
            return pAtomic

        pLtm = RwFrameGetLTM(pFrame)

        pSkin = RpSkinGeometryGetSkin(pGeometry)
        pHierarchy = RpSkinAtomicGetHAnimHierarchy(pAtomic)
        pBoneMatrices = pHierarchy ? RpHAnimHierarchyGetMatrixArray(pHierarchy) : None

        if pSkin == None or pBoneMatrices == None:
            for i in range(0, iNumVerts):
                vPos: "RwV3d" = None
                RwV3dTransformPoint(vPos, pVerts[i], pLtm)
                AddBoundsPoint(pBounds, vPos)

            return pAtomic

        # skin space to the current bone pose, as the skinning pipeline does
        uiNumBones = min(RpSkinGetNumBones(pSkin), pHierarchy.numNodes)
        pSkinToBone = RpSkinGetSkinToBoneMatrices(pSkin)
        pWeights = RpSkinGetVertexBoneWeights(pSkin)
        pIndices = RpSkinGetVertexBoneIndices(pSkin)
        if uiNumBones == 0 or pSkinToBone == None or pWeights == None or pIndices == None:
            return pAtomic

        list vecSkinMatrix(uiNumBones)
        for b in range(0, uiNumBones):
            RwMatrixMultiply(vecSkinMatrix[b], pSkinToBone[b], pBoneMatrices[b])

        # hierarchies in local space still need the atomic frame to reach the world
        bLocalSpace = (RpHAnimHierarchyGetFlags(pHierarchy) & rpHANIMHIERARCHYLOCALSPACEMATRICES) != 0

        for i in range(0, iNumVerts):
            afWeight = [ pWeights[i].w0, pWeights[i].w1, pWeights[i].w2, pWeights[i].w3 ]

            vPos = [ 0.0, 0.0, 0.0 ]
            fTotal = 0.0

            for k in range(0, 4):
                uiBone = (pIndices[i] >> (8 * k)) & 0xFF
                if afWeight[k] <= 0.0 or uiBone >= uiNumBones:
                    continue

                vBone: "RwV3d" = None
                RwV3dTransformPoint(vBone, pVerts[i], vecSkinMatrix[uiBone])
                RwV3dIncrementScaled(vPos, vBone, afWeight[k])
                fTotal += afWeight[k]

            if fTotal <= 0.0:
                continue

            RwV3dScale(vPos, vPos, 1.0 / fTotal)

            if bLocalSpace:
                vWorld: "RwV3d" = None
                RwV3dTransformPoint(vWorld, vPos, pLtm)
                vPos = vWorld

            AddBoundsPoint(pBounds, vPos)

        return pAtomic

#////////////////////////////////////////////////////////////////////////
# CMascotPreview

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pCharacter(NULL)
    def m_pCamera(arg0) -> ",":
        def m_bCameraReady(arg0) -> ",":
            def m_iMeasuredFrames() -> ",":
                def m_bMeshValid(arg0) -> ",":
                    def m_fDistance(arg0) -> ",":
                        pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def SetModel(self, pModelKey) -> None:
    if pModelKey and m_pCharacter and m_strModel == pModelKey:
        return

    Destroy()

    if pModelKey == None or pModelKey[0] == '\0':
        return

    # creating a character without its property crashes the scene manager
    if CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_CHARACTER, pModelKey) == None:
        return

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    sParam: "SPLCharacterCreateParam" = None
    sParam.pPos = vPos
    sParam.uiSerialId = INVALID_SERIAL_ID
    sParam.bPcFlag = False
    sParam.uiClass = 0
    sParam.uiRace = 0
    sParam.uiGender = 0
    sParam.uiFaceType = 0
    sParam.uiHeadType = 0
    sParam.uiHeadColorType = 0
    sParam.uiSkinColorType = 0
    sParam.bNotShadingFlag = False
    sParam.bIsAdult = False

    m_pCharacter = CNtlPLCharacter(GetSceneManager().CreateEntity(PLENTITY_CHARACTER, pModelKey, sParam))
    if m_pCharacter == None:
        return

    # only rendered into the texture, like the status window avatar
    m_pCharacter.SetFlags(m_pCharacter.GetFlags() | NTL_PLEFLAG_DUMMY)
    m_pCharacter.SetVisible(False)
    m_pCharacter.SetPicking(False)
    m_pCharacter.SetPosition(vPos)
    m_pCharacter.SetBaseAnimation(NML_IDLE_LOOP, 0.0, True)

    m_pCamera = NTL_NEW CNtlPLCameraRenderTexture
    m_pCamera.Create(PREVIEW_TEX_SIZE, PREVIEW_TEX_SIZE, PREVIEW_REAL_WIDTH, PREVIEW_REAL_HEIGHT)

    m_strModel = pModelKey
    m_bCameraReady = False
    m_iMeasuredFrames = 0
    m_bMeshValid = False

def Destroy(self) -> None:
    if m_pCharacter:
        GetSceneManager().DeleteEntity(m_pCharacter)
        m_pCharacter = None

    if m_pCamera:
        m_pCamera.Destroy()
        NTL_DELETE(m_pCamera)
        m_pCamera = None

    m_strModel.clear()
    m_bCameraReady = False
    m_iMeasuredFrames = 0
    m_bMeshValid = False

def SetupCamera(self) -> None:
    # frame the mesh as it is drawn, the property box is only a rough hit box and the bind pose of
    # some mascots is far bigger than their animated mesh (the higher grade dragons came out tiny)
    if m_iMeasuredFrames >= PREVIEW_SKIP_FRAMES:
        sBounds: "SMeshBounds" = None
        sBounds.bValid = False

        pClump = m_pCharacter.GetClump()
        if pClump:
            RpClumpForAllAtomics(pClump, AddAtomicBounds, sBounds)

        # the idle animation moves a little, keep all of it in view
        if sBounds.bValid:
            if m_bMeshValid:
                RwBBoxAddPoint(m_bboxMesh, sBounds.bbox.inf)
                RwBBoxAddPoint(m_bboxMesh, sBounds.bbox.sup)
            else:
                m_bboxMesh = sBounds.bbox
                m_bMeshValid = True

    vCenter: "RwV3d" = None
    RwReal fHeight, fWidth

    if m_bMeshValid:
        # the camera looks down the z axis, the depth does not change the framed size
        fHeight = m_bboxMesh.sup.y - m_bboxMesh.inf.y
        fWidth = m_bboxMesh.sup.x - m_bboxMesh.inf.x
        CNtlMath.MathRwV3dAssign(vCenter, (m_bboxMesh.sup.x + m_bboxMesh.inf.x) * 0.5, (m_bboxMesh.sup.y + m_bboxMesh.inf.y) * 0.5, (m_bboxMesh.sup.z + m_bboxMesh.inf.z) * 0.5)
    else:
        fScale = m_pCharacter.GetBaseScale() * m_pCharacter.GetScale()
        fHeight = m_pCharacter.GetHeight() * fScale
        fWidth = m_pCharacter.GetWidth() * fScale
        CNtlMath.MathRwV3dAssign(vCenter, 0.0, fHeight * 0.5, 0.0)

    fHeight = max(fHeight, 0.1)
    fExtent = max(fHeight, fWidth * PREVIEW_REAL_HEIGHT / PREVIEW_REAL_WIDTH)

    RwV3d vLookAt, vCamPos
    vCenter.y += fExtent * PREVIEW_LOOK_UP
    vLookAt = vCenter
    # the camera stands far enough back for the model to sit on the pedestal art with room around it
    CNtlMath.MathRwV3dAssign(vCamPos, vCenter.x, vCenter.y, vCenter.z + fExtent * m_fDistance)

    m_pCamera.SetCameraPosition(vCamPos, vLookAt)

def SetDistance(self, fDistance) -> None:
    if m_fDistance == fDistance:
        return

    m_fDistance = fDistance

    # the same model is used by several ranks, move the camera without measuring again
    if m_pCharacter and m_bCameraReady:
        SetupCamera()

def Render(self) -> "RwTexture":
    if m_pCharacter == None or m_pCamera == None:
        return None

    if not m_pCharacter.GetCharScheduleResInfo().bLoadComplete:
        return None

    # measured over the first frames of the animation, then the camera stays put
    if not m_bCameraReady:
        SetupCamera()

        if m_iMeasuredFrames += 1 >= PREVIEW_MEASURE_FRAMES:
            m_bCameraReady = True

    m_pCamera.RenderTexture(m_pCharacter)

    return m_pCamera.GetTexture()

#////////////////////////////////////////////////////////////////////////
# CMascotGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> "VOID":
    m_psttbTitle = None
    m_psttbInfo = None
    m_psttbSkillInfo = None
    m_psttbSummoned = None
    m_psttbName = None
    m_psttbGrade = None
    m_psttbVp = None
    m_psttbExp = None
    m_pbtnSummon = None
    m_pbtnSummonEnd = None
    m_pbtnDelete = None
    m_pbtnFusion = None
    m_pbtnClose = None
    m_ppgbVp = None
    m_ppgbExp = None
    m_pscbMascot = None
    m_pflaSummoned = None

    for i in range(0, dMAX_MASCOT_SLOT):
        m_ppnlMascot[i] = None
        m_abySlotIndex[i] = INVALID_BYTE

    for i in range(0, dMAX_MASCOT_SKILL):
        m_ppnlSkill[i] = None
        m_pbtnSkill[i] = None

    m_iCurLine = 0
    m_bySelectedIndex = INVALID_BYTE
    m_iFocusSlot = -1
    m_iMouseDownMascot = -1
    m_iMouseDownSkill = -1
    m_iFocusSkill = -1
    m_iInfoWndSlot = -1
    m_fPreviewWait = 0.0

    m_byGradeUpItemPlace = INVALID_BYTE
    m_byGradeUpItemPos = INVALID_BYTE

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMascotGui::Create")

    if not CNtlPLGui.Create("gui\\MascotEx.rsr", "gui\\MascotEx.srf", "gui\\MascotEx.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_psttbTitle = (gui.CStaticBox*)GetComponent("Stb_Title")
    m_psttbInfo = (gui.CStaticBox*)GetComponent("Stb_Info")
    m_psttbSkillInfo = (gui.CStaticBox*)GetComponent("Stb_SkillInfo")
    m_psttbSummoned = (gui.CStaticBox*)GetComponent("Stb_Summoned")
    m_psttbName = (gui.CStaticBox*)GetComponent("Stb_Name")
    m_psttbGrade = (gui.CStaticBox*)GetComponent("Stb_ClassType")
    m_psttbVp = (gui.CStaticBox*)GetComponent("Stb_Vp")
    m_psttbExp = (gui.CStaticBox*)GetComponent("Stb_Cp")

    m_pbtnSummon = (gui.CButton*)GetComponent("Btn_Summon")
    m_pbtnSummonEnd = (gui.CButton*)GetComponent("Btn_SummonEnd")
    m_pbtnDelete = (gui.CButton*)GetComponent("Btn_MascotDel")
    m_pbtnFusion = (gui.CButton*)GetComponent("Btn_MascotFusion")
    m_pbtnClose = (gui.CButton*)GetComponent("Btn_Close")

    # some layouts carry a rename button, mascots cannot be renamed
    pRenameBtn = (gui.CButton*)GetComponent("Btn_MascotRename")
    if pRenameBtn:
        pRenameBtn.Show(False)

    m_ppgbVp = (gui.CProgressBar*)GetComponent("Pgb_Vp")
    m_ppgbExp = (gui.CProgressBar*)GetComponent("Pgb_Xp")

    m_pscbMascot = (gui.CScrollBar*)GetComponent("Scb_MascotScroll")

    pBagBack = (gui.CPanel*)GetComponent("Pn_IvnBack")
    if pBagBack:
        pBagBack.SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_BAG"))

    # texts
    m_psttbTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_psttbTitle.SetText(GetDisplayStringManager().GetString("DST_MASCOT"))
    m_psttbInfo.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_STATUS_SUBTITLE"))
    m_psttbSkillInfo.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL"))

    m_pbtnSummon.SetText(GetDisplayStringManager().GetString("DST_RECALL"))
    m_pbtnSummonEnd.SetText(GetDisplayStringManager().GetString("DST_RELEASE"))
    m_pbtnDelete.SetText(GetDisplayStringManager().GetString("DST_DELETE"))
    m_pbtnFusion.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_FUSIONBUTTON"))
    m_pbtnFusion.SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_FUSION_TOOLTIP"))

    m_ppgbVp.SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_VP_REGEN"))

    # mascot slots
    for i in range(0, dMAX_MASCOT_SLOT):
        acName = [None] * 32  # was char[32]
        sprintf_s(acName, "Pn_IvnIcon%d", i)
        m_ppnlMascot[i] = (gui.CPanel*)GetComponent(acName)

        m_slotMascotEnter[i] = m_ppnlMascot[i].SigMouseEnter().Connect(self, CMascotGui.OnMouseEnterMascot)
        m_slotMascotLeave[i] = m_ppnlMascot[i].SigMouseLeave().Connect(self, CMascotGui.OnMouseLeaveMascot)
        m_slotMascotDown[i] = m_ppnlMascot[i].SigMouseDown().Connect(self, CMascotGui.OnMouseDownMascot)
        m_slotMascotUp[i] = m_ppnlMascot[i].SigMouseUp().Connect(self, CMascotGui.OnMouseUpMascot)

        m_MascotSlot[i].Create(m_pThis, DIALOG_MASCOT, REGULAR_SLOT_ITEM_TABLE)
        m_MascotSlot[i].SetPosition_fromParent(MASCOT_SLOT_X + (i % dMASCOT_SLOT_ROW) * MASCOT_SLOT_GAP_X, MASCOT_SLOT_Y + (i / dMASCOT_SLOT_ROW) * MASCOT_SLOT_GAP_Y)

    # skill slots
    rect: "CRectangle" = None
    for i in range(0, dMAX_MASCOT_SKILL):
        acName = [None] * 32  # was char[32]
        sprintf_s(acName, "Pn_SkillIcon%d", i)
        m_ppnlSkill[i] = (gui.CPanel*)GetComponent(acName)

        m_slotSkillEnter[i] = m_ppnlSkill[i].SigMouseEnter().Connect(self, CMascotGui.OnMouseEnterSkill)
        m_slotSkillLeave[i] = m_ppnlSkill[i].SigMouseLeave().Connect(self, CMascotGui.OnMouseLeaveSkill)
        m_slotSkillDown[i] = m_ppnlSkill[i].SigMouseDown().Connect(self, CMascotGui.OnMouseDownSkill)
        m_slotSkillUp[i] = m_ppnlSkill[i].SigMouseUp().Connect(self, CMascotGui.OnMouseUpSkill)

        iY = SKILL_SLOT_Y + i * SKILL_SLOT_GAP_Y

        m_SkillSlot[i].Create(m_pThis, DIALOG_MASCOT, REGULAR_SLOT_SKILL_TABLE)
        m_SkillSlot[i].SetPosition_fromParent(SKILL_SLOT_X, iY)

        m_surSkillLock[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotDisableEffect"))
        m_surSkillLock[i].SetPositionfromParent(SKILL_SLOT_X, iY)

        m_SkillCoolTime[i].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))

        rect.SetRectWH(SKILL_SLOT_X + SKILL_BTN_OFFSET_X, iY + SKILL_BTN_OFFSET_Y, 19, 19)
        m_pbtnSkill[i] = NTL_NEW gui.CButton(rect, "", GetNtlGuiManager().GetSurfaceManager().GetSurface("MascotEx.srf", "srfSkillChangeOpenUp"), GetNtlGuiManager().GetSurfaceManager().GetSurface("MascotEx.srf", "srfSkillChangeOpenDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("MascotEx.srf", "srfSkillChangeOpenDown"), GetNtlGuiManager().GetSurfaceManager().GetSurface("MascotEx.srf", "srfSkillChangeOpenFocus"), NTL_BUTTON_UP_COLOR, NTL_BUTTON_DOWN_COLOR, NTL_BUTTON_FOCUS_COLOR, NTL_BUTTON_UP_COLOR, GUI_BUTTON_DOWN_COORD_X, GUI_BUTTON_DOWN_COORD_Y, m_pThis, GetNtlGuiManager().GetSurfaceManager())
        m_pbtnSkill[i].Enable(False)
        m_pbtnSkill[i].Raise()

        m_slotSkillBtn[i] = m_pbtnSkill[i].SigClicked().Connect(self, CMascotGui.OnSkillBtnClicked)

    m_surFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    # srfSlotPitchEffect does not exist and drew a white box, the yellow slot frame marks the selection
    m_surSelect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_surFocus.Show(False)
    m_surSelect.Show(False)

    m_surPreview.SetPositionfromParent(PREVIEW_X, PREVIEW_Y)
    m_surPreview.Show(False)

    # marks the summoned mascot in the list
    rect.SetRectWH(0, 0, 32, 32)
    m_pflaSummoned = NTL_NEW gui.CFlash(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), "Skill_action.swf")
    m_pflaSummoned.Show(False)
    m_pflaSummoned.Enable(False)

    # signals
    m_slotClose = m_pbtnClose.SigClicked().Connect(self, CMascotGui.OnCloseBtnClicked)
    m_slotSummon = m_pbtnSummon.SigClicked().Connect(self, CMascotGui.OnSummonBtnClicked)
    m_slotSummonEnd = m_pbtnSummonEnd.SigClicked().Connect(self, CMascotGui.OnSummonEndBtnClicked)
    m_slotDelete = m_pbtnDelete.SigClicked().Connect(self, CMascotGui.OnDeleteBtnClicked)
    m_slotFusion = m_pbtnFusion.SigClicked().Connect(self, CMascotGui.OnFusionBtnClicked)
    m_slotScrollChanged = m_pscbMascot.SigValueChanged().Connect(self, CMascotGui.OnScrollChanged)
    m_slotScrollMoved = m_pscbMascot.SigSliderMoved().Connect(self, CMascotGui.OnScrollChanged)
    m_slotWheel = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CMascotGui.OnMouseWheel)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CMascotGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CMascotGui.OnMove)

    # the seal kit confirmation has no entry in the message table, use the summon box layout
    GetAlarmManager().CloneClientAlarm("DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX", "DST_RECALL_START_MASCOT_MB_CONFIRM")

    GetNtlGuiManager().AddUpdateFunc(self)
    GetNtlGuiManager().AddUpdateBeforeFunc(self)

    LinkMsg(g_EventMascotRegister)
    LinkMsg(g_EventMascotDelete)
    LinkMsg(g_EventMascotSummon)
    LinkMsg(g_EventMascotUnSummon)
    LinkMsg(g_EventMascotUpdate)
    LinkMsg(g_EventMsgBoxResult)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CMascotGui::Destroy")

    m_Preview.Destroy()

    for i in range(0, dMAX_MASCOT_SLOT):
        m_MascotSlot[i].Destroy()

    for i in range(0, dMAX_MASCOT_SKILL):
        m_SkillSlot[i].Destroy()

    UnLinkMsg(g_EventMascotRegister)
    UnLinkMsg(g_EventMascotDelete)
    UnLinkMsg(g_EventMascotSummon)
    UnLinkMsg(g_EventMascotUnSummon)
    UnLinkMsg(g_EventMascotUpdate)
    UnLinkMsg(g_EventMsgBoxResult)

    GetNtlGuiManager().RemoveUpdateFunc(self)
    GetNtlGuiManager().RemoveUpdateBeforeFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()

        # show the summoned mascot first, or the first one registered
        if pInfo.Find(m_bySelectedIndex) == None:
            if pInfo.GetSummoned():
                m_bySelectedIndex = pInfo.bySummonIndex
            elif pInfo.wCount > 0:
                m_bySelectedIndex = pInfo.asMascotData[0].byIndex
            else:
                m_bySelectedIndex = INVALID_BYTE

        Show(True)

        # places the slots and the preview even if the dialog never moved
        rtScreen = m_pThis.GetScreenRect()
        OnMove(rtScreen.left, rtScreen.top)

        RefreshList()
        RefreshInfo()
    else:
        if GetDialogManager().IsOpenDialog(DIALOG_MASCOT_FUSION):
            GetDialogManager().CloseDialog(DIALOG_MASCOT_FUSION)

        if GetDialogManager().IsOpenDialog(DIALOG_MASCOT_SKILL_REMAKE):
            GetDialogManager().CloseDialog(DIALOG_MASCOT_SKILL_REMAKE)

        HideInfoWnd()

        m_byGradeUpItemPlace = INVALID_BYTE
        m_byGradeUpItemPos = INVALID_BYTE

        # the preview model only lives while the window is open
        m_Preview.Destroy()
        m_surPreview.Show(False)

        Show(False)

    return 1

def StartSkillGradeUp(self, byItemPlace, byItemPos) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    if pInfo.GetSummoned() == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    m_byGradeUpItemPlace = byItemPlace
    m_byGradeUpItemPos = byItemPos
    m_bySelectedIndex = pInfo.bySummonIndex

    if not GetDialogManager().IsOpenDialog(DIALOG_MASCOT):
        GetDialogManager().OpenDialog(DIALOG_MASCOT)
    else:
        RefreshList()
        RefreshInfo()

    GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_USING")

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CMascotGui::HandleEvents")

    if msg.Id == g_EventMascotRegister:
        pData = SDboEventMascotRegister(msg.pData)
        m_bySelectedIndex = pData.mascotdata.byIndex

        if GetDialogManager().IsOpenDialog(DIALOG_MASCOT):
            RefreshList()
            RefreshInfo()
        else:
            GetDialogManager().OpenDialog(DIALOG_MASCOT)
    elif msg.Id == g_EventMascotDelete or msg.Id == g_EventMascotSummon or msg.Id == g_EventMascotUnSummon:
        if msg.Id == g_EventMascotSummon:
            m_bySelectedIndex = SDboEventMascotOperate(msg.pData).index

        if IsShow():
            if GetNtlSLGlobal().GetAvatarMascotInfo().Find(m_bySelectedIndex) == None:
                m_bySelectedIndex = INVALID_BYTE

            RefreshList()
            RefreshInfo()
    elif msg.Id == g_EventMascotUpdate:
        pData = SDboEventMascotUpdate(msg.pData)

        if pData.byType == MASCOT_UPDATE_SKILL:
            m_byGradeUpItemPlace = INVALID_BYTE
            m_byGradeUpItemPos = INVALID_BYTE

            # the skill window reveals a learned or re-rolled skill after its gauges fill
            pReMake = CMascotSkillReMake(GetDialogManager().GetDialog(DIALOG_MASCOT_SKILL_REMAKE))
            if pData.bSuccess and pReMake and pReMake.IsRevealPending(pData.byIndex, pData.bySlot):
                NTL_RETURNVOID()

        if IsShow():
            RefreshList()
            if pData.byIndex == m_bySelectedIndex:
                RefreshInfo()
    elif msg.Id == g_EventMsgBoxResult:
        pEvent = SDboEventMsgBoxResult(msg.pData)
        if pEvent.eResult != MBR_OK or pEvent.pData == None:
            NTL_RETURNVOID()

        uiParam = pEvent.pData.uiParam

        if pEvent.strID == "DST_MASCOTEX_SKILL_RESCUE":
            Logic_SendMascotSkill((uiParam & 0xFF))
        elif pEvent.strID == "DST_MASCOTEX_SKILL_NPC_TELEPORT":
            Logic_SendMascotSkill((uiParam & 0xFF), (uiParam >> 32))
        elif pEvent.strID == "DST_MASCOTEX_SKILL_GRADEUP":
            GetDboGlobal().GetGamePacketGenerator().SendMascotSkillUpgradeReq((uiParam & 0xFF), ((uiParam >> 8) & 0xFF), ((uiParam >> 16) & 0xFF))
        elif pEvent.strID == "DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX":
            if uiParam & MASCOT_SEAL_CLEAR_FLAG:
                GetDboGlobal().GetGamePacketGenerator().SendMascotSealClearReq(((uiParam >> 8) & 0xFF), ((uiParam >> 16) & 0xFF))
            else:
                GetDboGlobal().GetGamePacketGenerator().SendMascotSealSetReq((uiParam & 0xFF), ((uiParam >> 8) & 0xFF), ((uiParam >> 16) & 0xFF))

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    if m_pflaSummoned.IsVisible():
        m_pflaSummoned.Update(fElapsed)

    # cooldowns of the summoned mascot
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    bSummonedShown = pInfo.bySummonIndex != INVALID_BYTE and pInfo.bySummonIndex == m_bySelectedIndex

    for i in range(0, dMAX_MASCOT_SKILL):
        dwLeft = bSummonedShown ? pInfo.GetSkillCoolTimeLeft(m_bySelectedIndex, i) : 0
        if dwLeft == 0:
            if m_SkillCoolTime[i].IsWork():
                m_SkillCoolTime[i].EndProc()
            continue

        pSkillTbl = m_SkillSlot[i].GetSkillTable()
        if pSkillTbl == None or pSkillTbl.dwCoolTimeInMilliSecs == 0:
            continue

        fMax = pSkillTbl.dwCoolTimeInMilliSecs / 1000.0
        if not m_SkillCoolTime[i].IsWork():
            m_SkillCoolTime[i].StartProc(fMax)

        m_SkillCoolTime[i].Update(max(0.0, fMax - dwLeft / 1000.0))

def UpdateBeforeCamera(self, fElapsed) -> "VOID":
    if not IsShow():
        return

    pTexture = m_Preview.Render()
    if pTexture == None:
        return

    m_texPreview.Load(pTexture)
    m_surPreview.SetTexture(m_texPreview)

    # give the model textures a moment to stream in, a fresh model renders black
    if not m_surPreview.IsShow():
        m_fPreviewWait += fElapsed
        if m_fPreviewWait < 0.3:
            return

    m_surPreview.Show(True)

def OnPaint(self) -> "VOID":
    for i in range(0, dMAX_MASCOT_SLOT):
        m_MascotSlot[i].Paint()

    for i in range(0, dMAX_MASCOT_SKILL):
        m_SkillSlot[i].Paint()
        m_surSkillLock[i].Render()

        if m_SkillCoolTime[i].IsWork():
            m_SkillCoolTime[i].Render()

    m_surSelect.Render()
    m_surFocus.Render()

    # drawn in the dialog's own layer so message boxes stay on top of it
    m_surPreview.Render()

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, dMAX_MASCOT_SLOT):
        m_MascotSlot[i].SetParentPosition(rtScreen.left, rtScreen.top)

    for i in range(0, dMAX_MASCOT_SKILL):
        m_SkillSlot[i].SetParentPosition(rtScreen.left, rtScreen.top)
        m_surSkillLock[i].SetPositionbyParent(rtScreen.left, rtScreen.top)
        m_SkillCoolTime[i].SetPosition(rtScreen.left + m_SkillSlot[i].GetX_fromParent(), rtScreen.top + m_SkillSlot[i].GetY_fromParent())

    m_surPreview.SetRectWH(rtScreen.left + PREVIEW_X, rtScreen.top + PREVIEW_Y, PREVIEW_WIDTH, PREVIEW_HEIGHT)

    RefreshList()

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def OnScrollChanged(self, iOffset) -> "VOID":
    m_iCurLine = iOffset
    RefreshList()

def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID":
    if not m_pscbMascot.IsVisible():
        return

    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR(IsShow(), m_pThis, m_pThis, m_pscbMascot, sDelta, pos)

def FindComponent(self, pComponent, apPanel, iCount) -> "RwInt32":
    for i in range(0, iCount):
        if apPanel[i] == pComponent:
            return i

    return -1

def OnMouseEnterMascot(self, pComponent) -> "VOID":
    m_iFocusSlot = FindComponent(pComponent, m_ppnlMascot, dMAX_MASCOT_SLOT)
    if m_iFocusSlot < 0 or GetSlotData(m_iFocusSlot) == None:
        return

    rtScreen = m_pThis.GetScreenRect()
    m_surFocus.SetRectWH(rtScreen.left + m_MascotSlot[m_iFocusSlot].GetX_fromParent(), rtScreen.top + m_MascotSlot[m_iFocusSlot].GetY_fromParent(), 32, 32)
    m_surFocus.Show(True)

    ShowMascotInfoWnd(m_iFocusSlot)

def OnMouseLeaveMascot(self, pComponent) -> "VOID":
    m_iFocusSlot = -1
    m_surFocus.Show(False)
    HideInfoWnd()

def OnMouseDownMascot(self, key) -> "VOID":
    m_iMouseDownMascot = m_iFocusSlot

def OnMouseUpMascot(self, key) -> "VOID":
    iSlot = m_iMouseDownMascot
    m_iMouseDownMascot = -1

    if iSlot < 0 or iSlot != m_iFocusSlot:
        return

    # an item carried over a mascot (seal kit)
    if GetIconMoveManager().IsActive():
        DropOnMascot(iSlot)
        return

    pData = GetSlotData(iSlot)
    if pData == None:
        return

    # while fusing, right clicking another mascot offers it as the sacrifice instead of summoning it
    if key.m_nID == UD_RIGHT_BUTTON and GetDialogManager().IsOpenDialog(DIALOG_MASCOT_FUSION):
        pFusion = CMascotFusion(GetDialogManager().GetDialog(DIALOG_MASCOT_FUSION))
        if pFusion:
            pFusion.SetOfferingMascot(pData.byIndex)
        return

    # tw: while the sealing window seals a mascot, right clicking picks the mascot to seal instead of summoning it
    if key.m_nID == UD_RIGHT_BUTTON and GetDialogManager().IsOpenDialog(DIALOG_BIND_SEALING):
        pSealing = CItemBindSealingGui(GetDialogManager().GetDialog(DIALOG_BIND_SEALING))
        if pSealing and pSealing.IsMascotMode():
            pSealing.SetSealMascot(pData.byIndex)
            return

    Select(pData.byIndex)

    if key.m_nID == UD_RIGHT_BUTTON:
        # right click summons or dismisses
        pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
        if pInfo.bySummonIndex == pData.byIndex:
            OnSummonEndBtnClicked(None)
        else:
            OnSummonBtnClicked(None)

def OnMouseEnterSkill(self, pComponent) -> "VOID":
    iSkillSlot = FindComponent(pComponent, m_ppnlSkill, dMAX_MASCOT_SKILL)
    if iSkillSlot < 0:
        return

    m_iFocusSkill = iSkillSlot

    if m_SkillSlot[iSkillSlot].GetSkillTable() == None:
        return

    rtScreen = m_pThis.GetScreenRect()
    m_surFocus.SetRectWH(rtScreen.left + m_SkillSlot[iSkillSlot].GetX_fromParent(), rtScreen.top + m_SkillSlot[iSkillSlot].GetY_fromParent(), 32, 32)
    m_surFocus.Show(True)

    ShowSkillInfoWnd(iSkillSlot)

def OnMouseLeaveSkill(self, pComponent) -> "VOID":
    m_iFocusSkill = -1
    m_surFocus.Show(False)
    HideInfoWnd()

def OnMouseDownSkill(self, key) -> "VOID":
    m_iMouseDownSkill = m_iFocusSkill

def OnMouseUpSkill(self, key) -> "VOID":
    iSkillSlot = m_iMouseDownSkill
    m_iMouseDownSkill = -1

    if iSkillSlot < 0 or iSkillSlot != m_iFocusSkill:
        return

    # an empty open slot works like its + button
    pData = GetSelectedData()
    if key.m_nID == UD_LEFT_BUTTON and pData and IsSkillSlotOpen(pData, iSkillSlot) and pData.skillTblidx[iSkillSlot] == INVALID_TBLIDX:
        OnSkillBtnClicked(m_pbtnSkill[iSkillSlot])
        return

    ClickSkill(iSkillSlot, key.m_nID == UD_RIGHT_BUTTON)

def ClickSkill(self, iSkillSlot, bRightButton) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = GetSelectedData()
    if pData == None or pData.skillTblidx[iSkillSlot] == INVALID_TBLIDX:
        return

    # skills only work through the summoned mascot
    if pInfo.bySummonIndex != pData.byIndex:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    if m_byGradeUpItemPlace != INVALID_BYTE:
        # the item picks one skill, the confirm box carries its place, so skills work normally
        # again whether the player confirms, cancels or picked a maxed skill
        byItemPlace = m_byGradeUpItemPlace
        byItemPos = m_byGradeUpItemPos
        m_byGradeUpItemPlace = INVALID_BYTE
        m_byGradeUpItemPos = INVALID_BYTE

        pSkillTbl = m_SkillSlot[iSkillSlot].GetSkillTable()
        if pSkillTbl == None or pSkillTbl.dwNextSkillTblidx == INVALID_TBLIDX:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_MAX")
            return

        sData: "sMsgBoxData" = None
        sData.uiParam = iSkillSlot | (byItemPlace << 8) | (byItemPos << 16)
        GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_SKILL_GRADEUP", False, sData)
        return

    if bRightButton:
        Logic_UseMascotSkill(iSkillSlot)

def DropOnMascot(self, iSlot) -> "VOID":
    pData = GetSlotData(iSlot)

    if GetIconMoveManager().GetSrcPlace() != PLACE_BAG or pData == None:
        GetIconMoveManager().IconMoveEnd()
        return

    pItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
    GetIconMoveManager().IconMoveEnd()

    if pItem == None:
        return

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
    pItemTbl = pItemAttr.GetItemTbl()
    if pItemTbl == None or pItemTbl.byItem_Type != ITEM_TYPE_EVENT_SEAL:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_NOT_SEALITEM")
        return

    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex == pData.byIndex:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_SUMMON")
        return

    # one seal kit per mascot rank
    if pItemAttr.GetStackNum() < pData.byItemRank:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_MASCOTSEAL_NEED_MORE_KIT")
        return

    RwUInt8 byPlace, byPos
    if not Logic_GetItemContainerPosFromHandle(pItem.GetSerialID(), byPlace, byPos):
        return

    sData: "sMsgBoxData" = None
    sData.uiParam = pData.byIndex | (byPlace << 8) | (byPos << 16)
    GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX", False, sData)

def OnCloseBtnClicked(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial(ETL_MOUSE_INPUT_TYPE_MAINMENU_MASCOT_CLOSE):
        return

    GetDialogManager().CloseDialog(DIALOG_MASCOT)

def OnSummonBtnClicked(self, pComponent) -> "VOID":
    pData = GetSelectedData()
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_NOT_SELECT")
        return

    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex != INVALID_BYTE:
        GetAlarmManager().AlarmMessage("DST_WARN_ALREADY_RECALL_MASCOT")
        return

    CDboEventGenerator.SummonMascot(pData.byIndex)

def OnSummonEndBtnClicked(self, pComponent) -> "VOID":
    bySummonIndex = GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex
    if bySummonIndex == INVALID_BYTE:
        GetAlarmManager().AlarmMessage("DST_WARN_NO_EXIST_RECALLED_MASCOT")
        return

    CDboEventGenerator.UnSummonMascot(bySummonIndex)

def OnDeleteBtnClicked(self, pComponent) -> "VOID":
    pData = GetSelectedData()
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_NOT_SELECT")
        return

    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex == pData.byIndex:
        GetAlarmManager().AlarmMessage("DST_WARN_CANT_DEL_RECALLED_MASCOT")
        return

    CDboEventGenerator.DeleteMascot(pData.byIndex)

def OnFusionBtnClicked(self, pComponent) -> "VOID":
    pData = GetSelectedData()
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_NOT_SELECT")
        return

    # the server refuses fusions while any mascot is summoned
    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex != INVALID_BYTE:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_FUSION_MAINMASCOT_SUMMONING")
        return

    # only a mascot with full EXP that can still rank up is fused
    if not Logic_CheckMascotFusion(pData):
        return

    pFusion = CMascotFusion(GetDialogManager().GetDialog(DIALOG_MASCOT_FUSION))
    if pFusion == None:
        return

    rect = GetPosition()
    pFusion.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)
    pFusion.SetMainMascot(pData.byIndex)

    if not GetDialogManager().IsOpenDialog(DIALOG_MASCOT_FUSION):
        GetDialogManager().OpenDialog(DIALOG_MASCOT_FUSION)

def OnSkillBtnClicked(self, pComponent) -> "VOID":
    iSkillSlot = -1
    for i in range(0, dMAX_MASCOT_SKILL):
        if m_pbtnSkill[i] == pComponent:
            iSkillSlot = i

    pData = GetSelectedData()
    if iSkillSlot < 0 or pData == None:
        return

    if GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex != pData.byIndex:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    pReMake = CMascotSkillReMake(GetDialogManager().GetDialog(DIALOG_MASCOT_SKILL_REMAKE))
    if pReMake == None:
        return

    # the arrow toggles the window of its slot
    if GetDialogManager().IsOpenDialog(DIALOG_MASCOT_SKILL_REMAKE) and pReMake.GetSkillSlot() == iSkillSlot:
        GetDialogManager().CloseDialog(DIALOG_MASCOT_SKILL_REMAKE)
        return

    rect = GetPosition()
    pReMake.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)

    # an empty slot learns a random skill, a learned one can be re-rolled with an item
    pReMake.OpenSlot(pData.byIndex, iSkillSlot)

def Select(self, byIndex) -> "VOID":
    if m_bySelectedIndex == byIndex:
        return

    m_bySelectedIndex = byIndex

    RefreshList()
    RefreshInfo()

def GetSelectedData(self, arg1) -> "sMASCOT_DATA_EX":
    return GetNtlSLGlobal().GetAvatarMascotInfo().Find(m_bySelectedIndex)

def GetSlotData(self, iSlot) -> "sMASCOT_DATA_EX":
    if iSlot < 0 or iSlot >= dMAX_MASCOT_SLOT or m_abySlotIndex[iSlot] == INVALID_BYTE:
        return None

    return GetNtlSLGlobal().GetAvatarMascotInfo().Find(m_abySlotIndex[iSlot])

def GetMaxLine(self, arg1) -> "RwInt32":
    iCount = GetNtlSLGlobal().GetAvatarMascotInfo().wCount
    iLines = (iCount + dMASCOT_SLOT_ROW - 1) / dMASCOT_SLOT_ROW

    return max(0, iLines - dMAX_MASCOT_SLOT / dMASCOT_SLOT_ROW)

def IsSkillSlotOpen(self, pData, iSkillSlot) -> "RwBool":
    # a mascot opens one skill slot per rank
    return iSkillSlot < pData.byItemRank

def RefreshList(self, arg1) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    rtScreen = m_pThis.GetScreenRect()

    iMaxLine = GetMaxLine()
    if m_iCurLine > iMaxLine:
        m_iCurLine = iMaxLine

    m_pscbMascot.SetMaxValue(iMaxLine)
    m_pscbMascot.SetValue(m_iCurLine, False)

    m_surSelect.Show(False)
    m_pflaSummoned.Show(False)

    iStart = m_iCurLine * dMASCOT_SLOT_ROW
    for i in range(0, dMAX_MASCOT_SLOT):
        iDataIdx = iStart + i
        if iDataIdx >= pInfo.wCount:
            m_MascotSlot[i].Clear()
            m_abySlotIndex[i] = INVALID_BYTE
            continue

        sData = pInfo.asMascotData[iDataIdx]
        pcIconName = Logic_GetMascotIconName(sData.tblidx)
        if pcIconName:
            m_MascotSlot[i].SetIcon(pcIconName)
        else:
            m_MascotSlot[i].Clear()
        m_abySlotIndex[i] = sData.byIndex

        iX = rtScreen.left + m_MascotSlot[i].GetX_fromParent()
        iY = rtScreen.top + m_MascotSlot[i].GetY_fromParent()

        if sData.byIndex == m_bySelectedIndex:
            m_surSelect.SetRectWH(iX, iY, 32, 32)
            m_surSelect.Show(True)

        if sData.byIndex == pInfo.bySummonIndex:
            # same frame around the slot as the quick slot skill effect
            rect: "CRectangle" = None
            rect.SetRectWH(m_MascotSlot[i].GetX_fromParent() - 5, m_MascotSlot[i].GetY_fromParent() - 5, 42, 42)
            m_pflaSummoned.SetPosition(rect)
            if not m_pflaSummoned.IsVisible():
                m_pflaSummoned.GotoFrame(0)
                m_pflaSummoned.PlayMovie(True)
            m_pflaSummoned.Show(True)

def RefreshInfo(self, arg1) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = GetSelectedData()

    if pData == None:
        m_Preview.Destroy()
        m_surPreview.Show(False)

        m_psttbName.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTNAME"))
        m_psttbGrade.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOT_GRADE"))
        m_psttbSummoned.Clear()
        m_psttbVp.Clear()
        m_psttbExp.Clear()
        m_ppgbVp.SetPos(0)
        m_ppgbExp.SetPos(0)

        RefreshSkills()
        return

    # model
    pStatusTbl = API_GetTableContainer().GetMascotStatusTable().FindData(pData.tblidx)
    pcModel = pStatusTbl ? pStatusTbl.szModel : None
    m_Preview.SetDistance(pStatusTbl and pStatusTbl.byRank <= 1 ? PREVIEW_DISTANCE_CHILD : PREVIEW_DISTANCE)
    if pcModel == None or m_Preview.GetModel() != pcModel:
        m_Preview.SetModel(pcModel)

        # shown once the first frame is rendered, an untextured surface draws a white block
        m_surPreview.Show(False)
        m_fPreviewWait = 0.0

    # name and grade
    m_psttbName.SetText(Logic_GetMascotName(pData.tblidx))

    m_psttbGrade.SetText(Logic_GetMascotRankName(pData.byItemRank))

    if pInfo.bySummonIndex == pData.byIndex:
        m_psttbSummoned.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_STATUS_SUBTITLE_SUMMON"))
    else:
        m_psttbSummoned.Clear()

    # vp
    m_psttbVp.Format(L"%u / %u", pData.dwCurVP, pData.dwMaxVP)
    m_ppgbVp.SetRange(0, max(pData.dwMaxVP, 1))
    m_ppgbVp.SetPos(pData.dwCurVP)

    # exp, a mascot that cannot grow further has none to gain
    dwNeedExp = Logic_GetMascotNeedExp(pData)
    if dwNeedExp == 0:
        m_psttbExp.SetText(GetDisplayStringManager().GetString("DST_MASCOTEX_MAX_GRADE_LIMITED"))
        m_ppgbExp.SetRange(0, 1)
        m_ppgbExp.SetPos(1)
    else:
        m_psttbExp.Format(L"%u / %u", pData.dwCurExp, dwNeedExp)
        m_ppgbExp.SetRange(0, dwNeedExp)
        m_ppgbExp.SetPos(pData.dwCurExp)

    RefreshSkills()

def RefreshSkills(self, arg1) -> "VOID":
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = GetSelectedData()
    bSummoned = pData and pInfo.bySummonIndex == pData.byIndex

    for i in range(0, dMAX_MASCOT_SKILL):
        if m_SkillCoolTime[i].IsWork():
            m_SkillCoolTime[i].EndProc()

        if pData == None or not IsSkillSlotOpen(pData, i):
            m_SkillSlot[i].Clear()
            m_surSkillLock[i].Show(True)
            m_pbtnSkill[i].Enable(False)
            m_pbtnSkill[i].SetToolTip(L"")
            continue

        m_surSkillLock[i].Show(False)

        if pData.skillTblidx[i] != INVALID_TBLIDX:
            m_SkillSlot[i].SetIcon(pData.skillTblidx[i])
            m_pbtnSkill[i].SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILLROLL_BUTTON"))
        else:
            m_SkillSlot[i].Clear()
            m_pbtnSkill[i].SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_SKILL_CREATE_TITLE"))

        # learning and re-rolling go through the summoned mascot, the click explains it otherwise
        m_pbtnSkill[i].Enable(True)
        m_SkillSlot[i].ShowDisable(not bSummoned)

def ShowMascotInfoWnd(self, iSlot) -> "VOID":
    pData = GetSlotData(iSlot)
    if pData == None:
        return

    stMascot: "stMACOT_INFO" = None
    stMascot.tblidx = pData.itemTblidx
    stMascot.byItemRank = pData.byItemRank
    stMascot.dwCurExp = pData.dwCurExp
    stMascot.dwCurVP = pData.dwCurVP
    stMascot.dwMaxVP = pData.dwMaxVP
    stMascot.dwMaxExp = Logic_GetMascotNeedExp(pData)  # 0 shows a full bar for a mascot at its last rank

    rtScreen = m_pThis.GetScreenRect()
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_MASCOT_INFO, rtScreen.left + m_MascotSlot[iSlot].GetX_fromParent(), rtScreen.top + m_MascotSlot[iSlot].GetY_fromParent(), stMascot, DIALOG_MASCOT)

    m_iInfoWndSlot = iSlot

def ShowSkillInfoWnd(self, iSkillSlot) -> "VOID":
    pSkillTbl = m_SkillSlot[iSkillSlot].GetSkillTable()
    if pSkillTbl == None:
        return

    rtScreen = m_pThis.GetScreenRect()
    GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_MASCOT_SKILL_INFO, rtScreen.left + m_SkillSlot[iSkillSlot].GetX_fromParent(), rtScreen.top + m_SkillSlot[iSkillSlot].GetY_fromParent(), pSkillTbl, DIALOG_MASCOT)

    m_iInfoWndSlot = dMAX_MASCOT_SLOT + iSkillSlot

def HideInfoWnd(self, arg1) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_MASCOT:
        GetInfoWndManager().ShowInfoWindow(False)

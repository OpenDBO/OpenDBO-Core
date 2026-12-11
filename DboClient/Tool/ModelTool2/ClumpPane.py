# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ClumpPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ClumpPane.cpp` (1067 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ClumpPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ClumpPane import *  # noqa: F403 (it is fine)
from Materialpane import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)

BOTTOM_HEIGHT = 118
OFFSET = 3


# CClumpPane
CClumpPane* CClumpPane.m_pInstance = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CClumpPane::IDD)
        m_pInstance = self

        m_pMTClump = None

        m_bFlagSetModel = False
        m_bToon = False

        for i in range(0, CLUMP_CKBTN_CNT):
            m_bFlagCkBtn[i] = False

def __del__(self):
    for i in range(0, m_vMTClump.size()):
        if m_vMTClump[i]:
            del m_vMTClump[i]
            m_vMTClump[i] = None
    m_vMTClump.clear()

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EDIT_CLUMP_NAME, m_editClumpName)
    DDX_Control(pDX, IDC_LIST_ATOMIC, m_listAtomic)
    DDX_Control(pDX, IDC_BT_DELETE, m_btDelete)
    DDX_Control(pDX, IDC_BT_CLUMP_SAVE, m_btSave)
    DDX_Control(pDX, IDC_BT_CLUMP_SAVE_ALL, m_btSaveSplit)
    DDX_Control(pDX, IDC_CK_2SIDE, m_ck2Side)
    DDX_Control(pDX, IDC_CK_2SIDE_EDGE, m_ck2SideEdge)
    DDX_Control(pDX, IDC_CHECK_ALPHA, m_ckAlphaTest)
    DDX_Control(pDX, IDC_CHECK_ALPHA2, m_ckAlpha)
    DDX_Control(pDX, IDC_CHECK_ALPHA3, m_ckRender2Side)
    DDX_Control(pDX, IDC_CHECK_EMBLEM_MARK, m_ckEmblemMark)
    DDX_Control(pDX, IDC_CHECK_COLLISION, m_ckCollision)
    DDX_Control(pDX, IDC_BT_SAVECLUMP, m_btSaveClump)
    DDX_Control(pDX, IDC_CHECK_NOT_VISIBLE, m_ckNotVisible)
    DDX_Control(pDX, IDC_CHECK_DECAL_VISIBLE, m_ckDecalVisible)
    DDX_Control(pDX, IDC_CHECK_SHADOWMAP, m_ckShadowMap)
    DDX_Control(pDX, IDC_COMBO1, m_cbShadowMapResolution)
    DDX_Control(pDX, IDC_ED_FRUSTUM, m_EdFrustum)
    DDX_Control(pDX, IDC_STT_FRUSTUM, m_sttFrustum)
    DDX_Control(pDX, IDC_CHECK_CAMERA_COLLISION, m_ckCameraCollision)
    DDX_Control(pDX, IDC_EDIT_ENVMAP, m_edEnvMap)
    DDX_Control(pDX, IDC_CB_ENV, m_cbEnv)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_EN_CHANGE(arg0, OnEnChangeEditClumpName):
            def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListAtomic):
                def ON_BN_CLICKED(arg0, OnBnClickedBtDelete):
                    def ON_BN_CLICKED(arg0, OnBnClickedBtClumpSave):
                        def ON_BN_CLICKED(arg0, OnBnClickedBtClumpSaveAll):
                            def ON_BN_CLICKED(arg0, OnBnClickedCk2side):
                                def ON_BN_CLICKED(arg0, OnBnClickedCk2sideEdge):
                                    def ON_BN_CLICKED(arg0, OnBnClickedApplyToon):
                                        def ON_BN_CLICKED(arg0, OnBnClickedCheckAlpha):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckAlpha2):
                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckAlpha3):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckCollision):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedBtSaveclump):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckNotVisible):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckDecalVisible):
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckShadowmap):
                                                                        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCombo1):
                                                                            def ON_EN_CHANGE(arg0, OnEnChangeEdFrustum):
                                                                                def ON_BN_CLICKED(arg0, OnBnClickedCheckCameraCollision):
                                                                                    def ON_EN_CHANGE(arg0, OnEnChangeEditEnvmap):
                                                                                        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeCbEnv):
                                                                                            def ON_BN_CLICKED(arg0, OnBnClickedCheckEmblemMark):
                                                                                                def END_MESSAGE_MAP():


                                                                                                    # CClumpPane diagnostics

                                                                                                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                                                    def AssertValid(self) -> None:
                                                                                                        CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CClumpPane message handlers
def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    m_editClumpName.EnableFileBrowseButton(None, "Clump File (*.dff)|*.dff||")

    m_edEnvMap.EnableFileBrowseButton(None, "Texture File (*.dds) | *.dds||")

    SetResize(IDC_EDIT_CLUMP_NAME, SZ_TOP_LEFT, SZ_TOP_RIGHT)
    SetResize(IDC_FRAME_ATOMIC, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_LIST_ATOMIC, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_BT_DELETE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_BT_SAVECLUMP, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_BT_CLUMP_SAVE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_BT_CLUMP_SAVE_ALL, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_STATIC_TOON, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CK_2SIDE, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CK_2SIDE_EDGE, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_BT_APPLY_TOON, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_STATIC_RENDER, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_ALPHA, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CHECK_ALPHA2, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CHECK_ALPHA3, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CHECK_EMBLEM_MARK, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CHECK_SHADOWMAP, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_STT_FRUSTUM, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_ED_FRUSTUM, SZ_BOTTOM_RIGHT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_ST_ENV_ATOMIC, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_ST_ENV_TEXTURE, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_CB_ENV, SZ_BOTTOM_RIGHT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_EDIT_ENVMAP, SZ_BOTTOM_RIGHT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_COMBO1, SZ_BOTTOM_RIGHT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_COLLISION, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_STATIC_COLLISION, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_NOT_VISIBLE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_DECAL_VISIBLE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_CAMERA_COLLISION, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)

    m_cbShadowMapResolution.AddString("64")
    m_cbShadowMapResolution.AddString("128")
    m_cbShadowMapResolution.AddString("256")
    m_cbShadowMapResolution.AddString("512")
    m_cbShadowMapResolution.SetItemData(0, 64)
    m_cbShadowMapResolution.SetItemData(1, 128)
    m_cbShadowMapResolution.SetItemData(2, 256)
    m_cbShadowMapResolution.SetItemData(3, 512)


def SetClump(self, pMTClump) -> None:
    USES_CONVERSION

    if m_pMTClump == pMTClump:
        return

    m_pMTClump = pMTClump

    if not pMTClump:
        m_listAtomic.ResetContent()
        m_editClumpName.SetWindowText("")
        SetEnable(False)
    else:
        m_bFlagSetModel = True
        m_editClumpName.SetWindowText((m_pMTClump.GetClumpName()))
        DisplayAtomics()
        SetEnable(True)

def SetEnable(self, bEnable) -> None:
    m_listAtomic.EnableWindow(bEnable)
    m_btSaveSplit.EnableWindow(bEnable)
    m_btSaveClump.EnableWindow(bEnable)


    # Atomic을 선택하기전까지 모든 버튼은 Disable 시켜둔다.
    m_btDelete.EnableWindow(bEnable)
    m_btSave.EnableWindow(bEnable)

    SetEnableAllButtons(False)

def SetEnableAllButtons(self, bEnable) -> None:
    m_ck2Side.EnableWindow(bEnable)
    if not bEnable:
        EnableApplyToon(False)
    m_ckAlphaTest.EnableWindow(bEnable)
    m_ckAlpha.EnableWindow(bEnable)
    m_ckRender2Side.EnableWindow(bEnable)
    m_ckEmblemMark.EnableWindow(bEnable)
    m_ckCollision.EnableWindow(bEnable)
    m_ckNotVisible.EnableWindow(bEnable)
    m_ckDecalVisible.EnableWindow(bEnable)
    m_ckShadowMap.EnableWindow(bEnable)
    m_ckCameraCollision.EnableWindow(bEnable)
    m_cbShadowMapResolution.EnableWindow(False)
    m_sttFrustum.EnableWindow(bEnable)
    m_EdFrustum.EnableWindow(bEnable)

def OnLoadClump(self, szClumpFileName) -> "RwBool":
    USES_CONVERSION

    if not szClumpFileName:
        return False

    pMTClump = CMTClump()
    if not pMTClump.Load(szClumpFileName):
        del pMTClump
        MessageBox("Clump Load Fail!")
        CModelToolApplication.GetInstance().SetEditChar(None)
        return False

    if m_pMTClump:
        m_pMTClump.SetVisible(False)

    m_pMTClump = pMTClump
    m_vMTClump.push_back(pMTClump)

    CModelToolApplication.GetInstance().SetAppMode(MT_MODE_CLUMP)
    CModelToolApplication.GetInstance().SetEditChar(None)
    GetSafeInstance(CMaterialPane).SetClump(m_pMTClump)

    DisplayAtomics()
    SetEnable(True)

    return True

def DisplayAtomics(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    m_listAtomic.ResetContent()
    m_pMTClump.ClearBB()

    m_cbEnv.ResetContent()
    m_cbEnv.AddString("")

    list vAtomicNames = m_pMTClump.GetAtomicNames()
    for i in range(0, vAtomicNames.size()):
        m_listAtomic.AddString((vAtomicNames[i]))
        m_cbEnv.AddString((vAtomicNames[i]))


    SetEnableAllButtons(False)

    # 환경맵 설정
    SetEnvMap()

def OnEnChangeEditClumpName(self) -> None:
    USES_CONVERSION

    # 다른클래스에서 텍스트를 바꾼 경우에는 모델을 로드하지 않는다.
    if m_bFlagSetModel:
        m_bFlagSetModel = False
    else:
        strClumpFileName: "CString" = None
        m_editClumpName.GetWindowText(strClumpFileName)

        if strClumpFileName != "":
            OnLoadClump((strClumpFileName))

def OnLbnSelchangeListAtomic(self) -> None:
    # ListBox의 Atomic을 선택햇을때 바운딩박스를 그려준다.
    USES_CONVERSION

    if not m_pMTClump:
        return

    m_pMTClump.ClearBB()

    # 처음엔 모든 체크 버튼을 UnCheck한다
    for i in range(0, CLUMP_CKBTN_CNT):
        m_bFlagCkBtn[i] = False
    m_ck2Side.SetCheck(BST_UNCHECKED)
    m_ck2SideEdge.SetCheck(BST_UNCHECKED)
    m_ckAlphaTest.SetCheck(BST_UNCHECKED)
    m_ckAlpha.SetCheck(BST_UNCHECKED)
    m_ckRender2Side.SetCheck(BST_UNCHECKED)
    m_ckEmblemMark.SetCheck(BST_UNCHECKED)
    m_ckCollision.SetCheck(BST_UNCHECKED)
    m_ckDecalVisible.SetCheck(BST_UNCHECKED)
    m_ckShadowMap.SetCheck(BST_UNCHECKED)
    m_ckCameraCollision.SetCheck(BST_UNCHECKED)

    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:

        m_btDelete.EnableWindow(True)
        m_btSave.EnableWindow(True)

        if m_bToon:
            m_ck2Side.EnableWindow(True)
            m_ck2SideEdge.EnableWindow(True)

        m_ckAlphaTest.EnableWindow(True)
        m_ckAlpha.EnableWindow(True)
        m_ckRender2Side.EnableWindow(True)
        m_ckEmblemMark.EnableWindow(True)
        m_ckCollision.EnableWindow(True)
        m_ckCameraCollision.EnableWindow(True)
        m_cbEnv.EnableWindow(True)
        m_edEnvMap.EnableWindow(True)

        # enabled again for an atomic without toon data
        EnableApplyToon(False)

        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]

            m_listAtomic.GetText(arrIndex[i], szAtomicName)
            m_pMTClump.CreateBB((szAtomicName))
            OnSetCheckButtons(szAtomicName)

        del arrIndex

    else:
        m_btDelete.EnableWindow(False)
        m_btSave.EnableWindow(False)
        SetEnableAllButtons(False)

def OnSetCheckButtons(self, szAtomicName) -> None:
    USES_CONVERSION

    if not szAtomicName or not m_pMTClump:
        return

    pAtomic = m_pMTClump.GetAtomicByName((szAtomicName))
    if not pAtomic:
        return

    # Toon 이 적용되어있는지 Check 한다.
    g = None
    g = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
    if g == None:
        # no toon data yet: Apply Toon gives it some, the flags come after
        m_ck2Side.EnableWindow(False)
        m_ck2SideEdge.EnableWindow(False)
        EnableApplyToon(True)
    else:
        m_ck2Side.EnableWindow(True)
        m_ck2SideEdge.EnableWindow(True)

    flag = RpNtlAtomicGetFlag(pAtomic)
    nCk2Side = m_ck2Side.GetCheck()
    nCk2SideEdge = m_ck2SideEdge.GetCheck()
    nCkAlphaTest = m_ckAlphaTest.GetCheck()
    nCkAlpha = m_ckAlpha.GetCheck()
    nCkRender2Side = m_ckRender2Side.GetCheck()
    nCkEmblemMark = m_ckEmblemMark.GetCheck()
    nCkCollision = m_ckCollision.GetCheck()
    #int nCkCameraCollision = m_ckCameraCollision.GetCheck();

    if flag & NTL_TOON_NOT_EDGE:
        if m_bFlagCkBtn[0] == False:
            m_ck2Side.SetCheck(BST_CHECKED)
    elif nCk2Side == BST_CHECKED:
        m_ck2Side.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[0] = True

    if flag & NTL_TOON_DETAIL_EDGE:
        if m_bFlagCkBtn[1] == False:
            m_ck2SideEdge.SetCheck(BST_CHECKED)
    elif nCk2SideEdge == BST_CHECKED:
        m_ck2SideEdge.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[1] = True

    if flag & NTL_ALPHATEST:
        if m_bFlagCkBtn[2] == False:
            m_ckAlphaTest.SetCheck(BST_CHECKED)
    elif nCkAlphaTest == BST_CHECKED:
        m_ckAlphaTest.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[2] = True

    if flag & NTL_ALPHA:
        if m_bFlagCkBtn[3] == False:
            m_ckAlpha.SetCheck(BST_CHECKED)
    elif nCkAlpha == BST_CHECKED:
        m_ckAlpha.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[3] = True

    if flag & NTL_TWOSIDE:
        if m_bFlagCkBtn[4] == False:
            m_ckRender2Side.SetCheck(BST_CHECKED)
    elif nCkRender2Side == BST_CHECKED:
        m_ckRender2Side.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[4] = True

    if flag & NTL_COLLISION:
        if m_bFlagCkBtn[5] == False:
            m_ckCollision.SetCheck(BST_CHECKED)
    elif nCkCollision == BST_CHECKED:
        m_ckCollision.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[5] = True

    if flag & NTL_CAMERA_COLLISION:
        if m_bFlagCkBtn[6] == False:
            m_ckCameraCollision.SetCheck(BST_CHECKED)
    elif nCkCollision == BST_CHECKED:
        m_ckCameraCollision.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[6] = True

    if flag & NTL_EMBLEM_MARK:
        if m_bFlagCkBtn[7] == False:
            m_ckEmblemMark.SetCheck(BST_CHECKED)
    elif nCkEmblemMark == BST_CHECKED:
        m_ckEmblemMark.SetCheck(BST_UNCHECKED)
        m_bFlagCkBtn[7] = True

    if flag & NTL_NOT_VISIBLE:
        m_ckNotVisible.SetCheck(True)

        SetEnableAllButtons(False)
        m_ckNotVisible.EnableWindow(True)
    else:
        m_ckNotVisible.SetCheck(False)

        SetEnableAllButtons(True)

    if flag & NTL_DECAL_VISIBLE:
        m_ckDecalVisible.SetCheck(True)
    else:
        m_ckDecalVisible.SetCheck(False)

    if flag & NTL_SHADOW_MAP:
        m_ckShadowMap.SetCheck(True)
        m_cbShadowMapResolution.EnableWindow(True)
        SetShadowMapSize(szAtomicName)
    else:
        m_ckShadowMap.SetCheck(False)
        m_cbShadowMapResolution.EnableWindow(False)
        m_cbShadowMapResolution.SelectString(0, "0")

    # Frustum Scale
    fFrustumScale = RpNtlAtomicGetUserDatReal(pAtomic)
    strFrustumScale: "CString" = None
    strFrustumScale.Format("%.3f", fFrustumScale)
    m_EdFrustum.SetWindowText(strFrustumScale)


def OnBnClickedBtDelete(self) -> None:
    if not m_pMTClump:
        return

    USES_CONVERSION


    # 선택되지 않은 Atomic을 골라서 삭제한다.
    vDeleteItems: "list" = None
    nCount = m_listAtomic.GetSelCount()
    nTotalCount = m_listAtomic.GetCount()
    if nCount > 0:
        for i in range(0, nTotalCount):
            if m_listAtomic.GetSel(i) <= 0:
                szAtomicName = [0,]
                m_listAtomic.GetText(i, szAtomicName)
                retBool = m_pMTClump.RemoveAtomic((szAtomicName))
                if retBool == False:
                    MessageBox("Atomic Remove Error!", szAtomicName)
                else:
                    vDeleteItems.push_back(szAtomicName)

        for i in range(0, vDeleteItems.size()):
            nIndex = m_listAtomic.FindString(0, vDeleteItems[i])
            m_listAtomic.DeleteString(nIndex)

        #m_pCharacter->UpdateClumpInfo();

def OnBnClickedBtClumpSave(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    SaveEnvMap()

    # 선택한 Atomic들만 Save한다.

    strClumpName = (m_pMTClump.GetClumpName())

    szOpenFilter = "Clump File (*.dff)|*.dff||"
    CFileDialog fileDlg(False, "dff", strClumpName, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szOpenFilter)

    if fileDlg.DoModal() == IDOK:
        strFileName = fileDlg.GetPathName()

        OnBnClickedBtDelete()

        retBool = m_pMTClump.Save((strFileName))
        if retBool == False:
            MessageBox("Clump File Save Fail")

        if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_CLUMP:
            # 파츠를 Save후 원래 모델을 다시 로드한다.
            m_pMTClump.Load((strClumpName))
            DisplayAtomics()

def OnBnClickedBtClumpSaveAll(self) -> None:
    USES_CONVERSION
    # 모든 파츠를 저장한다.
    if not m_pMTClump:
        return

    SaveEnvMap()

    strFileName = (m_pMTClump.GetClumpName())
    strFileName = strFileName.MakeUpper()
    strFileName.Replace(".DFF", "_")

    for i in range(0, m_listAtomic.GetCount()):
        m_listAtomic.SetSel(i)
        strSaveFileName = strFileName
        strAtomicName: "CString" = None
        m_listAtomic.GetText(i, strAtomicName)
        strSaveFileName += strAtomicName
        strSaveFileName += ".DFF"

        OnBnClickedBtDelete()
        m_pMTClump.Save((strSaveFileName))

        m_pMTClump.Load(m_pMTClump.GetClumpName())
        m_listAtomic.SetSel(-1, False)


    MessageBox("All Split Parts Save Success")

def SetChangeAtomicFlag(self, eFlag, bEnable) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]
            m_listAtomic.GetText(arrIndex[i], szAtomicName)
            m_pMTClump.SetAtomicFlag(eFlag, (szAtomicName), bEnable)

            # Flag에 따른 추가 작업
            match eFlag:
                case NTL_COLLISION:  # Collision Tree를 빌드한다.
                    m_pMTClump.CollisionDataBuild((szAtomicName))
                break
                case NTL_SHADOW_MAP:  # 설정된 멀티텍스쳐의 크기를 설정한다.
                    if bEnable:
                        SetShadowMapSize(szAtomicName)
                else:
                    m_cbShadowMapResolution.SelectString(-1, "0")

        del arrIndex

def OnBnClickedCk2side(self) -> None:
    USES_CONVERSION
    if not m_pMTClump:
        return

    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            strAtomicName: "CString" = None
            m_listAtomic.GetText(arrIndex[i], strAtomicName)
            if m_ck2Side.GetCheck():
                m_pMTClump.SetAtomicFlag(NTL_TOON_NOT_EDGE, (strAtomicName), True)
                m_ck2SideEdge.SetCheck(BST_UNCHECKED)
                m_pMTClump.SetAtomicFlag(NTL_TOON_DETAIL_EDGE, (strAtomicName), False)
            else:
                m_pMTClump.SetAtomicFlag(NTL_TOON_NOT_EDGE, (strAtomicName), False)

            # the render callback follows the toon flags, the change shows at once
            m_pMTClump.ApplyToonFlags(m_pMTClump.GetAtomicByName((strAtomicName)))

        del arrIndex

def OnBnClickedCk2sideEdge(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            strAtomicName: "CString" = None
            m_listAtomic.GetText(arrIndex[i], strAtomicName)
            if m_ck2SideEdge.GetCheck():
                m_pMTClump.SetAtomicFlag(NTL_TOON_DETAIL_EDGE, (strAtomicName), True)
                m_ck2Side.SetCheck(BST_UNCHECKED)
                m_pMTClump.SetAtomicFlag(NTL_TOON_NOT_EDGE, (strAtomicName), False)
            else:
                m_pMTClump.SetAtomicFlag(NTL_TOON_DETAIL_EDGE, (strAtomicName), False)

            # the render callback follows the toon flags, the change shows at once
            m_pMTClump.ApplyToonFlags(m_pMTClump.GetAtomicByName((strAtomicName)))

        del arrIndex

def EnableApplyToon(self, bEnable) -> None:
    pButton = GetDlgItem(IDC_BT_APPLY_TOON)
    if pButton:
        pButton.EnableWindow(bEnable)

def OnBnClickedApplyToon(self) -> None:
    if not m_pMTClump:
        return

    nCount = m_listAtomic.GetSelCount()
    if nCount <= 0:
        return

    arrIndex = int[nCount]
    m_listAtomic.GetSelItems(nCount, arrIndex)

    nFailed = 0
    for i in range(0, nCount):
        strAtomicName: "CString" = None
        m_listAtomic.GetText(arrIndex[i], strAtomicName)
        if not m_pMTClump.EnableToon(m_pMTClump.GetAtomicByName((strAtomicName))):
            nFailed += 1

    del arrIndex

    if nFailed:
        MessageBox("Some atomics could not get toon data.", None, MB_ICONWARNING)

    # the toon flags can be set now; Save Clump keeps the toon in the dff
    OnLbnSelchangeListAtomic()

def OnBnClickedCheckAlpha(self) -> None:
    SetChangeAtomicFlag(NTL_ALPHATEST, m_ckAlphaTest.GetCheck())

def OnBnClickedCheckAlpha2(self) -> None:
    SetChangeAtomicFlag(NTL_ALPHA, m_ckAlpha.GetCheck())

def OnBnClickedCheckAlpha3(self) -> None:
    # 2Side 설정 (Toon 말고 일반)
    SetChangeAtomicFlag(NTL_TWOSIDE, m_ckRender2Side.GetCheck())

def OnBnClickedCheckEmblemMark(self) -> None:
    SetChangeAtomicFlag(NTL_EMBLEM_MARK, m_ckEmblemMark.GetCheck())

#
# Collision 설정
def OnBnClickedCheckCollision(self) -> None:
    SetChangeAtomicFlag(NTL_COLLISION, m_ckCollision.GetCheck())

# Not Visible 버튼을 체크했을때
def OnBnClickedCheckNotVisible(self) -> None:
    SetChangeAtomicFlag(NTL_NOT_VISIBLE, m_ckNotVisible.GetCheck())

def OnBnClickedCheckDecalVisible(self) -> None:
    SetChangeAtomicFlag(NTL_DECAL_VISIBLE, m_ckDecalVisible.GetCheck())

def OnBnClickedCheckShadowmap(self) -> None:
    SetChangeAtomicFlag(NTL_SHADOW_MAP, m_ckShadowMap.GetCheck())
    m_cbShadowMapResolution.EnableWindow(m_ckShadowMap.GetCheck())


# Camera Collision 체크 박스가 클릭 되었을때
def OnBnClickedCheckCameraCollision(self) -> None:
    SetChangeAtomicFlag(NTL_CAMERA_COLLISION, m_ckCameraCollision.GetCheck())

def OnCbnSelchangeCombo1(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    nCurSel = m_cbShadowMapResolution.GetCurSel()
    uiSize = m_cbShadowMapResolution.GetItemData(nCurSel)
    if uiSize == 0:
        return

    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]
            m_listAtomic.GetText(arrIndex[i], szAtomicName)
            RpNtlAtomicSetUserDatU16(m_pMTClump.GetAtomicByName((szAtomicName)), uiSize)

        del arrIndex


def Render(self) -> None:
    if not m_pMTClump:
        return

    # 선택된 Atomic들의 BB를 Render한다.
    RenderAtomicBB()


def RenderAtomicBB(self) -> None:
    if not m_pMTClump:
        return

    m_pMTClump.RenderAtomicBB()

def DisplayInfo(self, pCharSet) -> None:
    if not m_pMTClump or not pCharSet:
        return

    m_pMTClump.DisplayInfo(pCharSet)

def OnBnClickedBtSaveclump(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    SaveEnvMap()

    strMsg: "CString" = None
    if m_pMTClump.Save(m_pMTClump.GetClumpName()):
        strMsg.Format("[%s]\n Clump Save Complete", (m_pMTClump.GetClumpName()))
        MessageBox(strMsg, None, MB_ICONINFORMATION)
    else:
        strMsg.Format("[%s]\n Clump Save Fail", (m_pMTClump.GetClumpName()))
        MessageBox(strMsg, None, MB_ICONERROR)

def SetShadowMapSize(self, szAtomicName) -> None:
    USES_CONVERSION

    uiSize = RpNtlAtomicGetUserDatU16(m_pMTClump.GetAtomicByName((szAtomicName)))
    if uiSize <= 0:
        # 값이 설정되어 있지 않으면 디폴트로 256을 설정한다.
        uiSize = 256
        RpNtlAtomicSetUserDatU16(m_pMTClump.GetAtomicByName((szAtomicName)), uiSize)

    strSize: "CString" = None
    strSize.Format("%d", uiSize)
    m_cbShadowMapResolution.SelectString(-1, strSize)

def OnEnChangeEdFrustum(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    strFrustumScale: "CString" = None
    m_EdFrustum.GetWindowText(strFrustumScale)
    fFrustumScale = atof(strFrustumScale)
    nCount = m_listAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]
            m_listAtomic.GetText(arrIndex[i], szAtomicName)
            RpNtlAtomicSetUserDatReal(m_pMTClump.GetAtomicByName((szAtomicName)), fFrustumScale)
        del arrIndex


def OnEnChangeEditEnvmap(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnCbnSelchangeCbEnv(self) -> None:
    pass  # TODO(snake): port the rest of this


def SetEnvMap(self) -> None:
    USES_CONVERSION

    pAtomic = Helper_GetEnvMapAtomic(m_pMTClump.GetClump())
    if not pAtomic:
        m_edEnvMap.SetWindowText("")
        return

    pUserData = RpGeometryGetUserDataArray(RpAtomicGetGeometry(pAtomic), 0)
    chBuffer = RpUserDataArrayGetString(pUserData, 0)
    m_cbEnv.SelectString(-1, (chBuffer))
    m_cbEnv.EnableWindow(True)

    uiTexName = RpNtlAtomicGetEnvTexName(pAtomic)
    strTexName: "CString" = None
    strTexName.Format("%d", uiTexName)
    m_edEnvMap.SetWindowText(strTexName)
    m_edEnvMap.EnableWindow(True)

    pCharacter = CModelToolApplication.GetInstance().GetEditChar()
    if pCharacter:
        .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())
        szEnvMap = uiTexName > 0 ? (strTexName) : None
        pCharacter.SetEnvMap(szEnvMap)

def SaveEnvMap(self) -> None:
    USES_CONVERSION

    strEnvAtomicName: "CString" = None
    m_cbEnv.GetWindowText(strEnvAtomicName)

    CString strPath, strAtomicName, strEnvTex
    m_edEnvMap.GetWindowText(strPath)
    m_cbEnv.GetWindowText(strAtomicName)
    if strAtomicName.GetLength() <= 0:
        return

    if strPath.Find(".dds") > 0:
        szDrive = [0,]
        szDir = [0,]
        szFileName = [0,]
        szExt = [0,]

        _splitpath_s(strPath, szDrive, szDir, szFileName, szExt)
        strEnvTex = szFileName
    else:
        strEnvTex = strPath

    uiTexture = atoi(strEnvTex)
    if uiTexture > 0:
        # 기존에 설정된게 있으면 지워야 한다.
        pAtomic = Helper_GetEnvMapAtomic(m_pMTClump.GetClump())
        if pAtomic:
            m_pMTClump.SetAtomicFlag(NTL_ENVMAP_TEX, pAtomic, False)

        pAtomicNew = m_pMTClump.GetAtomicByName((strAtomicName))
        m_pMTClump.SetAtomicFlag(NTL_ENVMAP_TEX, pAtomicNew, True)
        RpNtlAtomicSetEnvTexName(pAtomicNew, uiTexture)

    SetEnvMap()

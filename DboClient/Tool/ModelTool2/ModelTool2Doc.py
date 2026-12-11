# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ModelTool2Doc.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ModelTool2Doc.cpp` (398 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelTool2Doc.cpp : implementation of the CModelTool2Doc class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from ModelTool2Doc import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CModelTool2Doc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_COMMAND(arg0, OnViewViewbbox):
            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewbbox):
                def ON_COMMAND(arg0, OnViewViewworld):
                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewworld):
                        def ON_COMMAND(arg0, OnViewViewwireframe):
                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewwireframe):
                                def ON_COMMAND(arg0, OnViewViewheirarchy):
                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewheirarchy):
                                        def ON_COMMAND(arg0, OnCameraLeftview):
                                            def ON_COMMAND(arg0, OnCameraFrontview):
                                                def ON_COMMAND(arg0, OnCameraTopview):
                                                    def ON_COMMAND(arg0, OnCameraBottomview):
                                                        def ON_COMMAND(arg0, OnCameraRearview):
                                                            def ON_COMMAND(arg0, OnCameraRightview):
                                                                def ON_COMMAND(arg0, OnViewViewtoonedge):
                                                                    #    ON_UPDATE_COMMAND_UI(ID_VIEW_VIEWTOONEDGE, &CModelTool2Doc::OnUpdateViewViewtoonedge)
                                                                    def ON_COMMAND(arg0, OnToolbarCamraicon):
                                                                        def ON_COMMAND(arg0, OnToolbarThicknessicon):
                                                                            def ON_COMMAND(arg0, OnOptionHiteffect):
                                                                                def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionHiteffect):
                                                                                    def ON_COMMAND(arg0, OnOptionCollisionmesh):
                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionCollisionmesh):
                                                                                            def ON_COMMAND(arg0, OnItemgradeeffectNone):
                                                                                                def ON_COMMAND(arg0, OnItemgradeeffect1):
                                                                                                    def ON_COMMAND(arg0, OnItemgradeeffect2):
                                                                                                        def ON_COMMAND(arg0, OnItemgradeeffect3):
                                                                                                            def ON_COMMAND(arg0, OnItemgradeeffect4):
                                                                                                                def ON_COMMAND(arg0, OnOptionGlowfilter):
                                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionGlowfilter):
                                                                                                                        def ON_COMMAND(arg0, OnOptionBlurfilter):
                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionBlurfilter):
                                                                                                                                def ON_COMMAND(arg0, OnOptionFramefix):
                                                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionFramefix):
                                                                                                                                        def ON_COMMAND(arg0, OnFileConvertbinary):
                                                                                                                                            def ON_COMMAND(arg0, OnFileConvertencryptbinary):
                                                                                                                                                def ON_COMMAND(arg0, OnCameraFreecamera):
                                                                                                                                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateCameraFreecamera):
                                                                                                                                                        def ON_COMMAND(arg0, OnOptionCameradistancealpha):
                                                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionCameradistancealpha):
                                                                                                                                                                def ON_COMMAND(arg0, OnFileUpdatepropertydata):
                                                                                                                                                                    def ON_COMMAND(arg0, OnOptionCamerashakedisable):
                                                                                                                                                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateOptionCamerashakedisable):
                                                                                                                                                                            def END_MESSAGE_MAP():


                                                                                                                                                                                # CModelTool2Doc construction/destruction

                                                                                                                                                                                def __init__(self):
                                                                                                                                                                                    pass  # TODO(snake): port the rest of this
                                                                                                                                                                                    # TODO: add one-time construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: add reinitialization code here
    # (SDI documents will reuse this document)

    return True




# CModelTool2Doc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: add storing code here
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: add loading code here


# CModelTool2Doc diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CModelTool2Doc commands

def OnViewViewbbox(self) -> None:
    bViewBBox = CModelToolApplication.GetInstance().GetBBoxView()
    CModelToolApplication.GetInstance().SetBBoxView(not bViewBBox)

def OnUpdateViewViewbbox(self, pCmdUI) -> None:
    bViewBBox = CModelToolApplication.GetInstance().GetBBoxView()
    pCmdUI.SetCheck(bViewBBox)

def OnViewViewworld(self) -> None:
    bView = CModelToolApplication.GetInstance().GetWorldView()
    CModelToolApplication.GetInstance().SetWorldView(not bView)

def OnUpdateViewViewworld(self, pCmdUI) -> None:
    bView = CModelToolApplication.GetInstance().GetWorldView()
    pCmdUI.SetCheck(bView)

def OnViewViewwireframe(self) -> None:
    bView = CModelToolApplication.GetInstance().GetWireView()
    CModelToolApplication.GetInstance().SetWireView(not bView)

def OnUpdateViewViewwireframe(self, pCmdUI) -> None:
    bView = CModelToolApplication.GetInstance().GetWireView()
    pCmdUI.SetCheck(bView)

def OnViewViewheirarchy(self) -> None:
    bView = CModelToolApplication.GetInstance().GetHierarchyView()
    CModelToolApplication.GetInstance().SetHierarchyView(not bView)

def OnUpdateViewViewheirarchy(self, pCmdUI) -> None:
    bView = CModelToolApplication.GetInstance().GetHierarchyView()
    pCmdUI.SetCheck(bView)

def OnViewViewtoonedge(self) -> None:
    bView = CModelToolApplication.GetInstance().GetToonView()
    CModelToolApplication.GetInstance().SetToonView(not bView)

#void CModelTool2Doc::OnUpdateViewViewtoonedge(CCmdUI *pCmdUI)
#{
#    BOOL bView = CModelToolApplication::GetInstance()->GetToonView();
#    pCmdUI->SetCheck(bView);
#}

def SetTitle(self, lpszTitle) -> None:

    CDocument.SetTitle(MT_WINDOW_NAME)

def OnCameraLeftview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetLeftView()

def OnCameraFrontview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetFrontView()

def OnCameraTopview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetTopView()

def OnCameraBottomview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetBottomView()

def OnCameraRearview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetRearView()

def OnCameraRightview(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    pCamera = CModelToolApplication.GetInstance().GetCamera()
    pCamera.SetRightView()

def OnToolbarCamraicon(self) -> None:
    # the icon labels the box beside it
    (AfxGetMainWnd()).FocusToolBarEdit(ID_TOOL_CAMERA_SENSE)

def OnToolbarThicknessicon(self) -> None:
    (AfxGetMainWnd()).FocusToolBarEdit(ID_TOOL_THICKNESS)

def OnOptionHiteffect(self) -> None:
    bView = CModelToolApplication.GetInstance().GetHitEffect()
    GetSafeInstance(CModelToolApplication).SetHitEffect(not bView)

def OnUpdateOptionHiteffect(self, pCmdUI) -> None:
    bView = CModelToolApplication.GetInstance().GetHitEffect()
    pCmdUI.SetCheck(bView)

def OnOptionCollisionmesh(self) -> None:
    bView = CModelToolApplication.GetInstance().GetObjectCollisionMesh()
    GetSafeInstance(CModelToolApplication).SetObjectCollisionMesh(not bView)

def OnUpdateOptionCollisionmesh(self, pCmdUI) -> None:
    bView = CModelToolApplication.GetInstance().GetObjectCollisionMesh()
    pCmdUI.SetCheck(bView)

def OnItemgradeeffectNone(self) -> None:
    CModelToolApplication.GetInstance().SetItemGrade(ITEM_GRADE_NONE)

def OnItemgradeeffect1(self) -> None:
    CModelToolApplication.GetInstance().SetItemGrade(ITEM_GRADE_1)

def OnItemgradeeffect2(self) -> None:
    CModelToolApplication.GetInstance().SetItemGrade(ITEM_GRADE_2)

def OnItemgradeeffect3(self) -> None:
    CModelToolApplication.GetInstance().SetItemGrade(ITEM_GRADE_3)

def OnItemgradeeffect4(self) -> None:
    CModelToolApplication.GetInstance().SetItemGrade(ITEM_GRADE_4)

def OnOptionGlowfilter(self) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableGlowFilter()
    CModelToolApplication.GetInstance().SetEnableGlowFilter(not bEnable)

def OnUpdateOptionGlowfilter(self, pCmdUI) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableGlowFilter()
    pCmdUI.SetCheck(bEnable)

def OnOptionBlurfilter(self) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableBlurFilter()
    CModelToolApplication.GetInstance().SetEnableBlurFilter(not bEnable)

def OnUpdateOptionBlurfilter(self, pCmdUI) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableBlurFilter()
    pCmdUI.SetCheck(bEnable)

def OnOptionFramefix(self) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableFrameFix()
    CModelToolApplication.GetInstance().SetEnableFrameFix(not bEnable)

def OnUpdateOptionFramefix(self, pCmdUI) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableFrameFix()
    pCmdUI.SetCheck(bEnable)

def OnFileConvertbinary(self) -> None:
    m_dlgConvert.m_eType = CConvertingDlg.CONVERT_BIN
    m_dlgConvert.DoModal()

def OnFileConvertencryptbinary(self) -> None:
    m_dlgConvert.m_eType = CConvertingDlg.CONVERT_ENC_BIN
    m_dlgConvert.DoModal()

def OnCameraFreecamera(self) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    bEnable = CModelToolApplication.GetInstance().GetCamera().GetEnableFreeCamera()
    CModelToolApplication.GetInstance().GetCamera().SetEnableFreeCamera(not bEnable)

def OnUpdateCameraFreecamera(self, pCmdUI) -> None:
    if CModelToolApplication.GetInstance().GetCamera() == None:
        return

    bEnable = CModelToolApplication.GetInstance().GetCamera().GetEnableFreeCamera()
    pCmdUI.SetCheck(bEnable)

def OnOptionCameradistancealpha(self) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableCameraDistAlpha()
    CModelToolApplication.GetInstance().SetEnableCameraDistAlpha(not bEnable)

def OnUpdateOptionCameradistancealpha(self, pCmdUI) -> None:
    bEnable = CModelToolApplication.GetInstance().GetEnableCameraDistAlpha()
    pCmdUI.SetCheck(bEnable)

def OnFileUpdatepropertydata(self) -> None:
    m_dlgConvert.m_eType = CConvertingDlg.CONVERT_UPDATE_PROP
    m_dlgConvert.DoModal()

def OnOptionCamerashakedisable(self) -> None:
    bEnable = CModelToolApplication.GetInstance().GetCameraShakeDisable()
    CModelToolApplication.GetInstance().SetCameraShakeDisable(not bEnable)

def OnUpdateOptionCamerashakedisable(self, pCmdUI) -> None:
    bEnable = CModelToolApplication.GetInstance().GetCameraShakeDisable()
    pCmdUI.SetCheck(bEnable)

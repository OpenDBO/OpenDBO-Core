// MainFrm.h : interface of the CMainFrame class
//
#pragma once

#include "ViewDockPane.h"

class CMainFrame : public CFrameWndEx
{

protected: // create from serialization only
	CMainFrame();
	DECLARE_DYNCREATE(CMainFrame)

// Overrides
public:
	virtual BOOL PreCreateWindow(CREATESTRUCT& cs);
	virtual BOOL OnCmdMsg(UINT nID, int nCode, void* pExtra, AFX_CMDHANDLERINFO* pHandlerInfo);
	virtual BOOL PreTranslateMessage(MSG* pMsg);

// Implementation
public:
	virtual ~CMainFrame();
#ifdef _DEBUG
	virtual void AssertValid() const;
	virtual void Dump(CDumpContext& dc) const;
#endif

    void    SetVisibleNaviPane(BOOL bVisible);
    void    FillTreesFromData();                ///< once the property data is loaded: lists the models in the empty trees
    void    FocusToolBarEdit(UINT nID);         ///< puts the cursor in a box of the toolbar, its text selected

protected:
    /// the docking panes, one per pane view
    enum EPane
    {
        PANE_ANIMPLAY,
        PANE_BONEEDIT,
        PANE_LINKEFFECT,
        PANE_BBOX,
        PANE_CLUMP,
        PANE_MATERIAL,
        PANE_DUMMY,
        PANE_ANIMSET,
        PANE_ATTACKTYPE,
        PANE_PROPERTIES,
        PANE_ITEMVIEW,
        PANE_VEHICLEVIEW,
        PANE_TREEPC,
        PANE_TREEMOB,
        PANE_TREEOBJECT,
        PANE_TREENPC,
        PANE_TREEITEM,
        PANE_TREEVEHICLE,
        PANE_ENVMAP,
        PANE_NAVI,

        PANE_COUNT,
    };

    BOOL    CreateToolBars();
    BOOL    CreatePanes();
    void    DockPanes();
    CViewDockPane* FindPane(UINT nPaneID);
    void    ShowViewPane(UINT nPaneID, BOOL bShow);
    void    UpdateViewPaneCheck(UINT nPaneID, CCmdUI* pCmdUI);
    void    ApplyHeadSkinColor();
    void    ApplyBodySkinColor();
    void    ApplyTheme(UINT nThemeID);
    CTreeCtrl* GetOpenModelTree(CView** ppView);    ///< the model list on top of its tab group, with its pane view
    void    ApplyToonInk();                         ///< the outline thickness and color of the toolbar, to the shown models
    void    FindModel(BOOL bOpen);                  ///< shows (or opens) the next model of the open list that matches the search
    void    ToggleToolBar(CMFCToolBar& toolBar);

protected:  // control bar embedded members
    CMFCMenuBar             m_wndMenuBar;
	CMFCStatusBar           m_wndStatusBar;
    CMFCToolBar             m_wndToolBar;
    CMFCToolBar             m_wndToolBarToon;               ///< camera sensitivity, toon thickness and color
    CMFCToolBar             m_wndToolBarSkin;               ///< item view, head and body skin color
    CViewDockPane           m_aPane[PANE_COUNT];
    COLORREF                m_clrToonColor;                 ///< 설정할 Toon Color
    COLORREF                m_clrHeadSkinColor;             ///< 설정할 Head Skin Color
    COLORREF                m_clrBodySkinColor;             ///< 설정할 Body Skin Color
    UINT                    m_nThemeID;                     ///< ID_VIEW_THEME_* in use

// Generated message map functions
protected:
	afx_msg int OnCreate(LPCREATESTRUCT lpCreateStruct);
	afx_msg void OnClose();
	DECLARE_MESSAGE_MAP()
public:

    afx_msg void OnPaneAnimationplay();
    afx_msg void OnPaneAnimationset();
    afx_msg void OnUpdatePaneAnimationplay(CCmdUI *pCmdUI);
    afx_msg void OnUpdatePaneAnimationset(CCmdUI *pCmdUI);
    afx_msg void OnPaneAttacktype();
    afx_msg void OnUpdatePaneAttacktype(CCmdUI *pCmdUI);
    afx_msg void OnPaneBboxedit();
    afx_msg void OnUpdatePaneBboxedit(CCmdUI *pCmdUI);
    afx_msg void OnPaneBoneedit();
    afx_msg void OnUpdatePaneBoneedit(CCmdUI *pCmdUI);
    afx_msg void OnPaneClumpedit();
    afx_msg void OnUpdatePaneClumpedit(CCmdUI *pCmdUI);
    afx_msg void OnPaneEventproperties();
    afx_msg void OnUpdatePaneEventproperties(CCmdUI *pCmdUI);
    afx_msg void OnPaneMaterialedit();
    afx_msg void OnUpdatePaneMaterialedit(CCmdUI *pCmdUI);
    afx_msg void OnPanePctree();
    afx_msg void OnUpdatePanePctree(CCmdUI *pCmdUI);
    afx_msg void OnPaneMobTree();
    afx_msg void OnUpdatePaneMobTree(CCmdUI* pCmdUI);
    afx_msg void OnPaneObjecttree();
    afx_msg void OnUpdatePaneObjecttree(CCmdUI *pCmdUI);
    afx_msg void OnPaneDummymodel();
    afx_msg void OnUpdatePaneDummymodel(CCmdUI *pCmdUI);
    afx_msg void OnCameraSense();
    afx_msg void OnToonColor();
    afx_msg void OnToonThickness();
    afx_msg void OnPaneItemtreee();
    afx_msg void OnUpdatePaneItemtreee(CCmdUI *pCmdUI);
    afx_msg void OnPaneEnviromentmap();
    afx_msg void OnPaneItemview();
    afx_msg void OnUpdatePaneItemview(CCmdUI *pCmdUI);
    afx_msg void OnPaneNpctree();
    afx_msg void OnUpdatePaneNpctree(CCmdUI *pCmdUI);
    afx_msg void OnHeadSkinColor();
    afx_msg void OnBodySkinColor();
    afx_msg void OnPaneVehicleview();
    afx_msg void OnUpdatePaneVehicleview(CCmdUI *pCmdUI);
    afx_msg void OnUpdateToolBarControl(CCmdUI *pCmdUI);
    afx_msg void OnPaneVehicletree();
    afx_msg void OnUpdatePaneVehicletree(CCmdUI *pCmdUI);
    afx_msg void OnViewToolBarToon();
    afx_msg void OnUpdateViewToolBarToon(CCmdUI *pCmdUI);
    afx_msg void OnViewToolBarSkin();
    afx_msg void OnUpdateViewToolBarSkin(CCmdUI *pCmdUI);
    afx_msg void OnToolFind();
    afx_msg void OnToolFindFocus();
    afx_msg void OnViewTheme(UINT nID);
    afx_msg void OnUpdateViewTheme(CCmdUI *pCmdUI);
};

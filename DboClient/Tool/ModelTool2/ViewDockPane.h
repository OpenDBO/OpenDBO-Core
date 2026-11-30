#pragma once

/**
 * \ingroup ModelTool2
 * \brief Docking pane that holds one of the pane views
 *
 * The view is shown and hidden with the pane, so it gets WM_SHOWWINDOW when the pane opens or
 * its tab comes up.
 */
class CViewDockPane : public CDockablePane
{
    DECLARE_DYNAMIC(CViewDockPane)

public:
    CViewDockPane();

    /// the caption is the string resource of nID
    BOOL    Create(CFrameWnd* pFrame, UINT nID, CRuntimeClass* pViewClass, const CSize& size, DWORD dwAlign);

    CView*  GetView() const { return m_pView; }

protected:
    afx_msg int  OnCreate(LPCREATESTRUCT lpCreateStruct);
    afx_msg void OnSize(UINT nType, int cx, int cy);
    afx_msg void OnShowWindow(BOOL bShow, UINT nStatus);
    DECLARE_MESSAGE_MAP()

private:
    CFrameWnd*      m_pFrame;
    CRuntimeClass*  m_pViewClass;
    CView*          m_pView;
};

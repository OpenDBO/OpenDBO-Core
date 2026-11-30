#pragma once

#include <vector>

/// Where a corner of a control goes when the view grows: 0 keeps it, 1 moves it by the whole growth
struct SResizePoint
{
    float fX;
    float fY;
};

const SResizePoint SZ_TOP_LEFT      = { 0.0f, 0.0f };
const SResizePoint SZ_TOP_CENTER    = { 0.5f, 0.0f };
const SResizePoint SZ_TOP_RIGHT     = { 1.0f, 0.0f };
const SResizePoint SZ_MIDDLE_LEFT   = { 0.0f, 0.5f };
const SResizePoint SZ_MIDDLE_CENTER = { 0.5f, 0.5f };
const SResizePoint SZ_MIDDLE_RIGHT  = { 1.0f, 0.5f };
const SResizePoint SZ_BOTTOM_LEFT   = { 0.0f, 1.0f };
const SResizePoint SZ_BOTTOM_CENTER = { 0.5f, 1.0f };
const SResizePoint SZ_BOTTOM_RIGHT  = { 1.0f, 1.0f };

/**
 * \ingroup ModelTool2
 * \brief Form view whose controls follow its size, anchored with SetResize
 *
 * Below the size of the dialog template the controls stay where the template put them
 * and the view scrolls.
 */
class CResizeFormView : public CFormView
{
    DECLARE_DYNAMIC(CResizeFormView)

protected:
    explicit CResizeFormView(UINT nIDTemplate);

    /// moves the top left and bottom right corners of the control by those parts of the growth
    void SetResize(UINT nID, const SResizePoint& ptTopLeft, const SResizePoint& ptBottomRight);

    afx_msg void OnSize(UINT nType, int cx, int cy);
    virtual BOOL OnNotify(WPARAM wParam, LPARAM lParam, LRESULT* pResult);
    afx_msg HBRUSH OnCtlColor(CDC* pDC, CWnd* pWnd, UINT nCtlColor);
    afx_msg BOOL OnEraseBkgnd(CDC* pDC);
    DECLARE_MESSAGE_MAP()

private:
    struct SResizeItem
    {
        UINT            nID;
        SResizePoint    ptTopLeft;
        SResizePoint    ptBottomRight;
        CRect           rcTemplate;     ///< in the coordinates of the dialog template
    };

    void Reposition();

    std::vector<SResizeItem>    m_vecItems;
    CSize                       m_sizeTemplate;
};

#pragma once

#include <vector>

/**
 * \ingroup ToolUI
 * \brief Property grid items on top of the MFC property grid
 *
 * They keep the interface the panes were written against (ids, constraints, hidden items,
 * items under items), so a pane builds and reads its grid the same way as before.
 */

class CPropertyGridItem;

/// The choices of an item: a value per name for an enum, or just names for a combo
class CPropertyGridConstraints
{
public:
    explicit CPropertyGridConstraints(CPropertyGridItem* pItem) : m_pItem(pItem) {}

    void    AddConstraint(LPCTSTR szName, int nData = 0);
    void    RemoveAll();
    int     GetCount() const { return (int)m_vecConstraints.size(); }
    void    SetCurrent(int nIndex);                         ///< shows the constraint at that index
    void    Sort();                                         ///< by name

    LPCTSTR FindName(int nData) const;                      ///< NULL when no constraint has that value
    BOOL    FindData(const CString& strName, int& nData) const;

private:
    struct SConstraint
    {
        CString strName;
        int     nData;
    };

    CPropertyGridItem*          m_pItem;
    std::vector<SConstraint>    m_vecConstraints;
};

/// Text item, and the base of the other items. Also a category, or a composite value.
class CPropertyGridItem : public CMFCPropertyGridProperty
{
    DECLARE_DYNAMIC(CPropertyGridItem)

public:
    explicit CPropertyGridItem(const CString& strCaption, LPCTSTR szValue = _T(""));
    CPropertyGridItem(const CString& strGroupName, BOOL bValueList);   ///< a category, or a value made of its sub items

    /// the item, or NULL when it could not be added (it is deleted then)
    template<class TItem>
    TItem*  AddChildItem(TItem* pItem)
    {
        return AddChild(pItem) ? pItem : NULL;
    }

    virtual void SetID(UINT nID)    { SetData(nID); }
    UINT    GetID() const           { return (UINT)GetData(); }

    void    SetHidden(BOOL bHidden);
    BOOL    GetHidden() const       { return m_bHidden; }
    void    SetReadOnly(BOOL bReadOnly) { AllowEdit(!bReadOnly); }
    void    SetCaption(LPCTSTR szCaption) { SetName(szCaption); }
    void    Expand();
    void    Collapse();

    void    SetComboList(BOOL bAllowEdit);                  ///< the value comes from the constraints, typed too if allowed
    CPropertyGridConstraints* GetConstraints() { return &m_constraints; }

    CString GetString();
    void    SetString(LPCTSTR szValue);

protected:
    CPropertyGridItem(const CString& strCaption, const COleVariant& value);

    virtual void OnAddConstraint(LPCTSTR szName, int nData);
    virtual void OnRemoveAllConstraints();

    BOOL    AddChild(CPropertyGridItem* pItem);
    void    UpdateVisibility(BOOL bAdjustLayout);
    void    SplitCaption();                                 ///< "Name\nDescription" captions: the part after the line is the description
    void    SetValueFromButton(const CString& strValue);   ///< the value a button picked, sent to the pane like an edit

private:
    friend class CPropertyGridConstraints;

    CPropertyGridConstraints            m_constraints;
    BOOL                                m_bHidden;
    BOOL                                m_bNestedExpanded;
    CPropertyGridItem*                  m_pNestedOwner;     ///< the item this one was added under, when that is not a group
    std::vector<CPropertyGridItem*>     m_vecNested;
};

class CPropertyGridItemBool : public CPropertyGridItem
{
public:
    explicit CPropertyGridItemBool(const CString& strCaption, BOOL bValue = FALSE);

    BOOL    GetBool() const         { return GetValue().boolVal != VARIANT_FALSE; }
    void    SetBool(BOOL bValue);
};

class CPropertyGridItemEnum : public CPropertyGridItem
{
    DECLARE_DYNAMIC(CPropertyGridItemEnum)

public:
    explicit CPropertyGridItemEnum(const CString& strCaption, int nValue = 0);

    int     GetEnum() const         { return m_nValue; }
    void    SetEnum(int nValue);

protected:
    virtual BOOL TextToVar(const CString& strText);
    virtual void OnAddConstraint(LPCTSTR szName, int nData);

private:
    int     m_nValue;
};

class CPropertyGridItemNumber : public CPropertyGridItem
{
public:
    explicit CPropertyGridItemNumber(const CString& strCaption, long nValue = 0);

    long    GetNumber() const       { return GetValue().lVal; }
    void    SetNumber(long nValue)  { SetValue(COleVariant(nValue)); }
};

class CPropertyGridItemDouble : public CPropertyGridItem
{
public:
    explicit CPropertyGridItemDouble(const CString& strCaption, double fValue = 0.0, LPCTSTR szFormat = _T("%.2f"));

    double  GetDouble() const       { return GetValue().dblVal; }
    void    SetDouble(double fValue) { SetValue(COleVariant(fValue)); }

protected:
    virtual CString FormatProperty();

private:
    CString m_strFormat;
};

class CPropertyGridItemColor : public CPropertyGridItem
{
public:
    explicit CPropertyGridItemColor(const CString& strCaption, COLORREF clr = 0);

    COLORREF GetColor() const       { return m_clr; }
    void    SetColor(COLORREF clr);

protected:
    virtual void OnDrawValue(CDC* pDC, CRect rect);
    virtual void OnClickButton(CPoint point);
    virtual BOOL TextToVar(const CString& strText);

private:
    static CString ColorToString(COLORREF clr);

    COLORREF m_clr;
};

/// Bit flags, a check per constraint. A constraint of several bits checks them all.
class CPropertyGridItemFlags : public CPropertyGridItem
{
    DECLARE_DYNAMIC(CPropertyGridItemFlags)

public:
    explicit CPropertyGridItemFlags(const CString& strCaption, int nFlags = 0);

    virtual void SetID(UINT nID);
    int     GetFlags();
    void    SetFlags(int nFlags);

protected:
    class CFlagItem;
    friend class CFlagItem;

    virtual void OnAddConstraint(LPCTSTR szName, int nData);
    virtual void OnRemoveAllConstraints();
    virtual CString FormatProperty();

    void    OnFlagChanged(CFlagItem* pFlag);
    CFlagItem* GetFlagItem(int nIndex) const;
};

/// Whole number with spin arrows
class CCustomItemSpin : public CPropertyGridItemNumber
{
public:
    explicit CCustomItemSpin(const CString& strCaption, int nLower = 0, int nUpper = 100);

    void    SetRange(int nLower, int nUpper) { EnableSpinControl(TRUE, nLower, nUpper); }
};

/// Real number. The range was only for the spin arrows of the old grid, typed values never had a limit.
class CCustomItemSpinDouble : public CPropertyGridItemDouble
{
public:
    explicit CCustomItemSpinDouble(const CString& strCaption, LPCTSTR szFormat = _T("%.2f"), double /*fLower*/ = -100.0, double /*fUpper*/ = 100.0)
        : CPropertyGridItemDouble(strCaption, 0.0, szFormat) {}
};

/// A file path, picked with a file dialog
class CCustomItemFileBox : public CPropertyGridItem
{
public:
    explicit CCustomItemFileBox(const CString& strCaption, LPCTSTR szFilter = _T("All Files (*.*)|*.*||"));

protected:
    virtual void OnClickButton(CPoint point);

private:
    CString m_strFilter;
};

/// x, y (and z) as one value, each editable under it
class CCustomItemOffset : public CPropertyGridItem
{
public:
    enum EType
    {
        TYPE_XYZ,
        TYPE_XY,
    };

    explicit CCustomItemOffset(const CString& strCaption, EType eType = TYPE_XYZ);

    virtual void SetID(UINT nID);       ///< a change of x, y or z comes with the id of the offset
    void    SetOffset(float x, float y, float z = 0.0f);
    double  GetValueX() const       { return m_pItemX->GetDouble(); }
    double  GetValueY() const       { return m_pItemY->GetDouble(); }
    double  GetValueZ() const       { return m_pItemZ ? m_pItemZ->GetDouble() : 0.0; }

private:
    CPropertyGridItemDouble*    m_pItemX;
    CPropertyGridItemDouble*    m_pItemY;
    CPropertyGridItemDouble*    m_pItemZ;
};

/// The property grid of the panes
class CPropertyGrid : public CMFCPropertyGridCtrl
{
public:
    BOOL    Create(const RECT& rect, CWnd* pParentWnd, UINT nID);
    CPropertyGridItem* AddCategory(LPCTSTR szName);
};

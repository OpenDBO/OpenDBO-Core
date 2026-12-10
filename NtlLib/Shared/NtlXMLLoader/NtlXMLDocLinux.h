//*****************************************************************************
// NtlXMLDocLinux.h - CNtlXMLDoc on Linux (pugixml instead of MSXML/COM)
//
// Included by NtlXMLDoc.h when _WIN32 is not defined. Same public API as the
// Windows class; string parameters are const here because on Linux wide
// literals (NTL_W) are const char16_t arrays (non-const callers still work).
// Implementation and semantics notes: NtlXMLDocLinux.cpp, NtlXMLDomLinux.h.
//*****************************************************************************
#pragma once

#if !defined(_WIN32)

#include "NtlXMLDomLinux.h"

class CNtlXMLDoc
{
public:
	enum EMaxConstants
	{
		MAX_UNICODE_FILE_NAME_LENGTH = 128,
		MAX_UNICODE_XPATH_LENGTH = 128,
		MAX_ATTRIBUTE_NAME_IN_WCHAR = 1024
	};

public:
	CNtlXMLDoc(void);
	virtual ~CNtlXMLDoc(void);

	bool Create();
	bool Destroy();

protected:
	void Init();

public:
	// On failure *bstrErrorReasonString always receives a string (free it with SysFreeString) and
	// *lLineNumber the 1-based line of a parse error (0 when the file could not be read).
	bool Load(const WCHAR* pwszFileName, LONG* lLineNumber, BSTR* bstrErrorReasonString);
	bool Load(const WCHAR* pwszFileName);
	bool Load(const char* pszFileName);

	bool LoadXML(const char* szXMLBuffer);
	bool LoadXML(const WCHAR* wszXMLBuffer);

	IXMLDOMNode* SelectSingleNode(const WCHAR* pwszXPath);
	IXMLDOMNode* SelectSingleNode(const char* pszXPath);

	IXMLDOMNodeList* SelectNodeList(const WCHAR* pwszXPath);
	IXMLDOMNodeList* SelectNodeList(const char* pszXPath);

	bool GetTextWithAttributeName(IXMLDOMNode* pNode, const WCHAR* pwszAttributeName, WCHAR* pwszResultText, int nBufferSizeInWChars);
	bool GetTextWithAttributeName(IXMLDOMNode* pNode, const char* pszAttributeName, char* pszResultText, int nBufferSizeInBytes);

	bool GetDataWithXPath(const WCHAR* pwszXPath, WCHAR* pwszResultData, int nBufferSizeInWChars);
	bool GetDataWithXPath(const char* pszXPath, char* pszResultData, int nBufferSizeInBytes);

	IXMLDOMDocument* GetDocument(void);
	bool SetIndent(const WCHAR* szIndentFileName);		///< Windows: XSL pretty-print. Linux: not supported, returns false.

protected:
	bool LoadUtf8Buffer(const char* pData, size_t nBytes, LONG* lLineNumber, BSTR* bstrErrorReasonString);

	static DWORD m_dwNumberOfCreatedInstances;

	IXMLDOMDocument* m_pXMLDocument;

	bool m_bIsFileLoaded;
};

#endif // !_WIN32

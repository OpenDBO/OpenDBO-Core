#ifndef __SERVER_TQSONODE_ACTION_PROGRESSMESSAGE__
#define __SERVER_TQSONODE_ACTION_PROGRESSMESSAGE__


#include "ControlScriptNodeAction.h"

#include "NtlDirection.h" // enum ePROGRESS_MESSAGE_TYPE (forward-declared enum without underlying type is an MSVC extension)
#include "NtlTimeQuest.h" // enum eTIMEQUEST_PROGRESS_MESSAGE_TYPE (forward-declared enum without underlying type is an MSVC extension)

class CTQSNodeAction_ProgressMessage : public CControlScriptNodeAction
{

public:
	CTQSNodeAction_ProgressMessage(const char* lpszName);
	virtual ~CTQSNodeAction_ProgressMessage();


	virtual sPARAMETER_INFO*	GetParameterMap();

public:

	virtual bool				AddParam(CControlScriptNodeParam_Number* pNode);

	virtual bool				AddParam(CControlScriptNodeParam_String* pNode);


public:

	ePROGRESS_MESSAGE_TYPE		m_eProgressType;

	eTIMEQUEST_PROGRESS_MESSAGE_TYPE	m_eMessageType;

	BYTE						m_byMessageValue;

};


#endif

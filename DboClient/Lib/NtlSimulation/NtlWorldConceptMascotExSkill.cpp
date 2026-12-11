#include "precomp_ntlsimulation.h"
#include "NtlWorldConceptMascotExSkill.h"


CNtlWorldConceptMascotExSkill::CNtlWorldConceptMascotExSkill()
{
}

CNtlWorldConceptMascotExSkill::~CNtlWorldConceptMascotExSkill()
{
}

RwBool CNtlWorldConceptMascotExSkill::IsEnableAction(EAvatarAction eAction)
{
	switch (eAction)
	{
	case E_ACTION_CHANGE_CHANNEL:
	case E_ACTION_DRAGONBALL_SCRAMBLE_JOIN:
		return FALSE;
	default:
		break;
	}

	return TRUE;
}

void CNtlWorldConceptMascotExSkill::ChangeState(RwInt32 iState)
{
	CNtlWorldConceptController::ChangeState(iState);

	// removed as soon as the skill ends
	if (iState == WORLD_STATE_EXIT)
		CNtlWorldConceptController::ChangeState(WORLD_STATE_NONE);
}

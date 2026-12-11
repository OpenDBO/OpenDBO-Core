#pragma once

// simulation
#include "NtlWorldConceptController.h"

// tw: active while a mascot skill keeps a window open (remote sell, remote warehouse)
class CNtlWorldConceptMascotExSkill : public CNtlWorldConceptController
{
public:
	CNtlWorldConceptMascotExSkill();
	~CNtlWorldConceptMascotExSkill();

	virtual RwBool		IsEnableAction(EAvatarAction eAction);
	virtual void		ChangeState(RwInt32 iState);
};

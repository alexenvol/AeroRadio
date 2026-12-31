/* Scénarios de simulation pédagogique. À vérifier contre les publications officielles en vigueur avant usage pédagogique avancé. */
window.AERORADIO_SCENARIOS={
"vfr-fr":[
{id:"vfrfr-01",title:"Premier contact et intentions",level:"DÉBUTANT",context:"Au sol · Premier contact",hint:"Réponds avec ton indicatif, ta position et ton intention. Reste concis.",turns:[
{controller:"F-HABC, bonjour. Transmettez votre message.",expected:"« Bonjour, F-HABC, avion léger au parking, information reçue, je souhaite effectuer un vol local VFR. »",keywords:["f-habc","parking","vfr"],explain:"Le premier message identifie l'aéronef, sa position et l'objet de l'appel."},
{controller:"F-HABC, confirmez votre destination ou vos intentions.",expected:"« F-HABC, vol local dans le secteur, retour prévu sur le terrain. »",keywords:["f-habc","local"],explain:"Précise l'intention sans inventer d'autorisation ni de trajectoire."},
{controller:"F-HABC, bien reçu. Restez à l'écoute.",expected:"« F-HABC, je reste à l'écoute. »",keywords:["f-habc","écoute"],explain:"Termine par un collationnement bref et identifiable."}]},
{id:"vfrfr-02",title:"Demande de roulage",level:"DÉBUTANT",context:"Sol · Roulage",hint:"Indique ton indicatif, ta position et demande les instructions de roulage.",turns:[
{controller:"F-HABC, quel est votre message ?",expected:"« F-HABC, au parking, demande instructions de roulage pour un vol VFR local. »",keywords:["f-habc","parking","roulage"],explain:"La demande doit permettre d'identifier l'aéronef, sa position et son intention."},
{controller:"F-HABC, confirmez que vous avez compris l'instruction de roulage reçue.",expected:"« F-HABC, instruction de roulage reçue et comprise. »",keywords:["f-habc","roulage"],explain:"Le pilote collationne les éléments pertinents de l'instruction réelle. Cet exemple ne fournit aucune route de roulage."},
{controller:"F-HABC, maintenez l'écoute.",expected:"« F-HABC, je maintiens l'écoute. »",keywords:["f-habc","écoute"],explain:"Un collationnement bref évite toute ambiguïté."}]}
],
"vfr-en":[
{id:"vfren-01",title:"Initial call and intentions",level:"BEGINNER",context:"Ground · First contact",hint:"Give your callsign, position and intention in a concise first call.",turns:[
{controller:"G-ABCD, good morning. Pass your message.",expected:"« Good morning, G-ABCD, light aircraft parked on the apron, request a local VFR flight. »",keywords:["g-abcd","apron","vfr"],explain:"Identify the aircraft, its position and the purpose of the call."},
{controller:"G-ABCD, confirm your intentions.",expected:"« G-ABCD, local VFR flight, returning to this aerodrome. »",keywords:["g-abcd","local"],explain:"State your intention clearly; do not invent a clearance."},
{controller:"G-ABCD, roger. Stand by.",expected:"« G-ABCD, standing by. »",keywords:["g-abcd"],explain:"A short, clear acknowledgement is sufficient."}]},
{id:"vfren-02",title:"Taxi request",level:"BEGINNER",context:"Ground · Taxi",hint:"State your callsign and parking position, then request taxi instructions.",turns:[
{controller:"G-ABCD, say your request.",expected:"« G-ABCD, parked on the apron, request taxi instructions for a local VFR flight. »",keywords:["g-abcd","apron","taxi"],explain:"Keep the request concise and include your position."},
{controller:"G-ABCD, confirm you have understood the taxi instruction.",expected:"« G-ABCD, taxi instruction copied. »",keywords:["g-abcd","taxi"],explain:"In real operations, read back the specific elements required by the actual instruction."},
{controller:"G-ABCD, stand by.",expected:"« G-ABCD, standing by. »",keywords:["g-abcd"],explain:"Acknowledge and remain on frequency."}]}
],
"ifr-fr":[
{id:"ifrfr-01",title:"Demande de clairance IFR",level:"INTERMÉDIAIRE",context:"Sol · Départ IFR",hint:"Indique l'indicatif et la destination, puis demande la clairance IFR. N'invente ni route ni niveau.",turns:[
{controller:"F-HXYZ, transmettez votre demande de clairance.",expected:"« F-HXYZ, demande clairance IFR à destination de [destination], prêt à copier. »",keywords:["f-hxyz","clairance","ifr"],explain:"La clairance réelle, sa route et son niveau sont délivrés par l'ATC ; ne les improvise jamais."},
{controller:"F-HXYZ, êtes-vous prêt à copier ?",expected:"« F-HXYZ, prêt à copier. »",keywords:["f-hxyz","copier"],explain:"N'annonce être prêt à copier que si tu peux effectivement noter et vérifier la clairance."},
{controller:"F-HXYZ, relisez la clairance reçue.",expected:"« F-HXYZ, je collationne la clairance reçue : [reprendre exactement les éléments autorisés]. »",keywords:["f-hxyz","clairance"],explain:"Le collationnement doit reprendre les éléments réellement transmis. Aucun élément de cet exemple ne constitue une clairance."}]},
{id:"ifrfr-02",title:"Demander une clarification",level:"INTERMÉDIAIRE",context:"En route · Instruction ATC",hint:"Ne devine jamais un élément incertain. Demande une répétition ciblée.",turns:[
{controller:"F-HXYZ, confirmez que vous avez reçu et compris mon instruction.",expected:"« F-HXYZ, instruction reçue. Pour confirmation, pouvez-vous répéter le niveau autorisé ? »",keywords:["f-hxyz","répéter"],explain:"En cas de doute, demande une répétition ou une clarification plutôt que de deviner."},
{controller:"F-HXYZ, quel élément souhaitez-vous faire répéter ?",expected:"« F-HXYZ, demande répétition du niveau autorisé. »",keywords:["f-hxyz","niveau"],explain:"Identifie précisément l'élément qui n'a pas été compris."},
{controller:"F-HXYZ, demande comprise.",expected:"« F-HXYZ, merci, je reste à l'écoute. »",keywords:["f-hxyz","écoute"],explain:"Reprends l'écoute et vérifie que l'instruction est parfaitement comprise."}]}
],
"ifr-en":[
{id:"ifren-01",title:"Requesting IFR clearance",level:"INTERMEDIATE",context:"Ground · IFR departure",hint:"State your callsign and destination, then request IFR clearance. Never invent a route or level.",turns:[
{controller:"G-ABCD, pass your clearance request.",expected:"« G-ABCD, request IFR clearance to [destination], ready to copy. »",keywords:["g-abcd","request","ifr"],explain:"An actual clearance, route and level must come from ATC. Never make them up."},
{controller:"G-ABCD, are you ready to copy?",expected:"« G-ABCD, ready to copy. »",keywords:["g-abcd","copy"],explain:"Only say ready when you can accurately write down and check the clearance."},
{controller:"G-ABCD, read back the clearance received.",expected:"« G-ABCD, reading back the clearance received: [repeat exactly the authorised items]. »",keywords:["g-abcd","clearance"],explain:"Read back the actual clearance exactly. This training example is not an operational clearance."}]},
{id:"ifren-02",title:"Clarifying an instruction",level:"INTERMEDIATE",context:"En route · ATC instruction",hint:"Never guess an unclear element. Ask ATC to repeat the specific item.",turns:[
{controller:"G-ABCD, confirm you have understood the instruction.",expected:"« G-ABCD, instruction copied. Say again the cleared level, please. »",keywords:["g-abcd","say again"],explain:"Never guess an unclear instruction. Request clarification."},
{controller:"G-ABCD, which item would you like repeated?",expected:"« G-ABCD, say again the cleared level, please. »",keywords:["g-abcd","level"],explain:"Identify the exact item that was not understood."},
{controller:"G-ABCD, roger. Stand by.",expected:"« G-ABCD, standing by. »",keywords:["g-abcd"],explain:"Acknowledge briefly and continue listening."}]}
]
};
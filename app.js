(() => {
  const modes = {"vfr-fr":"VFR · FRANÇAIS","vfr-en":"VFR · ENGLISH","ifr-fr":"IFR · FRANÇAIS","ifr-en":"IFR · ENGLISH"};
  let mode="vfr-fr", index=0, completed=JSON.parse(localStorage.getItem("aeroradio-completed")||"[]"), recognition=null;
  const $=id=>document.getElementById(id);
  const scenarios=()=>window.AERORADIO_SCENARIOS[mode]||[];
  function progress(){const n=completed.length;$("progress-number").innerHTML=n+' <small>/ 8</small>';$("progress-bar").style.width=Math.min(100,n/8*100)+"%";$("progress-copy").textContent="Scénarios terminés";}
  function render(){
    const s=scenarios()[index]; if(!s)return;
    $("scenario-category").textContent=modes[mode];$("scenario-title").textContent=s.title;$("scenario-level").textContent=s.level;
    $("scenario-count").textContent="SCÉNARIO "+(index+1)+" / "+scenarios().length;$("scenario-context").textContent=s.context;
    $("controller-line").textContent=s.controller;$("response").value="";$("feedback").hidden=true;$("hint").hidden=true;
    $("hint").textContent=s.hint;$("listen-button").textContent="▶ Écouter la transmission";
    document.querySelectorAll(".mode").forEach(b=>b.classList.toggle("active",b.dataset.mode===mode));
    progress();
  }
  function speak(){
    const s=scenarios()[index]; if(!("speechSynthesis" in window)){ $("mic-status").textContent="La synthèse vocale n’est pas disponible sur ce navigateur.";return;}
    window.speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(s.controller);u.lang=mode.endsWith("-en")?"en-GB":"fr-FR";u.rate=.88;window.speechSynthesis.speak(u);
    $("listen-button").textContent="▶ Réécouter la transmission";
  }
  function analyse(){
    const s=scenarios()[index], answer=$("response").value.trim().toLowerCase();
    if(!answer){$("mic-status").textContent="Écris ou dicte d’abord une réponse.";return;}
    const hits=s.keywords.filter(k=>answer.includes(k.toLowerCase())).length;
    const score=Math.round(hits/s.keywords.length*100);
    $("score").textContent="INDICE "+score+"/100";
    $("feedback-text").textContent=(score>=65?"Bonne base. ":"À retravailler. ")+s.explain+" Cette analyse repère quelques éléments-clés ; elle ne certifie pas la conformité réglementaire ou opérationnelle.";
    $("expected-line").textContent=s.expected;$("feedback").hidden=false;
    if(!completed.includes(s.id)){completed.push(s.id);localStorage.setItem("aeroradio-completed",JSON.stringify(completed));progress();}
  }
  function startMic(){
    const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
    if(!SR){$("mic-status").textContent="Reconnaissance vocale indisponible ici. Essaie Chrome ou saisis ta réponse au clavier.";return;}
    if(recognition){recognition.stop();recognition=null;$("mic-button").textContent="🎙 Parler";return;}
    recognition=new SR();recognition.lang=mode.endsWith("-en")?"en-GB":"fr-FR";recognition.interimResults=false;recognition.maxAlternatives=1;
    recognition.onresult=e=>{$("response").value=( $("response").value+" "+e.results[0][0].transcript).trim();$("mic-status").textContent="Transcription ajoutée. Relis-la avant l’analyse.";};
    recognition.onerror=e=>{$("mic-status").textContent="Micro : "+e.error+". Vérifie l’autorisation du navigateur.";};
    recognition.onend=()=>{$("mic-button").textContent="🎙 Parler";recognition=null;};
    recognition.start();$("mic-button").textContent="■ Arrêter";$("mic-status").textContent="Écoute en cours…";
  }
  document.querySelectorAll(".mode").forEach(b=>b.addEventListener("click",()=>{mode=b.dataset.mode;index=0;render();}));
  $("listen-button").addEventListener("click",speak);$("check-button").addEventListener("click",analyse);$("mic-button").addEventListener("click",startMic);
  $("hint-button").addEventListener("click",()=>{$("hint").hidden=!$("hint").hidden;});
  $("next-button").addEventListener("click",()=>{index=(index+1)%scenarios().length;render();});
  render();
})();
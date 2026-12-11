/* Mind Impact : échange d'orientation en 4 questions. Rien n'est enregistré ni envoyé. */
(()=>{
const RAPPEL='/rappel/';
const QS=[
 {k:'q1',t:'Pour commencer : où en est votre entreprise avec l’IA aujourd’hui ?',o:[['a','Personne ne l’utilise vraiment'],['b','Quelques personnes testent, chacune de leur côté'],['c','Plusieurs usages existent, mais rien n’est organisé'],['d','Des usages sont installés, nous voulons les faire durer']]},
 {k:'q2',t:'Qu’est-ce qui compte le plus pour vous en ce moment ?',o:[['a','Gagner du temps sur une tâche précise'],['b','Faire monter mes équipes en compétence'],['c','Que les bons usages deviennent une habitude d’équipe'],['d','Savoir simplement par où commencer']]},
 {k:'q3',t:'Combien de personnes seraient concernées ?',o:[['a','Moi, ou une à deux personnes'],['b','Une équipe (3 à 15 personnes)'],['c','Plusieurs équipes ou toute l’entreprise']]},
 {k:'q4',t:'Dernière question : avez-vous déjà repéré la tâche à améliorer ?',o:[['a','Oui, précisément'],['b','J’ai quelques idées'],['c','Pas encore']]}];
const R={
 offert:{n:'Audit Flash offert',t:'Mon conseil : ne rien acheter pour l’instant.',p:'Le plus utile est un échange de 30 minutes, gratuit, pour parler de votre activité, de vos envies et de votre projet. Vous repartez avec une ou deux pistes concrètes, que vous pourrez explorer seul si vous le souhaitez.',tip:'Cette semaine, notez chaque tâche répétitive qui vous prend du temps. C’est la meilleure matière pour y voir clair.',more:['/audit-flash/','Comment se passe l’Audit Flash']},
 audit:{n:'Audit approfondi',t:'Vous savez déjà ce qui vous coûte du temps : c’est un vrai atout.',p:'L’étape logique est d’examiner cette tâche de près pour savoir ce qui mérite un test et ce qui ne vaut pas l’investissement. C’est le rôle de l’Audit approfondi. Mais parlons-en d’abord 30 minutes, gratuitement : parfois, la réponse tient en quelques conseils.',tip:'Chronométrez un exemple réel de cette tâche avant tout test. Sans point de départ, impossible de mesurer un gain.',more:['/audit-approfondi/','Voir l’Audit approfondi']},
 formation:{n:'Formation-action métier',t:'Votre priorité, ce sont vos équipes.',p:'Une journée de formation-action sur leurs propres tâches, avec une méthode pour vérifier ce que produit l’IA, leur donne une base solide avant d’aller plus loin. Un échange de 30 minutes offert permet de vérifier que c’est le bon format pour vous.',tip:'Demandez à chaque collaborateur quelle tâche il aimerait alléger. Vous partirez de leurs besoins, pas de l’outil.',more:['/formations/','Voir les formations-action']},
 parcours:{n:'Parcours d’adoption',t:'L’enjeu n’est plus de découvrir l’IA, mais d’en faire une habitude.',p:'Des usages existent ou vous visez une équipe entière : un parcours d’adoption installe des pratiques partagées et mesure ce qui change. Commençons par 30 minutes offertes pour comprendre votre contexte.',tip:'Repérez les deux ou trois personnes qui utilisent déjà l’IA avec succès. Ce sont vos futurs relais internes.',more:['/parcours-adoption/','Voir le parcours d’adoption']},
 referent:{n:'Référent IA',t:'Vos usages sont installés : il s’agit maintenant de les faire durer.',p:'Le Référent IA garde vos usages vivants, suit les résultats et choisit avec vous les prochains tests, sans que vous y passiez vos journées. Parlons-en 30 minutes, gratuitement, pour voir si c’est utile chez vous.',tip:'Faites le point : quels usages sont encore utilisés chaque semaine ? Ceux qui s’essoufflent montrent où agir.',more:['/referent-ia/','Voir le Référent IA']},
 solo:{n:'Démarrage simple',t:'À votre échelle, commencez simplement.',p:'Pour une ou deux personnes, un accompagnement complet n’est pas forcément rentable, et je préfère vous le dire. Un échange de 30 minutes offert suffit souvent pour repérer les usages les plus utiles et démarrer seul.',tip:'Commencez par une seule tâche, avec un outil que vous utilisez déjà, et n’y saisissez aucune donnée confidentielle.',more:null}};
function pick(a){
 if(a.q1==='d')return 'referent';
 if(a.q3==='a'&&a.q2!=='a')return 'solo';
 if(a.q2==='d'||(a.q4==='c'&&a.q2!=='b'))return 'offert';
 if(a.q2==='b')return 'formation';
 if(a.q2==='c'||(a.q1==='c'&&a.q3!=='a'))return 'parcours';
 if(a.q2==='a'&&a.q4!=='c')return 'audit';
 return 'offert';}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function start(root){
 root.innerHTML='<div class="chat-log" role="log" aria-live="polite"></div><div class="chat-choices"></div>';
 const log=root.querySelector('.chat-log'),ch=root.querySelector('.chat-choices'),a={},lab={};let i=0;
 const scroll=()=>{log.scrollTop=log.scrollHeight};
 const say=(html,cls='')=>{const d=document.createElement('div');d.className='chat-msg bot '+cls;d.innerHTML=html;log.appendChild(d);scroll();return d};
 const me=t=>{const d=document.createElement('div');d.className='chat-msg me';d.textContent=t;log.appendChild(d);scroll()};
 const typing=(cb)=>{if(reduce){cb();return}const d=say('<span class="chat-dots" aria-label="Frédéric écrit"><i></i><i></i><i></i></span>','typing');setTimeout(()=>{d.remove();cb()},650)};
 function ask(){const q=QS[i];typing(()=>{say(`<span class="chat-step">${i+1}/4</span> ${esc(q.t)}`);
  ch.innerHTML='';q.o.forEach(([v,t])=>{const b=document.createElement('button');b.type='button';b.className='chat-chip';b.textContent=t;
   b.onclick=()=>{a[q.k]=v;lab[q.k]=t;ch.innerHTML='';me(t);i++;i<QS.length?ask():result()};ch.appendChild(b)});
  if(i>0){const back=document.createElement('button');back.type='button';back.className='chat-restart';back.textContent='Recommencer';back.onclick=()=>start(root);ch.appendChild(back)}
  ch.querySelector('.chat-chip')?.focus({preventScroll:true});});}
 function result(){const key=pick(a),r=R[key];
  const resume=`Orientation en ligne : ${r.n}. Situation : ${lab.q1} ; priorité : ${lab.q2} ; personnes : ${lab.q3} ; tâche repérée : ${lab.q4}.`;
  const href=RAPPEL+'?piste='+encodeURIComponent(resume);
  typing(()=>{say(`<strong>${esc(r.t)}</strong><br>${esc(r.p)}`);
   typing(()=>{say(`<span class="chat-tip-label">Un conseil à appliquer dès maintenant, que vous travailliez avec nous ou non</span>${esc(r.tip)}`,'tip');
    typing(()=>{say(`<p class="chat-cta-title">Audit Flash : 30 minutes, gratuit et sans engagement</p><p>Laissez votre nom et votre numéro : Frédéric vous rappelle dans la journée (jours ouvrés) pour échanger sur vos envies et votre projet.</p><a class="btn gold" href="${href}">Réserver mon Audit Flash gratuit <span aria-hidden="true">↗</span></a>${r.more?`<a class="textlink" href="${r.more[0]}">${esc(r.more[1])}</a>`:''}<p class="chat-note">Ceci est une orientation, pas un devis. Si une autre solution vous convient mieux, même en dehors de Mind Impact, nous vous le dirons.</p>`,'cta');
     ch.innerHTML='<button type="button" class="chat-restart">Recommencer l’échange</button>';ch.firstChild.onclick=()=>start(root);});});});}
 typing(()=>{say('Bonjour, je suis Frédéric Zammit. Quatre questions rapides pour vous aider à savoir par où commencer avec l’IA. Ce n’est pas un formulaire commercial : rien n’est enregistré ni envoyé.');ask();});
}
document.querySelectorAll('[data-chat]').forEach(start);
/* Bouton flottant sur les autres pages */
const p=location.pathname;
if(!document.querySelector('[data-chat]')&&!/^\/(rappel|merci|merci-rappel|erreur-envoi|contact)\//.test(p)){
 const btn=document.createElement('button');btn.type='button';btn.className='chat-launch';btn.setAttribute('aria-haspopup','dialog');
 btn.innerHTML='<span aria-hidden="true">💬</span> Par où commencer ?';
 const panel=document.createElement('div');panel.className='chat-panel';panel.setAttribute('role','dialog');panel.setAttribute('aria-modal','false');panel.setAttribute('aria-label','Trouver par où commencer');panel.hidden=true;
 panel.innerHTML='<div class="chat-head"><img src="/assets/frederic-portrait.webp" alt="" width="40" height="40"><div><strong>Frédéric Zammit</strong><span>4 questions, rien n’est enregistré</span></div><button type="button" class="chat-close" aria-label="Fermer">×</button></div><div class="chat" data-chat-panel></div>';
 document.body.append(btn,panel);let started=false;
 const close=()=>{panel.hidden=true;btn.hidden=false;btn.focus()};
 btn.onclick=()=>{panel.hidden=false;btn.hidden=true;if(!started){start(panel.querySelector('[data-chat-panel]'));started=true}};
 panel.querySelector('.chat-close').onclick=close;
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden)close()});}
/* Pré-remplissage de la demande de rappel avec l'orientation */
const piste=new URLSearchParams(location.search).get('piste');
const ta=document.querySelector('form[action="/envoi.php"] textarea[name=message]');
if(piste&&ta&&!ta.value)ta.value=piste.slice(0,600);
})();

/* Mind Impact : échange d'orientation en 4 questions. Rien n'est enregistré ni envoyé. */
(()=>{
const RAPPEL='/rappel/';
const QS=[
 {k:'q1',t:'Pour commencer : où en est votre entreprise avec l’IA ?',o:[['A','On n’a pas vraiment commencé'],['B','Quelques personnes testent seules'],['C','On a déjà formé, sans résultat visible'],['D','Des usages existent, on veut les faire durer']]},
 {k:'q2',t:'Que voulez-vous obtenir dans les 3 prochains mois ?',o:[['1','Que mes équipes sachent s’en servir sur leur travail'],['2','Gagner du temps sur des tâches précises, et le mesurer'],['3','Quelqu’un pour piloter le sujet, sans recruter'],['4','Je ne sais pas encore, je veux d’abord y voir clair']]},
 {k:'q3',t:'Dernière question : combien de personnes sont concernées ?',o:[['a','Moi, ou une à deux personnes'],['b','Une équipe (3 à 15 personnes)'],['c','Plusieurs équipes ou toute l’entreprise']]}];
const R={
 formation:{n:'Formation IA',t:'Votre priorité, c’est que vos équipes sachent s’en servir sur leur propre travail.',p:'Une journée de formation-action, sur leurs tâches réelles et avec une méthode pour vérifier les résultats, est le bon point de départ : une demi-journée découverte à 690 € ou une journée à 1 190 €, pour 8 personnes au maximum, finançable par votre OPCO. Parlons-en d’abord 30 minutes, gratuitement, pour construire la journée autour de vos métiers.',tip:'Demandez à chaque collaborateur quelle tâche il aimerait alléger. Vous partirez de leurs besoins, pas de l’outil.',more:['/formations/','Voir la Formation IA']},
 accompagnement:{n:'Accompagnement IA',t:'Vous voulez des résultats qui tiennent dans le temps, pas une formation de plus.',p:'L’Accompagnement IA installe deux ou trois usages dans une équipe et mesure ce qui change à 90 jours. À partir de 3 900 € pour une équipe de 8 personnes. Parlons-en d’abord 30 minutes, gratuitement, pour voir si c’est le bon moment.',tip:'Repérez les deux ou trois personnes qui utilisent déjà l’IA avec succès. Ce sont vos futurs relais internes.',more:['/parcours-adoption/','Voir l’Accompagnement IA']},
 referent:{n:'Référent IA',t:'Vous avez besoin d’un point d’appui régulier plutôt que d’un projet.',p:'Le Référent IA vous accompagne chaque mois : une visio de 60 minutes, un plan d’action et une assistance par e-mail, pour 490 € par mois. Parlons-en d’abord 30 minutes, gratuitement, pour vérifier que c’est utile chez vous.',tip:'Faites le point : quels usages sont encore utilisés chaque semaine ? Ceux qui s’essoufflent montrent où agir.',more:['/referent-ia/','Voir le Référent IA']},
 offert:{n:'Audit Flash offert',t:'Mon conseil : ne rien acheter pour l’instant.',p:'Le plus utile est un échange de 30 minutes, gratuit, pour parler de votre activité, de vos envies et de votre projet. Sous 48 heures, vous recevez un compte rendu d’une page avec 2 ou 3 pistes concrètes, que vous pourrez explorer seul si vous le souhaitez.',tip:'Cette semaine, notez chaque tâche répétitive qui vous prend du temps. C’est la meilleure matière pour y voir clair.',more:['/audit-flash/','Comment se passe l’Audit Flash']},
 solo:{n:'Démarrage simple',t:'À votre échelle, commencez simplement.',p:'Pour une ou deux personnes, une journée de formation d’équipe n’est pas forcément rentable, et je préfère vous le dire. Un échange de 30 minutes offert suffit souvent pour repérer les usages les plus utiles et démarrer seul.',tip:'Commencez par une seule tâche, avec un outil que vous utilisez déjà, et n’y saisissez aucune donnée confidentielle.',more:null}};
function pick(a){
 if(a.q2==='4')return 'offert';
 if(a.q2==='3')return 'referent';
 if(a.q1==='D'&&a.q3==='a')return 'referent';
 if(a.q1==='C')return 'accompagnement';
 if(a.q2==='2'&&a.q3==='a')return 'referent';
 if(a.q2==='2')return 'accompagnement';
 if(a.q3==='a')return 'solo';
 return 'formation';}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function start(root){
 root.innerHTML='<div class="chat-log" role="log" aria-live="polite"></div><div class="chat-choices"></div>';
 const log=root.querySelector('.chat-log'),ch=root.querySelector('.chat-choices'),a={},lab={};let i=0;
 const scroll=()=>{log.scrollTop=log.scrollHeight};
 const say=(html,cls='')=>{const d=document.createElement('div');d.className='chat-msg bot '+cls;d.innerHTML=html;log.appendChild(d);scroll();return d};
 const me=t=>{const d=document.createElement('div');d.className='chat-msg me';d.textContent=t;log.appendChild(d);scroll()};
 const typing=(cb)=>{if(reduce){cb();return}const d=say('<span class="chat-dots" aria-label="Frédéric écrit"><i></i><i></i><i></i></span>','typing');setTimeout(()=>{d.remove();cb()},650)};
 function ask(){const q=QS[i];typing(()=>{say(`<span class="chat-step">${i+1}/3</span> ${esc(q.t)}`);
  ch.innerHTML='';q.o.forEach(([v,t])=>{const b=document.createElement('button');b.type='button';b.className='chat-chip';b.textContent=t;
   b.onclick=()=>{a[q.k]=v;lab[q.k]=t;ch.innerHTML='';me(t);i++;i<QS.length?ask():result()};ch.appendChild(b)});
  if(i>0){const back=document.createElement('button');back.type='button';back.className='chat-restart';back.textContent='Recommencer';back.onclick=()=>start(root);ch.appendChild(back)}
  if(i>0)ch.querySelector('.chat-chip')?.focus({preventScroll:true});});}
 function result(){const key=pick(a),r=R[key];
  const resume=`Orientation en ligne : ${r.n}. Situation : ${lab.q1} ; objectif à 3 mois : ${lab.q2} ; personnes : ${lab.q3}.`;
  const href=RAPPEL+'?piste='+encodeURIComponent(resume);
  typing(()=>{say(`<strong>${esc(r.t)}</strong><br>${esc(r.p)}`);
   typing(()=>{say(`<span class="chat-tip-label">Un conseil à appliquer dès maintenant, que vous travailliez avec nous ou non</span>${esc(r.tip)}`,'tip');
    typing(()=>{say(`<p class="chat-cta-title">Audit Flash : 30 minutes, gratuit et sans engagement</p><p>Laissez votre nom et votre numéro : Frédéric vous rappelle dans la journée (jours ouvrés) pour échanger sur vos envies et votre projet. Sous 48 heures, vous recevez un compte rendu personnalisé d’une page.</p><a class="btn gold" href="${href}">Être rappelé dans la journée <span aria-hidden="true">↗</span></a>${r.more?`<a class="textlink" href="${r.more[0]}">${esc(r.more[1])}</a>`:''}<p class="chat-note">Ceci est une orientation, pas un devis. Si une autre solution vous convient mieux, même en dehors de Mind Impact, nous vous le dirons.</p>`,'cta');
     ch.innerHTML='<button type="button" class="chat-restart">Recommencer l’échange</button>';ch.firstChild.onclick=()=>start(root);});});});}
 typing(()=>{say('Bonjour, je suis Frédéric Zammit. Trois questions rapides pour vous aider à savoir par où commencer avec l’IA. Ce n’est pas un formulaire commercial : rien n’est enregistré ni envoyé.');ask();});
}
document.querySelectorAll('[data-chat]').forEach(start);
/* Bouton flottant sur les autres pages */
const p=location.pathname;
if(!document.querySelector('[data-chat]')&&!/^\/(rappel|merci|merci-rappel|erreur-envoi|contact)\//.test(p)){
 const btn=document.createElement('button');btn.type='button';btn.className='chat-launch';btn.setAttribute('aria-haspopup','dialog');
 btn.innerHTML='<span aria-hidden="true">💬</span> Par où commencer ?';
 const panel=document.createElement('div');panel.className='chat-panel';panel.setAttribute('role','dialog');panel.setAttribute('aria-modal','false');panel.setAttribute('aria-label','Trouver par où commencer');panel.hidden=true;
 panel.innerHTML='<div class="chat-head"><img src="/assets/frederic-portrait.webp" alt="" width="40" height="40"><div><strong>Frédéric Zammit</strong><span>3 questions, rien n’est enregistré</span></div><button type="button" class="chat-close" aria-label="Fermer">×</button></div><div class="chat" data-chat-panel></div>';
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

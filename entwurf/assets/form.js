document.documentElement.classList.add('js');
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const sel={ship:'',sys:''};
$$('.chips').forEach(g=>g.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;$$('.chip',g).forEach(c=>c.setAttribute('aria-pressed','false'));b.setAttribute('aria-pressed','true');sel[g.dataset.name]=b.dataset.v;$('#e1').hidden=true}));
const setShip=v=>{$$('.chips[data-name=ship] .chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.v===v)));sel.ship=v};
$('#next').onclick=()=>{if(!sel.ship||!sel.sys){$('#e1').hidden=false;return}$('[data-step="1"]').hidden=true;$('[data-step="2"]').hidden=false;$('#prog').textContent='Schritt 2 von 2';$('[name=name]').focus()};
$('#back').onclick=()=>{$('[data-step="2"]').hidden=true;$('[data-step="1"]').hidden=false;$('#prog').textContent='Schritt 1 von 2'};
$('#form').addEventListener('submit',e=>{e.preventDefault();const n=$('[name=name]').value.trim(),m=$('[name=email]');if(!n||!m.validity.valid||!m.value){$('#e2').hidden=false;(!n?$('[name=name]'):m).focus();return}$('#e2').hidden=true;$('[data-step="2"]').hidden=true;$('#ok').hidden=false});
const tier=n=>n>5000?'Große Versandmengen':n>500?'Wachstum':'Start';
$('#f-ship').addEventListener('input',e=>{const n=parseInt(e.target.value,10);if(!n&&n!==0){$('#fres').textContent='Gib die Sendungen pro Monat ein.';return}const t=tier(n);$('#fres').innerHTML='Passende Stufe: <b>'+t+'</b>. Wir haben sie im Formular vorausgewählt.';setShip(t)});
$$('.pick').forEach(b=>b.addEventListener('click',()=>{setShip(b.dataset.tier);document.getElementById('anfrage').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}));
const mo=$('#morph');if(mo){new IntersectionObserver((en,o)=>en.forEach(x=>{if(x.isIntersecting){mo.classList.add('on');o.disconnect()}}),{threshold:.5}).observe(mo)}
const st=$$('.st');if(st.length){const names=['Wareneingang','Lagerplatz','Packtisch','Versand','Retoure'],box=$('#box'),l=$('#boxlbl'),io=new IntersectionObserver(en=>en.forEach(x=>{if(x.isIntersecting){const i=+x.target.dataset.i;st.forEach(s=>s.classList.toggle('act',s===x.target));l.textContent=names[i];box.style.setProperty('--p',i/(names.length-1))}}),{rootMargin:'-45% 0px -45% 0px'});st.forEach(s=>io.observe(s));st[0].classList.add('act')}

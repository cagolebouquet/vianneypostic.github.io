document.addEventListener("click",function(e){document.querySelectorAll("details.play[open]").forEach(function(d){if(!matchMedia("(max-width:760px)").matches&&!d.contains(e.target))d.open=false})});
(function(){var h=document.documentElement,b=document.getElementById("tg");function l(){b.setAttribute("aria-label",h.dataset.theme==="dark"?"Switch to light theme":"Switch to dark theme")}l();b.addEventListener("click",function(){var t=h.dataset.theme==="dark"?"light":"dark";h.dataset.theme=t;try{localStorage.setItem("theme",t)}catch(e){}l()})})();
(function(){var c=document.getElementById("clock");if(!c)return;function t(){try{c.textContent=" · "+new Intl.DateTimeFormat("en-GB",{hour:"2-digit",minute:"2-digit",timeZone:"Europe/Paris"}).format(new Date())}catch(e){}}t();setInterval(t,30000)})();
(function(){var h=document.documentElement,b=document.getElementById("bg"),sc=document.getElementById("scrim"),nav=document.getElementById("mainnav"),mq=matchMedia("(max-width:760px)"),pl=document.querySelector("details.play");
function set(o){h.classList.toggle("menu-open",o);b.setAttribute("aria-expanded",o);b.setAttribute("aria-label",o?"Close menu":"Open menu")}
function sync(){if(mq.matches){if(pl)pl.open=true}else{if(pl)pl.open=false;set(false)}}
b.addEventListener("click",function(){set(!h.classList.contains("menu-open"))});
sc.addEventListener("click",function(){set(false)});
nav.addEventListener("click",function(e){if(e.target.closest("a"))set(false)});
var inertEls=document.querySelectorAll("main,footer.foot,.skip");
function trap(o){inertEls.forEach(function(el){if(o)el.setAttribute("inert","");else el.removeAttribute("inert")})}
b.addEventListener("click",function(){var o=h.classList.contains("menu-open");trap(o);if(o){var f=nav.querySelector("a");if(f)setTimeout(function(){f.focus()},50)}});
sc.addEventListener("click",function(){trap(false)});
nav.addEventListener("click",function(e){if(e.target.closest("a"))trap(false)});
document.addEventListener("keydown",function(e){
if(h.classList.contains("menu-open")){
if(e.key==="Escape"){set(false);trap(false);b.focus();return}
if(e.key==="Tab"){var fs=[b].concat([].slice.call(nav.querySelectorAll("a[href],button,summary"))).filter(function(x){return x.offsetParent!==null||x===b});
var i=fs.indexOf(document.activeElement),n=fs.length;if(!n)return;
if(e.shiftKey&&(i<=0)){e.preventDefault();fs[n-1].focus()}else if(!e.shiftKey&&(i===n-1||i<0)){e.preventDefault();fs[0].focus()}}
}else if(e.key==="Escape"&&pl&&pl.open&&!mq.matches){pl.open=false;pl.querySelector("summary").focus()}});
if(mq.addEventListener)mq.addEventListener("change",sync);sync()})();
document.querySelectorAll(".cbtn,.cta").forEach(function(a){var sv=a.querySelector(".ob");if(!sv)return;var p=sv.querySelector("path");
function draw(){var w=a.offsetWidth,h=a.offsetHeight;if(!w||!h)return;var r=h/2,k=.5523*r;sv.setAttribute("viewBox","0 0 "+w+" "+h);
p.setAttribute("d","M"+(r+2)+" 2.2C"+(w*.3)+" .6 "+(w*.66)+" 3.4 "+(w-r)+" 1.9C"+(w-r+k+1)+" 1.6 "+(w-.6)+" "+(r-k)+" "+(w-1)+" "+(r+1)+"C"+(w+.4)+" "+(r+k)+" "+(w-r+k)+" "+(h-1.2)+" "+(w-r)+" "+(h-2)+"C"+(w*.7)+" "+(h-.4)+" "+(w*.3)+" "+(h-3.2)+" "+(r+2)+" "+(h-1.6)+"C"+(r-k-1)+" "+(h-1.4)+" 1 "+(r+k+1.5)+" 1.6 "+(r-1)+"C1.2 "+(r-k)+" "+(r-k)+" 2.6 "+(r+6)+" 1.1")}
draw();if(window.ResizeObserver)new ResizeObserver(draw).observe(a);addEventListener("load",draw);addEventListener("resize",draw)});
document.querySelectorAll(".uc .th").forEach(function(t,n){var sv=t.querySelector(".fr");if(!sv)return;var p=sv.querySelector("path"),o=n*1.7;
function draw(){var w=t.offsetWidth,h=t.offsetHeight;if(!w||!h)return;var r=14,k=.5523*r;sv.setAttribute("viewBox","0 0 "+w+" "+h);
p.setAttribute("d","M"+(r+3)+" 1.8C"+(w*.3)+" .4 "+(w*.66)+" 2.8 "+(w-r)+" 1.4C"+(w-r+k)+" 1.2 "+(w-.8)+" "+(r-k)+" "+(w-1.2)+" "+r+"C"+(w+.2)+" "+(h*.4)+" "+(w-2)+" "+(h*.7)+" "+(w-1)+" "+(h-r)+"C"+(w-.6)+" "+(h-r+k)+" "+(w-r+k)+" "+(h-.8)+" "+(w-r)+" "+(h-1.6)+"C"+(w*.7)+" "+(h-.2)+" "+(w*.3)+" "+(h-2.8)+" "+(r+2)+" "+(h-1.2)+"C"+(r-k)+" "+(h-1.4)+" 1.2 "+(h-r+k)+" 1.6 "+(h-r)+"C2.4 "+(h*.65)+" .4 "+(h*.35)+" 1.4 "+(r+1)+"C1.6 "+(r-k)+" "+(r-k)+" 2.4 "+(r+7)+" 1.2")}
draw();if(window.ResizeObserver)new ResizeObserver(draw).observe(t);addEventListener("load",draw)});
window.phSrc=function(w,h,t){return"data:image/svg+xml,"+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'"><rect width="100%" height="100%" fill="#E9E3D6"/><text x="50%" y="50%" fill="#8C8577" font-family="Georgia,serif" font-size="'+Math.round(w/12)+'" text-anchor="middle" dominant-baseline="middle">'+t+'</text></svg>')};

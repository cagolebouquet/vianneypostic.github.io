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
(function(){var imgs=[].slice.call(document.querySelectorAll(".cs figure img"));if(!imgs.length)return;
var z=document.createElement("div");z.className="zm";z.setAttribute("role","dialog");z.setAttribute("aria-modal","true");z.setAttribute("aria-label","Image viewer");
z.innerHTML='<div class="zm-top"><span class="zm-n"></span><button type="button" class="zm-close" aria-label="Close"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 4l12 12M16 4L4 16"/></svg></button></div><div class="zm-stage"><button type="button" class="zm-arrow zm-prev" aria-label="Previous image">&#8592;</button><img alt=""><button type="button" class="zm-arrow zm-next" aria-label="Next image">&#8594;</button></div><div class="zm-cap"></div>';
document.body.appendChild(z);
var im=z.querySelector(".zm-stage img"),cap=z.querySelector(".zm-cap"),n=z.querySelector(".zm-n"),i=0,from=null;
function show(k){i=(k+imgs.length)%imgs.length;var s=imgs[i],f=s.closest("figure"),c=f&&f.querySelector("figcaption");im.src=s.currentSrc||s.src;im.alt=s.alt;cap.textContent=c?c.textContent:"";n.textContent=imgs.length>1?(i+1)+" / "+imgs.length:""}
function open(k){from=document.activeElement;show(k);z.classList.add("open");document.body.style.overflow="hidden";z.querySelector(".zm-close").focus()}
function close(){z.classList.remove("open");document.body.style.overflow="";if(from&&from.focus)from.focus()}
if(imgs.length<2)z.querySelectorAll(".zm-arrow").forEach(function(b){b.style.display="none"});
imgs.forEach(function(s,k){s.tabIndex=0;s.setAttribute("role","button");s.setAttribute("aria-label","Enlarge image: "+s.alt);s.addEventListener("click",function(){open(k)});s.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();open(k)}})});
z.querySelector(".zm-close").addEventListener("click",close);z.querySelector(".zm-prev").addEventListener("click",function(){show(i-1)});z.querySelector(".zm-next").addEventListener("click",function(){show(i+1)});
z.addEventListener("click",function(e){if(e.target===z||e.target.classList.contains("zm-stage")||e.target===cap)close()});
addEventListener("keydown",function(e){if(!z.classList.contains("open"))return;if(e.key==="Escape")close();else if(e.key==="ArrowLeft")show(i-1);else if(e.key==="ArrowRight")show(i+1);else if(e.key==="Tab"){var b=[].slice.call(z.querySelectorAll("button")).filter(function(x){return x.offsetParent});var a=document.activeElement,j=b.indexOf(a);e.preventDefault();b[(j+(e.shiftKey?-1:1)+b.length)%b.length].focus()}});
})();
(function(){var m=document.documentElement.dataset.sk;if(!m)return;var f=document.getElementById("contact"),ic=f&&f.querySelector(".icons");if(!ic)return;
var b=document.createElement("div");b.className="sk off";b.setAttribute("role","complementary");b.setAttribute("aria-label","Contact");
var w=document.createElement("div");w.className="wrap";var t=document.createElement("a");t.className="sk-t";t.href="#contact";t.innerHTML='Let’s connect<svg viewBox="0 0 96 40" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 22C24 18 52 21 90 20M70 6c8 7 14 10 20 14-7 5-13 9-19 15"/></svg>';
var c=ic.cloneNode(true);c.querySelectorAll("[id]").forEach(function(e){e.removeAttribute("id")});
w.appendChild(t);w.appendChild(c);b.appendChild(w);document.body.appendChild(b);
var past=m==="always",atFoot=false;function upd(){b.classList.toggle("off",!(past&&!atFoot))}
if(m==="scroll"){var sn=document.createElement("div");sn.setAttribute("aria-hidden","true");sn.style.cssText="position:absolute;left:0;top:max(200px,30vh);width:1px;height:1px;pointer-events:none";document.body.style.position=document.body.style.position||"relative";document.body.appendChild(sn);var chk=function(){past=sn.getBoundingClientRect().top<0;upd()};addEventListener("scroll",chk,{passive:true,capture:true});if("IntersectionObserver"in window)new IntersectionObserver(function(e){past=e[0].boundingClientRect.top<0;upd()}).observe(sn);chk()}
if("IntersectionObserver"in window)new IntersectionObserver(function(e){atFoot=e[0].isIntersecting;upd()},{threshold:.6}).observe(ic);
upd()})();
(function(){if(!document.documentElement.dataset.sk)return;var f=document.querySelector(".foot .totop");
function up(e){e.preventDefault();scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})}
if(f)f.addEventListener("click",up);
var t=document.createElement("a");t.className="tt off";t.href="#";t.setAttribute("aria-label","Back to top");t.innerHTML='<span>Back to top</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20V5M5.5 11.5L12 5l6.5 6.5"/></svg>';
t.addEventListener("click",up);document.body.appendChild(t);
var past=false,atFoot=false;function upd(){t.classList.toggle("off",!(past&&!atFoot))}
function chk(){var d=document.documentElement,max=d.scrollHeight-innerHeight;past=scrollY>Math.max(innerHeight*.9,max*.25);upd()}
addEventListener("scroll",chk,{passive:true});addEventListener("resize",chk);chk();
if(f&&"IntersectionObserver"in window)new IntersectionObserver(function(e){atFoot=e[0].isIntersecting;upd()},{threshold:.9}).observe(f);
})();

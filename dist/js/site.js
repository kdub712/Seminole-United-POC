(function(){
var b=document.querySelector(".menu-btn"),n=document.getElementById("nav");
if(b){b.addEventListener("click",function(){var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o);b.textContent=o?"Close":"Menu";});}
/* Event dates. Put data-date="YYYY-MM-DD" on any element (optional data-end for ranges).
   Past dates get class "past"; see the notes in build.py for all options. */
var now=new Date();now.setHours(0,0,0,0);
function pd(s){var p=s.split("-");return new Date(+p[0],+p[1]-1,+p[2]);}
var FM={short:{month:"short",day:"numeric"},long:{month:"long",day:"numeric",year:"numeric"},weekday:{weekday:"short",month:"short",day:"numeric"}};
var seen=[];
document.querySelectorAll("[data-date]").forEach(function(el){
  var d=pd(el.dataset.date),e=el.dataset.end?pd(el.dataset.end):d;
  if(!el.textContent.trim()){el.textContent=d.toLocaleDateString("en-US",FM[el.dataset.fmt]||FM.short);}
  if(e<now){
    el.classList.add("past");
    if(el.dataset.pastText){el.textContent=el.dataset.pastText;}
    if(el.hasAttribute("data-hide-past")){el.hidden=true;}
  }else{
    var g=el.closest("[data-dates]");
    if(g&&g.dataset.dates==="next"&&seen.indexOf(g)<0){seen.push(g);el.classList.add("next");}
  }
});
/* Prev / Next crumbs: every section listed in a .subnav gets arrows beside its heading. */
document.querySelectorAll(".subnav").forEach(function(nav){
  var secs=[];
  nav.querySelectorAll('a[href^="#"]').forEach(function(a){var s=document.getElementById(a.getAttribute("href").slice(1));if(s)secs.push({el:s,name:a.textContent});});
  secs.forEach(function(s,i){
    var h=s.el.querySelector("h2");if(!h)return;
    var wrap=document.createElement("div");wrap.className="sechead";
    h.parentNode.insertBefore(wrap,h);wrap.appendChild(h);
    var c=document.createElement("nav");c.className="crumbs";c.setAttribute("aria-label","Move between sections");
    function add(t,sec,cls,label){var a=document.createElement("a");a.href="#"+sec.el.id;a.className=cls;a.textContent=t;a.title=sec.name;a.setAttribute("aria-label",label+": "+sec.name);c.appendChild(a);}
    if(i>0)add("↑ Prev",secs[i-1],"prev","Previous section");
    if(i<secs.length-1)add("Next ↓",secs[i+1],"next","Next section");
    wrap.appendChild(c);
  });
});
})();
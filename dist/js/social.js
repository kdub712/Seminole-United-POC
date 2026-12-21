(function(){
var el=document.getElementById("posts");if(!el)return;
var cfg;try{cfg=JSON.parse(document.getElementById("posts-data").textContent);}catch(e){return;}
var posts=cfg.posts||[],filter="all";
var NAMES={facebook:"Facebook",instagram:"Instagram",blog:"Blog"};
function norm(p,k){return{platform:k,url:p.permalink||p.url||"",img:p.mediaUrl||p.thumbnailUrl||p.image||"",caption:p.caption||p.text||"",date:p.timestamp||p.date||"",sample:false};}
function fmt(d){if(!d)return"";var x=new Date(d);return isNaN(x)?"":x.toLocaleDateString("en-US",{month:"short",day:"numeric",year:"numeric"});}
function card(p){
 if(p.embed){var d=document.createElement("div");d.className="post fbembed";
  var fr=document.createElement("iframe");fr.src=p.embed;fr.title="Seminole United on "+(NAMES[p.platform]||"social media");fr.loading="lazy";fr.setAttribute("allow","encrypted-media");fr.setAttribute("scrolling","no");d.appendChild(fr);
  var l=document.createElement("a");l.href=p.url;l.target="_blank";l.rel="noopener";l.textContent="Open on "+(NAMES[p.platform]||"site")+" \u2192";d.appendChild(l);return d;}
 var a=document.createElement("a");a.className="post "+p.platform;a.href=p.url||"#";if(/^https?:/.test(p.url||"")){a.target="_blank";a.rel="noopener";}
 var m=document.createElement("div");m.className="pmedia";
 if(p.img){var i=document.createElement("img");i.src=p.img;i.alt="";i.loading="lazy";m.appendChild(i);}
 var b=document.createElement("span");b.className="pbadge";b.textContent=NAMES[p.platform]||p.platform;m.appendChild(b);
 if(p.sample){var s=document.createElement("span");s.className="psample";s.textContent="Sample";m.appendChild(s);}
 var t=document.createElement("div");t.className="ptext";
 var c=document.createElement("p");c.textContent=p.caption;t.appendChild(c);
 var f=document.createElement("small");f.textContent=(fmt(p.date)?fmt(p.date)+" \u00b7 ":"")+(p.platform==="blog"?"Read the post":"View on "+(NAMES[p.platform]||"site"))+" \u2192";t.appendChild(f);
 a.appendChild(m);a.appendChild(t);return a;}
function render(){el.innerHTML="";posts.filter(function(p){return filter==="all"||p.platform===filter;}).forEach(function(p){el.appendChild(card(p));});el.scrollLeft=0;}
render();
var tabs=document.querySelectorAll(".ptabs button");
tabs.forEach(function(t){t.addEventListener("click",function(){filter=t.dataset.f;tabs.forEach(function(x){x.setAttribute("aria-selected",x===t);});render();});});
function step(d){var c=el.querySelector(".post");var w=c?c.getBoundingClientRect().width+18:300;
 var max=el.scrollWidth-el.clientWidth;
 if(d>0&&el.scrollLeft>=max-4){el.scrollTo({left:0,behavior:"smooth"});return;}
 if(d<0&&el.scrollLeft<=4){el.scrollTo({left:max,behavior:"smooth"});return;}
 el.scrollBy({left:d*w,behavior:"smooth"});}
document.querySelector(".cbtn.prev").addEventListener("click",function(){step(-1);});
document.querySelector(".cbtn.next").addEventListener("click",function(){step(1);});
el.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){step(1);e.preventDefault();}if(e.key==="ArrowLeft"){step(-1);e.preventDefault();}});
var feeds=cfg.feeds||{},keys=Object.keys(feeds).filter(function(k){return feeds[k];});
if(keys.length){Promise.all(keys.map(function(k){return fetch(feeds[k]).then(function(r){return r.json();}).then(function(j){var arr=j.posts||j.data||j;return{k:k,posts:arr.map(function(p){return norm(p,k);})};}).catch(function(){return null;});})).then(function(res){
 res.forEach(function(r){if(r&&r.posts.length){posts=posts.filter(function(p){return p.platform!==r.k;}).concat(r.posts.slice(0,10));}});
 posts.sort(function(a,b){return(new Date(b.date)||0)-(new Date(a.date)||0);});render();});}
})();
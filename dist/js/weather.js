(function(){
/* Current temperature and conditions for the Seminole Soccer Complex,
   from the National Weather Service (free, no key). */
var LAT=28.7946,LON=-81.3885;
var pill=document.getElementById("wx"),nav=document.getElementById("wxnav");
if(!pill&&!nav)return;
var Y="#f5b301",G="#c4cad1",D="#1c1f24";
var CL='<path d="M7.5 19a4.2 4.2 0 0 1-.4-8.38A5.8 5.8 0 0 1 18.2 9.4 4.8 4.8 0 0 1 17.5 19z" fill="'+G+'"/>';
var SUN='<circle cx="12" cy="12" r="4.2" fill="'+Y+'"/><g stroke="'+Y+'" stroke-width="2" stroke-linecap="round"><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></g>';
var ICON={
sun:SUN,
moon:'<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z" fill="#dfe6ee"/>',
part:'<g transform="translate(-2.5 -3.5) scale(.78)">'+SUN+'</g><g transform="translate(3 4) scale(.8)">'+CL+'</g>',
partn:'<path d="M14 11A6 6 0 0 1 8 3.5 6 6 0 1 0 14 11z" fill="#dfe6ee" transform="translate(-1 -1)"/><g transform="translate(3 4) scale(.8)">'+CL+'</g>',
cloud:CL,
rain:CL+'<g stroke="#4aa3e8" stroke-width="2" stroke-linecap="round"><path d="M8.5 21l-.8 2M12.5 21l-.8 2M16.5 21l-.8 2"/></g>',
storm:CL+'<path d="M12.8 14.5 9.8 19h2.6l-.9 4 3.6-5h-2.6z" fill="'+Y+'"/>',
fog:CL+'<g stroke="'+G+'" stroke-width="2" stroke-linecap="round"><path d="M5 22h14"/></g>',
snow:CL+'<g fill="#dfe6ee"><circle cx="8.5" cy="22" r="1.2"/><circle cx="12.5" cy="22" r="1.2"/><circle cx="16.5" cy="22" r="1.2"/></g>'};
function pick(t,day){t=(t||"").toLowerCase();
  if(/thunder|t-storm/.test(t))return"storm";
  if(/rain|shower|drizzle/.test(t))return"rain";
  if(/snow|sleet|flurr|ice/.test(t))return"snow";
  if(/fog|haze|mist|smoke/.test(t))return"fog";
  if(/partly|mostly sunny|mostly clear|few clouds|scattered/.test(t))return day?"part":"partn";
  if(/cloud|overcast/.test(t))return"cloud";
  if(/clear|sunny|fair/.test(t))return day?"sun":"moon";
  return"cloud"}
function svg(k,px){return'<svg viewBox="0 0 24 24" width="'+px+'" height="'+px+'" aria-hidden="true">'+ICON[k]+'</svg>'}
function esc(t){return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function draw(temp,unit,text,day){
  var k=pick(text,day);
  if(nav){nav.innerHTML=svg(k,30)+'<b>'+temp+'&deg;</b>';nav.title=text+" \u00b7 "+temp+"\u00b0"+unit;nav.setAttribute("aria-label","Current weather: "+temp+" degrees, "+text)}
  if(pill){var ic={sun:1,part:1,moon:1,partn:1}[k];
    pill.innerHTML='<span class="wxi">'+svg(k,24)+'</span><span class="wxt"><b>'+temp+'&deg;'+unit+'</b><span class="wxc">Conditions &amp; lightning status &rarr;</span></span>';pill.title=text;pill.hidden=false}}
function fallback(){
  if(nav)nav.innerHTML=svg("part",30)+'<b>--&deg;</b>';
  if(pill){pill.innerHTML='<span class="wxi">'+svg("part",24)+'</span><span class="wxt"><b>--&deg;</b><span class="wxc">Conditions &amp; lightning status &rarr;</span></span>';pill.hidden=false}}
var m=location.search.match(/[?&]wx=(\w+)/);
if(m){draw(m[1]==="storm"?74:64,"F",m[1]==="storm"?"Thunderstorm":"Partly Cloudy",true);return}
function load(){
  fetch("https://api.weather.gov/points/"+LAT+","+LON).then(function(r){return r.json()})
  .then(function(j){return fetch(j.properties.forecastHourly)}).then(function(r){return r.json()})
  .then(function(j){var p=j.properties.periods[0];draw(p.temperature,p.temperatureUnit,p.shortForecast,p.isDaytime!==false)})
  .catch(function(){})}
fallback();load();setInterval(load,600000);
})();

'use strict';
const year=document.getElementById('year');
if(year) year.textContent=String(new Date().getFullYear());
const toolNotes=Object.freeze({
 python:{name:'Python',use:'API integration, scripting, and data processing.',where:'API clients, data validation, and repeatable security analysis.'},
 graphql:{name:'REST & GraphQL',use:'API queries, pagination, and structured responses.',where:'Retrieving and working with information from documented APIs.'},
 gitlab:{name:'GitLab CI/CD',use:'Security testing in development workflows.',where:'SAST, dependency scanning, secret detection, and container scanning.'},
 snyk:{name:'Snyk',use:'Application and open-source security analysis.',where:'Reviewing code and dependency findings and understanding remediation options.'},
 postgresql:{name:'PostgreSQL',use:'Relational modeling, SQL, and data validation.',where:'Organizing structured information for security analysis and reporting.'},
 googlecloud:{name:'Google Cloud',use:'Cloud functions, managed databases, and object storage.',where:'Running and supporting repeatable automation workloads.'},
 elastic:{name:'Elastic Stack',use:'Familiarity with search and visualization.',where:'Exploring structured events and logs in security learning environments.'},
 bruno:{name:'Bruno',use:'Building and documenting API collections.',where:'Testing HTTP requests and making API interactions repeatable.'}
});
const buttons=[...document.querySelectorAll('[data-tool]')];
const toolName=document.getElementById('tool-name');
const toolUse=document.getElementById('tool-use');
const toolDescription=document.getElementById('tool-description');
function selectTool(button){
 const note=toolNotes[button.dataset.tool];
 if(!note||!toolName||!toolUse||!toolDescription)return;
 buttons.forEach(item=>item.setAttribute('aria-pressed',String(item===button)));
 toolName.textContent=note.name;
 toolUse.textContent=note.use;
 toolDescription.textContent=note.where;
}
buttons.forEach(button=>{button.addEventListener('click',()=>selectTool(button));button.disabled=false;});
document.querySelectorAll('[data-tool-link]').forEach(link=>{
 link.addEventListener('click',()=>{
  const button=buttons.find(item=>item.dataset.tool===link.dataset.toolLink);
  if(button)selectTool(button);
 });
});



const d20Button=document.getElementById('d20-roll');
const d20Number=document.getElementById('d20-number');
const d20Result=document.getElementById('d20-result');
const d20Connect=document.getElementById('d20-connect');
if(d20Button&&d20Number&&d20Result&&d20Connect){
 let rollTimer;
 let numberTimer;
 let clickCount=0;
 d20Button.addEventListener('click',()=>{
  if(d20Button.classList.contains('is-rolling'))return;
  clearTimeout(rollTimer);
  clearInterval(numberTimer);
  const rollResult=1+Math.floor(Math.random()*20);
  const reducedMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobile=window.matchMedia('(max-width: 620px)').matches;
  const duration=reducedMotion?360:mobile?620:1020;
  const tick=mobile?100:58;
  d20Button.classList.add('is-rolling');
  d20Button.setAttribute('aria-busy','true');
  clickCount=(clickCount+1)%4;
  d20Result.textContent='Rolling...';
  d20Connect.hidden=true;
  if(!reducedMotion){
   numberTimer=setInterval(()=>{d20Number.textContent=String(1+Math.floor(Math.random()*20));},tick);
  }
  rollTimer=setTimeout(()=>{
   clearInterval(numberTimer);
   d20Number.textContent=String(rollResult);
   d20Button.classList.remove('is-rolling');
   d20Button.setAttribute('aria-busy','false');
   if(clickCount===3){
    d20Result.textContent=`Rolled ${rollResult}. Secret door found.`;
   }else if(rollResult===20){
    d20Result.textContent='Natural 20. Nice.';
   }else if(rollResult===1){
    d20Result.textContent='Natural 1. Happens.';
   }else{
    d20Result.textContent=`Rolled ${rollResult}.`;
   }
   d20Connect.hidden=clickCount!==3;
  },duration);
 });
 d20Button.disabled=false;
}

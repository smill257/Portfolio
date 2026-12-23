'use strict';
const year=document.getElementById('year');
if(year) year.textContent=String(new Date().getFullYear());
const toolNotes=Object.freeze({
 gitlab:{name:'GitLab CI/CD',use:'Scanner configuration, pipeline troubleshooting, and security API workflows.',where:'Supporting the Snyk-to-GitLab migration, scan coverage checks, MR policy blocks, and developer guidance.'},
 snyk:{name:'Snyk',use:'SAST/SCA vulnerability data and migration comparison.',where:'Validating findings, reconciling scan coverage, and supporting the transition to GitLab security tooling.'},
 graphql:{name:'REST & GraphQL',use:'Querying repository, pipeline, scanner, and finding APIs.',where:'Pulling structured security data for reporting, validation against GitLab UI, and exception reconciliation.'},
 cyclonedx:{name:'CycloneDX',use:'Software Bill of Materials (SBOM) collection and dependency analysis.',where:'Enriching component inventories with public advisories, package age, deprecation status, and license context.'},
 bruno:{name:'Bruno',use:'Building and documenting repeatable REST and GraphQL API collections.',where:'Standardizing security investigations and sharing API lookup guides across the team.'},
 postgresql:{name:'PostgreSQL',use:'Organizing exception records, finding history, and security-report views.',where:'Keeping approved exceptions linked across changing finding IDs and supporting scheduled follow-up.'},
 googlecloud:{name:'Google Cloud',use:'Cloud Run functions, Cloud SQL, and Cloud Storage for AppSec workflows.',where:'Scheduled security data collection, report-query tooling, and dependency snapshots deployed with DevOps.'},
 python:{name:'Python',use:'Workflow automation, API data collection, and reporting scripts.',where:'Automating repository/pipeline inventory, duplicate checks, exception reconciliation, and repeatable AppSec reporting.'},
 kevepss:{name:'CISA KEV & EPSS',use:'Exploitation likelihood and known-exploited vulnerability context.',where:'Supporting exposure reviews and helping engineering teams prioritize newly disclosed vulnerabilities and patches.'},
 elastic:{name:'Elastic Stack',use:'Log exploration, search queries, and security telemetry familiarity (ELK).',where:'Familiarity with Elasticsearch, Logstash, and Kibana as part of my broader security toolkit.'}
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

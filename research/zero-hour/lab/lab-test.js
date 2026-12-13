const fs=require('fs'),assert=require('assert');
const page=fs.readFileSync('Zero-Hour.html','utf8');
const elements={}; for(const match of page.matchAll(/ id=([a-zA-Z]+)/g)){assert(!elements[match[1]]);elements[match[1]]={innerHTML:'',value:''}}
const document={getElementById:id=>{assert(elements[id],id);return elements[id]}};
for(const [k,v] of Object.entries({ split:41,fpick:0,stop:100,begin:825,species:'Toluene',time:1,pair:'D',channel:'R',ratio:3+2*Math.SQRT2,sweep:0,gate:0,shift:0}))elements[k].value=v;
const code=page.split('<script>')[1].split('</script>')[0];
eval(code+`
function check(){for(const [key,obj] of Object.entries(elements)){assert(!String(obj.innerHTML).match(/NaN|Infinity|undefined/),key)}}
check(); assert(data.names.length===35);assert(el('pdesc').innerHTML.includes('6 of 7')||el('pdesc').innerHTML.includes('5 of 7'));
for(let i=0;i<35;i++){el('sweep').value=i;pressure();check()}
for(let j of [-1,0,1])for(let g of [0,1,2]){el('gate').value=g;el('shift').value=j;color();check()}
for(let t of [0,.001,1,4.688673352012,8,10])for(let k of ['C','D','B'])for(let f of ['R','S']){el('pair').value=k;el('time').value=t;el('channel').value=f; refresh();check(); let b=read(k,t); if(t) assert(Math.abs(b.gate-b.m)<1e-9);if(k!='B')assert(Math.abs(b.R-read('A',t).R)<1e-14)}
for(let i=0;i<200;i++){el('ratio').value=1.01+.07*i;disk();check()}
for(let id of ['zero','one','cross','wall','three']){el(id).onclick();check()}
for(const k of ['Anisole','Toluene'])for(const j of [0,825])for(let t=50;t<=400;t+=5){el('species').value=k;el('begin').value=j;el('stop').value=t;windowPlot();check()}
let separated=0;for(let j=1;j<=77;j++){el('split').value=j;splitView();check();if(!data.cuts[j-1][3])separated++}assert(separated===70);console.log('77 cuts verified');for(let i=0;i<3;i++){el('fpick').value=i;el('resolved').onclick();check();el('grouped').onclick();check()}console.log('6 frame views, 284 windows, 35 sweeps, 9 color combinations, 36 time choices, 200 ratios, 5 buttons; all checked');
`);

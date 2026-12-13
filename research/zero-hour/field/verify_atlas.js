const fs=require('fs'),assert=require('assert'),html=fs.readFileSync('Zero-Hour-Atlas.html','utf8'),e={}
for(let x of html.matchAll(/id="([^"]+)"/g))e[x[1]]={innerHTML:''}
const document={getElementById:x=>e[x],querySelectorAll:()=>[]}
for(let [id,v] of Object.entries({conc:5,idx:49,radius:3,state:'−',basis:'HH',filter:'All questions'}))e[id].value=v
eval(html.split('<script>')[1].split('</script>')[0]+`
assert(get('verdict').innerHTML.includes('0.409%'))
assert(get('margin').innerHTML.includes('7.52'))
assert(get('salt').innerHTML.includes('3.43%'))
for(let j=0;j<13;j++){get('conc').value=j;emission();assert(!get('salt').innerHTML.includes('NaN'))}
for(let n in sets)for(let j=0;j<99;j++){
get('state').value=n[0];get('basis').value=n.slice(1);get('idx').value=j;show()
for(let k in e)assert(!String(e[k].innerHTML).match(/NaN|Infinity|undefined/),k)
}
for(let j=0;j<13;j++){get('radius').value=j;balance();assert(get('margin').innerHTML.includes('overlap')===(j>=4))}
for(let cat of new Set(papers.map(x=>x[0]))){get('filter').value=cat;trace();assert(get('world').innerHTML.split('<article>').length-1===papers.filter(x=>x[0]==cat).length)}
console.log('1188 rows, 13 salt settings, 13 radii, four filters pass')`)

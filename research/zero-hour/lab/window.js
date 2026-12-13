function windowPlot(){
 let k=el('species').value,h=+el('stop').value,r=data.horizons[k+el('begin').value],j=h-50,lo=k=='Toluene'?-16:-.25,hi=k=='Toluene'?0:.5;
 let {X,Y,s}=plot(50,400,lo,hi,270,[50,100,150,200,250,300,350,400],k=='Toluene'?0:2);
 s+=line(X(50),Y(0),X(400),Y(0),ink)+path(r.map((a,i)=>[X(i+50),Y(a[0])]),A)+line(X(h),24,X(h),231,B)+dot(X(h),Y(r[j][0]),B,5);
 put('hcurve',s);put('stopLabel',h===400?'last bin':h+' ns');
 put('hresults',tr('Median difference',fix(r[j][0],3)+' ns')+tr('Shorter',r[j][1])+tr('Longer',r[j][2])+tr('Tied',r[j][3]))}
for(let id of ['species','begin','stop'])el(id).oninput=windowPlot;
for(let [id,v] of [['wshort',100],['wmid',200],['wfull',400]])el(id).onclick=()=>{el('stop').value=v;windowPlot()};
windowPlot();

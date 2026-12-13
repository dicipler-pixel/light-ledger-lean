let displayBands=true;
function framesView(){
 let [i,j,u,v]=data.framePairs[+el('fpick').value],wl=data.wl;
 let sum=x=>x.reduce((a,b)=>a+b,0),short=x=>sum(x.filter((_,k)=>wl[k]<436.3)),long=x=>sum(x)-short(x),diff=u.filter((q,k)=>q!==v[k]).length;
 put('fa','Frame '+i);put('fb','Frame '+j);put('fstats',tr('Short',short(u),short(v))+tr('Long',long(u),long(v))+tr('All',sum(u),sum(v)));
 put('fdetail','<b>'+diff+' of 78</b> individual channels differ.');
 if(displayBands){let {Y,s}=plot(0,1,0,600,295,[],0);
 for(let [x,get,label] of [[165,short,'Below'],[370,long,'At or above']]){
 s+=line(x-24,Y(0),x-24,Y(get(u)),A,38)+line(x+24,Y(0),x+24,Y(get(v)),B,38)+txt(x,281,label)}
 put('fplot',s);put('fcaption','Detector sums below and at or above 436.30 nm. Each band matches exactly.')}
 else{let {X,Y,s}=plot(435.79,436.79,0,80,295,[435.8,436,436.2,436.4,436.6,436.78],0);
 s+=line(X(436.30),25,X(436.30),256,ink);
 for(let [q,c] of [[u,A],[v,B]])s+=path(wl.map((w,k)=>[X(w),Y(q[k])]),c);
 put('fplot',s);put('fcaption','Detector values against wavelength in nm. The vertical line marks the band split. Lines join measured channels.')}
}
el('fpick').oninput=framesView;el('grouped').onclick=()=>{displayBands=true;framesView()};el('resolved').onclick=()=>{displayBands=false;framesView()};framesView();
function splitView(){
 const k=+el('split').value,[l,h,n,t]=data.cuts[k-1];
 put('splitNum',k+' of 78');
 put('splitInfo','Between '+fix(l,4)+' and '+fix(h,4)+' nm. This split alone leaves <b>'+n+'</b> of the 146 equal-total pairs matched. <b>'+t+' of the original 3</b> still match both splits.'+(k===40?' This repeats the first question.':''));
}
el('split').oninput=splitView;splitView();

//==============================
// SIDEBAR TOGGLE
//==============================

const sidebar=document.getElementById("sidebar");
const toggle=document.getElementById("toggleSidebar");

if(toggle){
toggle.addEventListener("click",()=>{
sidebar.classList.toggle("show");
});
}

//==============================
// CLOSE SIDEBAR MOBILE
//==============================

document.addEventListener("click",(e)=>{

if(window.innerWidth>992)return;

if(!sidebar.contains(e.target)&&!toggle.contains(e.target)){
sidebar.classList.remove("show");
}

});

//==============================
// ACTIVE MENU
//==============================

const menus=document.querySelectorAll(".menu a");

menus.forEach(menu=>{

menu.addEventListener("click",()=>{

menus.forEach(item=>item.classList.remove("active"));

menu.classList.add("active");

});

});

//==============================
// SCROLL TOP BUTTON
//==============================

const scrollBtn=document.createElement("div");

scrollBtn.className="scroll-top";

scrollBtn.innerHTML='<i class="bi bi-arrow-up"></i>';

document.body.appendChild(scrollBtn);

window.addEventListener("scroll",()=>{

if(window.scrollY>250){

scrollBtn.classList.add("show");

}else{

scrollBtn.classList.remove("show");

}

});

scrollBtn.onclick=()=>{

window.scrollTo({

top:0,
behavior:"smooth"

});

};

//==============================
// RIPPLE EFFECT BUTTON
//==============================

document.querySelectorAll(".btn").forEach(btn=>{

btn.addEventListener("click",function(e){

const circle=document.createElement("span");

const diameter=Math.max(this.clientWidth,this.clientHeight);

circle.style.width=diameter+"px";
circle.style.height=diameter+"px";

circle.style.position="absolute";
circle.style.borderRadius="50%";
circle.style.background="rgba(255,255,255,.4)";
circle.style.pointerEvents="none";

circle.style.left=e.offsetX-diameter/2+"px";
circle.style.top=e.offsetY-diameter/2+"px";

circle.style.animation="ripple .6s linear";

this.style.position="relative";
this.style.overflow="hidden";

this.appendChild(circle);

setTimeout(()=>{

circle.remove();

},600);

});

});

//==============================
// PAGE ANIMATION
//==============================

window.addEventListener("load",()=>{

document.querySelectorAll(".card").forEach((card,index)=>{

card.style.opacity="0";
card.style.transform="translateY(30px)";

setTimeout(()=>{

card.style.transition=".5s";

card.style.opacity="1";

card.style.transform="translateY(0px)";

},index*120);

});

});

//==============================
// COUNTER
//==============================

document.querySelectorAll(".counter").forEach(counter=>{

const target=+counter.innerText;

let count=0;

const speed=target/100;

const update=()=>{

if(count<target){

count+=speed;

counter.innerText=Math.ceil(count);

requestAnimationFrame(update);

}else{

counter.innerText=target;

}

};

update();

});

//==============================
// TOOLTIP
//==============================

const tooltipTriggerList=[].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));

tooltipTriggerList.map(function(el){

return new bootstrap.Tooltip(el);

});

//==============================
// CURRENT YEAR FOOTER
//==============================

const year=document.getElementById("year");

if(year){

year.innerHTML=new Date().getFullYear();

}

//==============================
// LOADING
//==============================

window.onload=()=>{

document.body.classList.add("fade-up");

};

//==============================
// SEARCH TABLE
//==============================

const search=document.getElementById("searchTable");
if(search){
    search.addEventListener("keyup",function(){
    const value=this.value.toLowerCase();
    document.querySelectorAll("tbody tr").forEach(row=>{
    row.style.display=row.innerText.toLowerCase().includes(value)?"":"none";
    });
    });
    }
//==============================
// CONFIRM DELETE
//==============================
document.querySelectorAll(".btn-delete").forEach(btn=>{

btn.onclick=()=>{

return confirm("Yakin ingin menghapus data ini?");

};

});

//==============================
// RIPPLE CSS
//==============================

const style=document.createElement("style");

style.innerHTML=`
@keyframes ripple{
from{
    transform:scale(0);
    opacity:1;
    }
to{
    transform:scale(4);
    opacity:0;
    }
    }
    `;

document.head.appendChild(style);

console.log("🚗 Bengkel Management System Ready");
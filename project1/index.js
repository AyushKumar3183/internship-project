 window.onload=()=>{
 const home=document.querySelector("#home");
 home.addEventListener("click",()=>{
   const section =document.querySelector("#section");
   section.innerText="welcome to home page";
   const homebtn=document.querySelector(".homebtn");
   homebtn.style.display="block";
 })
}
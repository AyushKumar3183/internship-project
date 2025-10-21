// let buttons=document.querySelectorAll(".btn");
// buttons.forEach(
//     (button)=>{
//         button.addEventListener("click",()=>{
//             let section=document.querySelectorAll(".section");
//            section.forEach((x)=>{
//             x.style.display="block";
//             x.innerHTML="i am boss";
//            })
       
            
//         })
//     }
// )
function changeDiv(givenSection)
{
    let section=document.querySelectorAll(".section");
    section.forEach((x)=>{
     x.style.display="none"
    })
    document.getElementsByClassName(givenSection)[0].style.display="block";
}

// document.getElementsByClassName("btn")[0].addEventListener("click",function(){
//     console.log(this);
// })

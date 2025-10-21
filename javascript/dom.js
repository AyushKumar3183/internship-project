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
// function changeDiv(givenSection)
// {
//     let section=document.querySelectorAll(".section");
//     section.forEach((x)=>{
//      x.style.display="none"
//     })
//     document.getElementsByClassName(givenSection)[0].style.display="block";
// }

// document.getElementsByClassName("btn")[0].addEventListener("click",function(){
//     console.log(this);
// })
const city="london"
const Apikey="58ca9ddaa5987381e1c91ee91fe022fe"
const url=`https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${Apikey}&units=metric`
;
fetch(url).then(async(response)=>{
    data= await response.json()
    console.log(data.name,data.main.temp,"Celcious")
}).catch((err)=>{
    console.log(err);
})

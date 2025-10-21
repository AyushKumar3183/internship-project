const Profile=[{
    Name:"priya",
    post:30,
    followers:"20",
    following:30
},
{
    Name:"Aman",
    post:30,
    followers:"20",
    following:30
},
{
    Name:"sana",
    post:30,
    followers:"20",
    following:30
}
]
const btn=document.querySelectorAll(".btn");
btn.forEach((val)=>{
    val.addEventListener("click",()=>{
       const id =val.getAttribute("data-id");
       const profile=Profile[id];
       const div = document.querySelector(".stats");
       div.innerText = `Name: ${profile.Name}, Posts: ${profile.post}, Followers: ${profile.followers}, Following: ${profile.following}`;

    })


})
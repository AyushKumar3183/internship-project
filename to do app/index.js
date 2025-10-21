
const task=document.querySelector(".task");
task.addEventListener("click",()=>{
    const newtask=document.createElement("li");
    const list=document.querySelector(".list");
    list.appendChild(newtask);
    newtask.innerText=document.querySelector("input").value;
    document.querySelector("input").value="";
    removetask(newtask);
    updatetask(newtask);
});
function removetask(newtask){
    const removebtn = document.createElement("button");
    removebtn.innerHTML='<i class="fa-solid fa-trash"></i>';
    newtask.appendChild(removebtn);
    removebtn.addEventListener("click",()=>{
        newtask.remove();
    });
}
function updatetask(newtask){
    const updatebtn=document.createElement("button");
    updatebtn.innerText='Update';
    updatebtn.classList.add("updatebtn");
    newtask.appendChild(updatebtn);
    updatebtn.addEventListener("click",()=>{
        const update =newtask.innerText=document.querySelector("input").value;
        newtask.firstChild.textcontent=update;

        document.querySelector("input").value="";
    });
}
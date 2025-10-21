 const book = [];
 const object = {}
 document.getElementById("title").addEventListener("input",(e)=>{
    object.title = e.target.value;
 })
 document.getElementById("title").addEventListener("input",(e)=>{
    object.author = e.target.value;
 })
 document.getElementById("title").addEventListener("input",(e)=>{
    object.genre = e.target.value;
 })
 
const btn = document.getElementsByTagName("button")[0];
btn.addEventListener("click",()=>{
    book.push(object);
    console.log(book)
})
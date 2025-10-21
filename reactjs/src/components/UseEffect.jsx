import { useEffect ,useState } from "react";

function UseEffect(){
   const [count,setcount]=useState(0)
   useEffect(()=>{
    setTimeout(()=>{
        setcount(count=>count+1)
    },1000)
   },[count])
   return (
    <div>
     <p> i have rendered {count}</p>
    </div>
   )}
export default UseEffect;   
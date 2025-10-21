import { useState } from "react"
function Button(){
    const[Add,setCount]=useState(0);
    // const[sub,setSubtract]=useState(0)
     function handleIncrement(){
        setCount(count=>count+1);
     }
     function handleDecrement(){
        setCount(count=>count-1);
     }
     function handleReset(){
        setCount(count=>count=0)
     }

    return(
        <div>
            <p>{Add}</p>
        <button onClick={handleIncrement}>Increment</button>
        {/* <p>{sub}</p> */}
        <button onClick={handleDecrement}>Decrement</button>
        <button onClick={handleReset}>Reset</button>
        </div>
    )
}
export default Button;
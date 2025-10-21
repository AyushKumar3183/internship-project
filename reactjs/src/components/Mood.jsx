import React from "react"; 
import { useState } from "react";      
function Mood(){
    const [mood,setmood]=useState("")
    const date = new Date();
    const showTime = date.getHours() 
        + ':' + date.getMinutes() 
        + ":" + date.getSeconds();
    const [history,sethistory] =useState([])
    function Happy(){
        setmood("Happy");
        sethistory([...history,"Happy"])
    }
    function Sad(){
        setmood("Sad");
        sethistory([...history,"Sad"])
    }
    function Angry(){
        setmood("Angry");
        sethistory([...history,"Angry"])
    }
    function Excited(){
        setmood("Excited");
        sethistory([...history, "Excited"])
    }
    function Tired(){
        setmood("Tired");
        sethistory([...history, "Tired"])
    }
    return(
        <div>
            <button onClick={Happy} className="border bg-[antiquewhite] border-solid border-black ">Happy</button>
            <button onClick={Sad}>Sad</button>
            <button onClick={Angry}>Angry</button>
            <button onClick={Excited}>Excited</button>
            <button onClick={Tired}>Tired</button>
            <p>
                Current Mood : {mood} - {showTime}
            </p>
            {
                history.map((history)=>(<p>
                    History: {history} - {showTime}
                </p>)).reverse()
            }
            
        </div>
    )
}
export default Mood;
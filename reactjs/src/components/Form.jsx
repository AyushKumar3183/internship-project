import { useState } from "react"

//





function Form(){
    const[formText,setText]=useState("")
    function Upper(){
       setText(formText.toUpperCase())
    }
    function Lower(){
      setText(formText.toLowerCase())
    }
    function handle(e){
      setText(e.target.value)
    }
return( 
 <div>
    <textarea name="text" value={formText}
    onChange={handle}
    ></textarea>
    <button onClick={Upper} >Upper</button>
    <button onClick={Lower}>Lower</button>
    <h4>Total No Charcter:{formText.length}</h4>
    <h4>Total no of word :{}</h4>
    <p>{formText}</p>

 </div>
)
}
export default Form;
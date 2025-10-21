import { useState } from "react"
function ToDoApp() {
    const[tasks,settasks]=useState([])
    const[task,settask]=useState()
    function taskhandler(e){
      settask(e.target.value)
    
    }
    function addTask(){
        settasks([...tasks,task])
        settask("")
    }
    function deleted(index){
          settasks( tasks.filter((_,i)=>(i!==index)))
    }
    function update(){
        settask(e.target.value)
        settasks(index,task)
    }

    
    return (
        <div>
            <h1>To Do App</h1>
            <input type="text" placeholder="Enter Your Work" value={task} onChange={taskhandler} />
            <button onClick={addTask}>Add Task</button>
            {tasks.map((task,index)=>(
                <li key={index}>{task}
                 <button onClick={()=>deleted(index)}>delete</button>
                 <button onClick={()=>update(index)}>update</button></li>
               
            ))}
        </div>
    )
}
export default ToDoApp;
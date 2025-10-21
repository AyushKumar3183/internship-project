import { BrowserRouter, Routes, Route, Link } from "react-router-dom"
import{Project} from "./Project"
import{About} from "./About"
import{Contact} from "./Contact"

function RouterBlock() {
    return (
        <div >
            <BrowserRouter>
              <nav className="nav"> <Link className="link" to="/home">About</Link> <br />
               <Link className="link" to="/About">Project</Link> <br />
               <Link className="link" to="/Contact">Contact</Link> <br /></nav> 
               <Routes>
                   <Route path ="/home" element={<About/>}></Route>
                   <Route path ="/about" element={<Project/>}></Route>
                   <Route path ="/Contact" element={<Contact/>}></Route>
                
               </Routes>
            </BrowserRouter>
        </div>
    )
}
export default RouterBlock;
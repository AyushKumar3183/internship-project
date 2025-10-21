// import { useState } from "react";
// import { Link } from "react-router-dom";
function Contact() {
    
    return (
        <div >
            <form action="">
                <label htmlFor="text"  >Name</label>
                <input type="text" placeholder="Enter your name" /><br /><br />
                <label htmlFor="email">Email</label>
                <input type="email"  placeholder="Enter your email"/><br /><br />
                <label htmlFor="message">Message</label><br />
                <textarea name="message" id="" placeholder="Enter Message"></textarea><br /><br />
                <button >submit</button>
            </form>
         </div> 
           
    )
}
export { Contact };
import React from 'react'
import "./ProfilePost.css";
import { useState } from 'react';
import ayush from "./photo/ayush.png"


const ProfilePost = () => {
    const [like, setlike] = useState(0)
    const [dislike, setdislike] = useState(0)
    const [comment, setcomment] = useState("")
    const [comments, setcomments] = useState([])
    function likehandler() {
        setlike(l => l + 1)
        if(dislike > 0){
            setdislike(d => d + 1)
        }
    }
    function disliked() {
        setdislike(d => d + 1)
        if (like > 0) {
            setlike(l => l - 1)  
        }
    }
    function commented() {
        setcomments((c) => [...comments, comment])
        setcomment("")
    }

    return (
        <div>
            <div className='card'>
                <h1>ProfilePost</h1>

                <img src={ayush} alt="photo" /><br /><br />

                <div className='like-card'>
                    <button className='like' onClick={likehandler}>👍{like}</button><br />
                    <button className='dislike' onClick={disliked}>👎{dislike}</button>
                </div>
                {comments.map((c, index) => (
                    <p key={index}>Comments:{c}</p>
                ))}
                <label htmlFor="comment"></label>
                <textarea name="comment" id="comment" onChange={(e) => { setcomment(e.target.value) }} value={comment}></textarea><br /><br />
                <button className='add' onClick={commented}>ADD Comment</button>
            </div>


        </div>
    )
}

export default ProfilePost
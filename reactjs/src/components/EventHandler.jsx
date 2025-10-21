import { useState } from "react";

function EventHandler() {
   const [foods, setFoods] = useState(["apple", "orange", "grapes", "banana"]);
   const [food, setFood] = useState("");

   function add() {
      setFoods([...foods, food]);
      setFood("");

   }

   function deleted(index) {
      setFoods(foods.filter((_, i) => i !== index))
   }

   return (
      <>
         <input
            type="text"
            onChange={(e) => setFood(e.target.value)}
            placeholder="Enter your food"
            value={food}
         />
         <button onClick={add}>Add</button>
         <ul>
            {foods.map((foodItem, index) => (
               <li key={index}>
                  {foodItem}{" "}
                  <button onClick={() => deleted(index)}>Del</button>
               </li>
            ))}
         </ul>
      </>
   );
}

export default EventHandler;

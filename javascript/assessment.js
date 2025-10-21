// function food(name,callback){
//     console.log(name);
//     setTimeout(()=>{
//         console.log(" your food is prepared")
//         callback();
//     },3000)
    
// }
// function deliverorder(){
//      setTimeout(()=>{
//         console.log(" your food is delevered ")
//         feedback()
//     },2000)
    
// }
// function feedback(){
//     console.log ("thank you for ordering ")
// }
// food("mango",deliverorder)

function Studentdata(){
    return new Promise((resolve,reject)=>{
    
           var studentname="Ayush"
           var age=22
           var course="CSE"
            resolve({studentname,age,course})
        
    })
}
  async function verfication(){
    const data= await Studentdata()
   
     if (data.studentname!="" && data.age>18){
       return("verfication is successful")
    } 
     else {
      return ("verfication is failed")
   }
}
function roll(){
    return new Promise((resolve)=>{
     setTimeout(()=>{
     const rollNo="BFCET2025CSE101";
     resolve(rollNo) 
   },3000);
    });
}
async function Admission(){
    const data1= await Studentdata()
    console.log(data1.studentname,data1.age,data1.course)
    const result=await verfication()
    console.log(result)
    const No=await roll()
    console.log(No)
    console.log("Addmission is successfull")

}
Admission()



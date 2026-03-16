document.addEventListener("DOMContentLoaded", function () {

let switchBtn = document.getElementById("themeSwitch")


if(localStorage.getItem("theme") === "dark"){
document.body.classList.add("dark")
if(switchBtn) switchBtn.checked = true
}

if(switchBtn){

switchBtn.addEventListener("change", function(){

if(this.checked){
document.body.classList.add("dark")
localStorage.setItem("theme","dark")
}
else{
document.body.classList.remove("dark")
localStorage.setItem("theme","light")
}

})

}

})




function getLocationWeather(){

navigator.geolocation.getCurrentPosition(function(pos){

fetch(`/location_weather?lat=${pos.coords.latitude}&lon=${pos.coords.longitude}`)
.then(res=>res.json())
.then(data=>{

alert(`Weather at ${data.city}
Temp: ${data.temperature}°C
${data.description}`)

})

})

}


// CHATBOT

function sendMessage(){

let msg=document.getElementById("userInput").value

fetch("/chatbot",{

method:"POST",

headers:{"Content-Type":"application/json"},

body:JSON.stringify({message:msg})

})

.then(res=>res.json())

.then(data=>{

document.getElementById("botReply").innerHTML =
"<b>Bot:</b> "+data.reply

})

}